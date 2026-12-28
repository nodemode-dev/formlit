import ftplib
import logging
import posixpath
from pathlib import Path
from typing import Any, Callable
from urllib.parse import unquote

from app.engine import catalog as catalog_mod
from app.engine.catalog import now_iso
from app.engine.records import loads
from app.output import export, passwords, publish_sdk, web

KINDS = publish_sdk.RESERVED


def services() -> list[dict]:
    cat = catalog_mod.get()
    out = []
    for r in cat.rows("SELECT * FROM publish_services ORDER BY name COLLATE NOCASE"):
        sid = int(r["id"])
        rows = cat.rows("SELECT id, name, kind, parent_id, rules FROM collections WHERE kind IN ('published', 'publishedSet') AND service_id=? ORDER BY kind='publishedSet' DESC, name COLLATE NOCASE", (sid,))
        kids: dict = {}
        for c in rows:
            kids.setdefault(c["parent_id"], []).append(c)
        cols = []

        def walk(parent: Any, depth: int) -> None:
            for c in kids.get(parent, []):
                base = {"id": int(c["id"]), "name": c["name"], "depth": depth, "parent": c["parent_id"], "set": c["kind"] == "publishedSet",
                        "smart": bool(c["rules"]), "rules": loads(c["rules"], None)}
                cols.append(base if base["set"] else dict(status(int(c["id"])), **base))
                walk(int(c["id"]), depth + 1)
        walk(None, 0)
        st = loads(r["settings"], {})
        mod = publish_sdk.get(r["kind"])
        out.append({"id": sid, "kind": r["kind"], "name": r["name"], "label": publish_sdk.label(r["kind"]), "settings": publish_sdk.public(st), "collections": cols,
                    "comments": bool(mod is not None and mod.SERVICE.get("comments"))})
    return out


def status(cid: int) -> dict:
    cat = catalog_mod.get()
    if cat.scalar("SELECT rules FROM collections WHERE id=?", (cid,)):
        from app.engine import query
        members = query.query(cat, {"kind": "collection", "id": cid}, stacks=False)["ids"]
    else:
        members = [int(r["photo_id"]) for r in cat.rows("SELECT photo_id FROM collection_photos WHERE collection_id=? ORDER BY position", (cid,))]
    pub = {int(r["photo_id"]): r for r in cat.rows("SELECT * FROM published WHERE collection_id=?", (cid,))}
    new, modified, done = [], [], []
    for pid in members:
        row = cat.row("SELECT develop_rev, edit_time FROM photos WHERE id=?", (pid,))
        if row is None:
            continue
        p = pub.get(pid)
        if p is None:
            new.append(pid)
        elif int(p["rev"]) != int(row["develop_rev"]) or (row["edit_time"] or "") > (p["time"] or ""):
            modified.append(pid)
        else:
            done.append(pid)
    removed = [pid for pid in pub if pid not in set(members)]
    return {"new": new, "modified": modified, "published": done, "removed": removed}


def mark(cid: int, ids: list[int] | None, up_to_date: bool) -> list[int]:
    cat = catalog_mod.get()
    st = status(cid)
    members = set(st["new"] + st["modified"] + st["published"])
    targets = [p for p in ids if p in members] if ids else (st["new"] + st["modified"] if up_to_date else st["published"])
    pub = {int(r["photo_id"]): r for r in cat.rows("SELECT * FROM published WHERE collection_id=?", (cid,))}
    with cat.change("Mark as Up-to-Date" if up_to_date else "Mark to Republish", undoable=False) as ch:
        for pid in targets:
            old = pub.get(pid)
            if not up_to_date and old is None:
                continue
            rev = int(cat.scalar("SELECT develop_rev FROM photos WHERE id=?", (pid,)) or 0) if up_to_date else -1
            ch.delete("published", collection_id=cid, photo_id=pid)
            ch.insert("published", collection_id=cid, photo_id=pid, rev=rev, remote=old["remote"] if old is not None else "",
                      time=now_iso() if up_to_date or old is None else old["time"])
    return targets


def _names(cid: int) -> list[str]:
    cat = catalog_mod.get()
    out: list[str] = []
    cur: Any = cid
    while cur is not None and len(out) < 32:
        r = cat.row("SELECT name, parent_id FROM collections WHERE id=?", (int(cur),))
        if r is None:
            break
        from app.services import rename
        out.insert(0, rename.safe(str(r["name"])))
        cur = r["parent_id"]
    return out


def _service(cid: int) -> tuple[dict, dict]:
    cat = catalog_mod.get()
    c = cat.row("SELECT * FROM collections WHERE id=? AND kind='published'", (cid,))
    if c is None:
        raise RuntimeError(f"No published collection {cid}")
    s = cat.row("SELECT * FROM publish_services WHERE id=?", (c["service_id"],))
    if s is None:
        raise RuntimeError("The collection has no publish service")
    return dict(s), dict(c)


def run(cid: int, progress: Callable[..., Any] | None = None) -> dict:
    cat = catalog_mod.get()
    svc, col = _service(cid)
    st = passwords.open_service(loads(svc["settings"], {}))
    todo_state = status(cid)
    todo = todo_state["new"] + todo_state["modified"]
    settings = export.merged(st.get("export") or {})
    names = _names(cid) or [col["name"]]
    staging = Path(st.get("folder") or export.merged({})["destination"]["folder"]).expanduser().joinpath(*names)
    if svc["kind"] != "folder":
        from app.core import config
        staging = config.temp_dir() / "publish" / str(cid)
    staging.mkdir(parents=True, exist_ok=True)
    settings["destination"].update(folder=str(staging), useSubfolder=False, sameAsOriginal=False, existing="overwrite", addToCatalog=False)
    pub = {int(r["photo_id"]): r for r in cat.rows("SELECT * FROM published WHERE collection_id=?", (cid,))}
    ftp = web._ftp(st) if svc["kind"] == "ftp" else None
    plug = publish_sdk.Session(svc["kind"], st) if svc["kind"] not in KINDS else None
    remote_root = posixpath.join(st.get("path") or "/", *names) if ftp else ""
    if ftp:
        web._mkdirs(ftp, remote_root)
    holders: dict[str, set[int]] = {}

    def keys(remote: str) -> set[str]:
        name = Path(remote).name
        return {k.casefold() for k in (remote, name, unquote(name))}

    def hold(remote: str, pid: int) -> None:
        for k in keys(remote):
            holders.setdefault(k, set()).add(pid)

    def let_go(remote: str, pid: int) -> None:
        for k in keys(remote):
            holders[k].discard(pid)

    def shared(key: str, pid: int) -> bool:
        return bool(holders.get(key.casefold(), set()) - {pid})

    for k, r in pub.items():
        if r["remote"]:
            hold(r["remote"], k)
    done, failed, removed = [], [], []
    try:
        for i, pid in enumerate(todo):
            if getattr(progress, "cancelled", False):
                return {"published": done, "failed": failed, "removed": []}
            try:
                old = pub.get(pid)
                path = export.export_one(pid, settings, i + 1, None, lambda p: shared(p.name, pid))
                if path is None:
                    continue
                hold(path.name, pid)
                remote = str(path)
                if ftp:
                    remote = posixpath.join(remote_root, path.name)
                    with path.open("rb") as fh:
                        ftp.storbinary(f"STOR {remote}", fh)
                    path.unlink(missing_ok=True)
                elif plug:
                    remote = plug.upload(path, names, _photo(pid), old["remote"] if old is not None else "")
                    path.unlink(missing_ok=True)
                if old is not None and old["remote"] and old["remote"] != remote:
                    if not shared(old["remote"], pid):
                        _delete(ftp, old["remote"], plug)
                    let_go(old["remote"], pid)
                hold(remote, pid)
                rev = int(cat.scalar("SELECT develop_rev FROM photos WHERE id=?", (pid,)) or 0)
                with cat.change("Publish", undoable=False) as ch:
                    ch.delete("published", collection_id=cid, photo_id=pid)
                    ch.insert("published", collection_id=cid, photo_id=pid, rev=rev, remote=remote, time=now_iso())
                done.append(pid)
            except Exception as exc:
                failed.append({"id": pid, "error": str(exc)})
            if progress is not None:
                progress(i + 1, len(todo), f"Publishing {i + 1} of {len(todo)}")
        for pid in todo_state["removed"]:
            if getattr(progress, "cancelled", False):
                break
            old = pub.get(pid)
            try:
                if old is not None and old["remote"]:
                    if not shared(old["remote"], pid):
                        _delete(ftp, old["remote"], plug)
                    let_go(old["remote"], pid)
            except Exception as exc:
                failed.append({"id": pid, "error": str(exc) or type(exc).__name__})
                continue
            with cat.change("Unpublish", undoable=False) as ch:
                ch.delete("published", collection_id=cid, photo_id=pid)
            removed.append(pid)
    finally:
        if plug is not None:
            plug.close()
        if ftp is not None:
            try:
                ftp.quit()
            except ftplib.all_errors:
                ftp.close()
    return {"published": done, "failed": failed, "removed": removed}


def _delete(ftp: ftplib.FTP | None, remote: str, plug: publish_sdk.Session | None = None) -> None:
    refusal = RuntimeError if plug is not None else ftplib.error_perm if ftp is not None else OSError
    try:
        if plug is not None:
            plug.delete(remote)
        elif ftp is not None:
            ftp.delete(remote)
        elif not export.is_original(Path(remote)):
            Path(remote).unlink(missing_ok=True)
    except refusal as exc:
        logging.getLogger("formlit").warning("publish: the old file %s was not deleted: %s", remote, exc)


def _photo(pid: int) -> dict:
    cat = catalog_mod.get()
    r = cat.row("SELECT file_name, meta, capture_time FROM photos WHERE id=?", (pid,))
    meta = loads(r["meta"], {}) if r is not None else {}
    return {"id": pid, "fileName": r["file_name"] if r is not None else "", "captureTime": r["capture_time"] if r is not None else "",
            "title": meta.get("title") or "", "caption": meta.get("caption") or "", "keywords": cat.photo_keywords(pid)}


def comments(pid: int) -> list[dict]:
    cat = catalog_mod.get()
    out = []
    for r in cat.rows("SELECT p.collection_id, p.remote, c.name, c.service_id FROM published p JOIN collections c ON c.id=p.collection_id WHERE p.photo_id=? AND p.remote<>''", (pid,)):
        s = cat.row("SELECT kind, name, settings FROM publish_services WHERE id=?", (r["service_id"],))
        mod = publish_sdk.get(s["kind"]) if s is not None else None
        if s is None or mod is None or not mod.SERVICE.get("comments"):
            continue
        entry: dict = {"collection": int(r["collection_id"]), "name": f"{s['name']}: {r['name']}", "comments": [], "error": ""}
        try:
            sess = publish_sdk.Session(s["kind"], passwords.open_service(loads(s["settings"], {})))
            try:
                entry["comments"] = sess.comments(r["remote"])
            finally:
                sess.close()
        except Exception as exc:
            entry["error"] = str(exc)
        out.append(entry)
    return out


def add_comment(cid: int, pid: int, text: str) -> None:
    cat = catalog_mod.get()
    svc, _ = _service(cid)
    remote = cat.scalar("SELECT remote FROM published WHERE collection_id=? AND photo_id=?", (cid, pid))
    if not remote:
        raise RuntimeError("Publish the photo before commenting on it")
    sess = publish_sdk.Session(svc["kind"], passwords.open_service(loads(svc["settings"], {})))
    try:
        sess.comment(str(remote), text)
    finally:
        sess.close()
