import filecmp
import json
import shutil
import sqlite3
from pathlib import Path
from typing import Callable

from app.core import config
from app.engine import catalog as catalog_mod
from app.engine import records
from app.engine.catalog import JSON_FIELDS, Catalog, now_iso
from app.services import metadata, rename

SIDECARS = (".xmp", ".XMP")


def _copy_file(src: Path, dest_dir: Path, name: str = "") -> Path:
    dest_dir.mkdir(parents=True, exist_ok=True)
    dst = dest_dir / (name or src.name)
    if not dst.exists():
        shutil.copy2(src, dst)
    for ext in SIDECARS if metadata.owns_sidecar(src) else ():
        side = src.with_suffix(ext)
        if side.is_file() and not dst.with_suffix(ext).exists():
            shutil.copy2(side, dst.with_suffix(ext))
    return dst


def _landing(cur: Catalog, src: Path, dest_dir: Path, content_hash: str, taken: set[Path]) -> Path:
    own = metadata.own_sidecar(src) is not None
    n = 0
    while True:
        cand = dest_dir / (f"{src.stem}-{n}{src.suffix}" if n else src.name)
        n += 1
        if cand in taken:
            continue
        here = cur.row("SELECT p.content_hash FROM photos p JOIN folders f ON f.id=p.folder_id WHERE f.path=? AND p.file_name=? AND p.master_id IS NULL",
                       (str(dest_dir.resolve()), cand.name))
        if here is None and not cand.exists():
            if own and metadata.sidecar_path(cand).exists():
                continue
            return cand
        if here is not None and here["content_hash"] and content_hash:
            same = here["content_hash"] == content_hash
        else:
            same = cand.is_file() and filecmp.cmp(src, cand, shallow=False)
        if same:
            return cand


def _same_copies(cur: Catalog, master: int, row: sqlite3.Row, brought: dict[str, str]) -> list[sqlite3.Row]:
    def differs(r: sqlite3.Row) -> bool:
        return any(r[k] != row[k] for k in ("develop", "meta", "rating", "flag", "label"))
    found = [r for r in cur.rows("SELECT * FROM photos WHERE master_id=?", (master,))
             if (r["copy_name"] or "") == (row["copy_name"] or "") and (brought.get(str(r["id"]), "") == r["import_time"] or not differs(r))]
    return sorted(found, key=lambda r: (differs(r), r["stack_pos"] != row["stack_pos"], r["id"]))


def _copy_missing(src: str, dst: str) -> str:
    return dst if Path(dst).exists() else shutil.copy2(src, dst)


def _copy_tree(src: Path, dst: Path, keep: bool = False) -> None:
    if src.is_dir():
        shutil.copytree(src, dst, dirs_exist_ok=True, copy_function=_copy_missing if keep else shutil.copy2)


def _own_fills(settings: str | None, homes: tuple, nid: int, src: Path, dst: Path) -> str | None:
    dev = records.loads(settings, None) if settings and '"patch"' in settings else None
    spots = [s for s in dev.get("spots") or [] if isinstance(s, dict)] if isinstance(dev, dict) else []
    if not spots:
        return settings

    def own(key):
        if not isinstance(key, str) or not key or Path(key).is_absolute() or ".." in Path(key).parts:
            return key
        name = Path(key).name
        for old in (key, *(f"{home}/{name}" for home in homes)):
            if (src / f"{old}.npy").is_file() and (src / f"{old}.json").is_file():
                (dst / str(nid)).mkdir(parents=True, exist_ok=True)
                for ext in (".npy", ".json"):
                    _copy_missing(str(src / f"{old}{ext}"), str(dst / str(nid) / f"{name}{ext}"))
                return f"{nid}/{name}"
        return key
    for s in spots:
        if "patch" in s:
            s["patch"] = own(s["patch"])
        if isinstance(s.get("variants"), list):
            s["variants"] = [own(k) for k in s["variants"]]
    return json.dumps(dev, separators=(",", ":"))


def _preview_files(base: Path, pid: int) -> list[Path]:
    d = base / "Previews" / f"{pid // 1000:04d}"
    return sorted(d.glob(f"{pid}-*")) if d.is_dir() else []


def _with_family(db: sqlite3.Connection, ids: list[int]) -> list[int]:
    out = set(ids)
    for pid in ids:
        r = db.execute("SELECT master_id FROM photos WHERE id=?", (pid,)).fetchone()
        if r and r[0]:
            out.add(int(r[0]))
    return sorted(out, key=lambda p: (db.execute("SELECT master_id IS NOT NULL FROM photos WHERE id=?", (p,)).fetchone()[0], p))


def _keyword_path(db: sqlite3.Connection, kid: int) -> list[tuple]:
    chain = []
    cur = db.execute("SELECT id, name, parent_id, synonyms, export, person FROM keywords WHERE id=?", (kid,)).fetchone()
    while cur is not None:
        chain.insert(0, tuple(cur))
        cur = db.execute("SELECT id, name, parent_id, synonyms, export, person FROM keywords WHERE id=?", (cur[2],)).fetchone() if cur[2] is not None else None
    return chain


def export_catalog(ids: list[int], folder: str, name: str, negatives: bool = False, previews: bool = True, smart: bool = False,
                   progress: Callable | None = None) -> dict:
    cur = catalog_mod.get()
    safe = rename.safe(name or "Exported Catalog")
    from app.services import drives
    place = drives.check(folder.strip().strip('"'))
    if place["problem"]:
        raise ValueError(place["problem"])
    base = Path(place["path"]) / safe
    target = base / f"{safe}.fldb"
    if target.exists():
        raise ValueError(f"A catalog already exists at {target}")
    base.mkdir(parents=True, exist_ok=True)
    out = Catalog(target)
    src, dst = cur.db, out.db
    src_base = cur.path.parent
    photo_cols = [r[1] for r in src.execute("PRAGMA table_info(photos)").fetchall() if r[1] != "id"]
    pids = _with_family(src, ids)
    folders: dict[str, int] = {}
    neg_dirs: dict[str, Path] = {}
    photo_map: dict[int, int] = {}
    homes: dict[int, tuple] = {}
    stack_map: dict[int, int] = {}

    def folder_for(path: str) -> int:
        if path not in folders:
            parent = folders.get(str(Path(path).parent))
            folders[path] = int(dst.execute("INSERT INTO folders(path, parent_id, name) VALUES(?, ?, ?)", (path, parent, Path(path).name or path)).lastrowid)
        return folders[path]
    try:
        dst.execute("BEGIN")
        for i, pid in enumerate(pids):
            row = src.execute("SELECT * FROM photos WHERE id=?", (pid,)).fetchone()
            if row is None:
                continue
            fpath = src.execute("SELECT path FROM folders WHERE id=?", (row["folder_id"],)).fetchone()[0]
            data = {c: row[c] for c in photo_cols}
            if negatives:
                if fpath not in neg_dirs:
                    leaf = rename.safe(Path(fpath).name or "Photos")
                    cand, n = base / leaf, 2
                    while cand in neg_dirs.values() or cand.exists():
                        cand, n = base / f"{leaf} {n}", n + 1
                    neg_dirs[fpath] = cand
                srcfile = Path(fpath) / row["file_name"]
                if srcfile.is_file() and not row["master_id"]:
                    _copy_file(srcfile, neg_dirs[fpath])
                fpath = str(neg_dirs[fpath])
            data["folder_id"] = folder_for(fpath)
            data["master_id"] = photo_map.get(int(row["master_id"])) if row["master_id"] else None
            data["smart_preview"] = row["smart_preview"] if smart else 0
            if row["stack_id"]:
                sid = int(row["stack_id"])
                if sid not in stack_map:
                    coll = src.execute("SELECT collapsed FROM stacks WHERE id=?", (sid,)).fetchone()
                    stack_map[sid] = int(dst.execute("INSERT INTO stacks(collapsed) VALUES(?)", (coll[0] if coll else 1,)).lastrowid)
                data["stack_id"] = stack_map[sid]
            cols = ", ".join(data)
            nid = int(dst.execute(f"INSERT INTO photos({cols}) VALUES({', '.join('?' * len(data))})", tuple(data.values())).lastrowid)
            photo_map[pid] = nid
            _copy_tree(src_base / "Masks" / str(pid), base / "Masks" / str(nid))
            homes[pid] = (pid, row["master_id"])
            dst.execute("UPDATE photos SET develop=? WHERE id=?", (_own_fills(row["develop"], homes[pid], nid, src_base / "Masks", base / "Masks"), nid))
            for f in _preview_files(src_base, pid):
                keep = f.name.endswith(("-src.npy", "-src.json")) if smart else False
                keep = keep or (previews and f.suffix == ".jpg")
                if keep:
                    to = base / "Previews" / f"{nid // 1000:04d}" / f.name.replace(f"{pid}-", f"{nid}-", 1)
                    to.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copy2(f, to)
            if progress is not None:
                progress(i + 1, len(pids), f"Exporting {i + 1} of {len(pids)}")
        kw_map: dict[int, int] = {}
        for pid, nid in photo_map.items():
            for (kid,) in src.execute("SELECT keyword_id FROM photo_keywords WHERE photo_id=?", (pid,)).fetchall():
                parent = None
                for k in _keyword_path(src, int(kid)):
                    if k[0] not in kw_map:
                        kw_map[k[0]] = int(dst.execute("INSERT INTO keywords(name, parent_id, synonyms, export, person) VALUES(?, ?, ?, ?, ?)",
                                                       (k[1], parent, k[3], k[4], k[5])).lastrowid)
                    parent = kw_map[k[0]]
                dst.execute("INSERT OR IGNORE INTO photo_keywords(photo_id, keyword_id) VALUES(?, ?)", (nid, kw_map[int(kid)]))
            for table in ("history", "snapshots"):
                for r in src.execute(f"SELECT name, settings, time FROM {table} WHERE photo_id=?", (pid,)).fetchall():
                    dst.execute(f"INSERT INTO {table}(photo_id, name, settings, time) VALUES(?, ?, ?, ?)",
                                (nid, r["name"], _own_fills(r["settings"], homes[pid], nid, src_base / "Masks", base / "Masks"), r["time"]))
        people: dict[int, int] = {}
        for pid, nid in photo_map.items():
            for f in src.execute("SELECT x, y, w, h, score, embedding, person_id, confirmed FROM faces WHERE photo_id=?", (pid,)).fetchall():
                person = None
                if f["person_id"] is not None:
                    if int(f["person_id"]) not in people:
                        p = src.execute("SELECT name, keyword_id FROM people WHERE id=?", (f["person_id"],)).fetchone()
                        people[int(f["person_id"])] = int(dst.execute("INSERT INTO people(name, keyword_id) VALUES(?, ?)",
                                                                      (p["name"] if p else "Person", kw_map.get(int(p["keyword_id"])) if p and p["keyword_id"] else None)).lastrowid)
                    person = people[int(f["person_id"])]
                dst.execute("INSERT INTO faces(photo_id, x, y, w, h, score, embedding, person_id, confirmed) VALUES(?, ?, ?, ?, ?, ?, ?, ?, ?)",
                            (nid, f["x"], f["y"], f["w"], f["h"], f["score"], f["embedding"], person, f["confirmed"]))
        col_map: dict[int, int] = {}

        def collection(cid: int) -> int:
            if cid not in col_map:
                c = src.execute("SELECT * FROM collections WHERE id=?", (cid,)).fetchone()
                parent = collection(int(c["parent_id"])) if c["parent_id"] else None
                col_map[cid] = int(dst.execute("INSERT INTO collections(name, kind, parent_id, rules, sort, position, target, settings) VALUES(?, ?, ?, ?, ?, ?, 0, ?)",
                                               (c["name"], c["kind"], parent, c["rules"], c["sort"], c["position"], c["settings"])).lastrowid)
            return col_map[cid]
        for pid, nid in photo_map.items():
            for r in src.execute("SELECT cp.collection_id, cp.position FROM collection_photos cp JOIN collections c ON c.id=cp.collection_id "
                                 "WHERE cp.photo_id=? AND c.kind IN ('collection', 'book', 'print', 'slideshow', 'web')", (pid,)).fetchall():
                dst.execute("INSERT OR IGNORE INTO collection_photos(collection_id, photo_id, position) VALUES(?, ?, ?)", (collection(int(r[0])), nid, r[1]))
        for c in src.execute("SELECT id FROM collections WHERE kind='smart'").fetchall():
            collection(int(c[0]))
        for key in ("labelNames",):
            v = src.execute("SELECT value FROM meta WHERE key=?", (key,)).fetchone()
            if v:
                dst.execute("INSERT OR REPLACE INTO meta(key, value) VALUES(?, ?)", (key, v[0]))
        dst.execute("INSERT OR REPLACE INTO meta(key, value) VALUES('exportedFrom', ?)", (json.dumps(str(cur.path)),))
        dst.execute("COMMIT")
    except Exception:
        dst.execute("ROLLBACK")
        out.close()
        raise
    out.close()
    return {"path": str(target), "photos": len(photo_map), "negatives": negatives}


def _decoded(table: str, data: dict) -> dict:
    return {k: (records.loads(v, None) if k in JSON_FIELDS.get(table, set()) and isinstance(v, str) else v) for k, v in data.items()}


def import_catalog(path: str, mode: str = "add", destination: str = "", replace: bool = True, progress: Callable | None = None) -> dict:
    cur = catalog_mod.get()
    p = Path(path.strip().strip('"')).expanduser()
    if p.is_dir():
        found = sorted(f for f in p.glob("*.fldb") if not f.name.startswith("."))
        p = found[0] if found else p
    if p.suffix != ".fldb" or not p.is_file() or p.name.startswith("."):
        raise ValueError(f"Not a formlit catalog: {p}")
    if p.resolve() == cur.path.resolve():
        raise ValueError("That is the open catalog")
    if mode == "copy" and not destination:
        raise ValueError("Choose a folder to copy the photos into")
    if mode == "copy":
        from app.services import drives
        place = drives.check(destination)
        if place["problem"]:
            raise ValueError(place["problem"])
    src = sqlite3.connect(p.resolve().as_uri() + "?mode=ro", uri=True)
    src.row_factory = sqlite3.Row
    src_base = p.parent
    photo_cols = [r[1] for r in src.execute("PRAGMA table_info(photos)").fetchall() if r[1] != "id"]
    have_cols = {r[1] for r in cur.db.execute("PRAGMA table_info(photos)").fetchall()}
    rows = src.execute("SELECT p.*, f.path AS fpath FROM photos p JOIN folders f ON f.id=p.folder_id ORDER BY p.master_id IS NOT NULL, p.id").fetchall()
    photo_map: dict[int, int] = {}
    added, updated, kw_map, col_map = [], [], {}, {}
    copied: list[tuple[int, int]] = []
    renewed: list[tuple[int, int]] = []
    new_place: dict[int, tuple[Path, str]] = {}
    homes: dict[int, tuple] = {}
    landed: dict[Path, Path] = {}
    taken: set[Path] = set()
    used: set[int] = set()
    brought: dict[str, str] = dict(cur.get_meta("importedCopies", {}))
    with cur.change(f"Import from {p.stem}") as ch:
        stacks: dict[int, int] = {}
        for i, row in enumerate(rows):
            fpath, name = Path(row["fpath"]), row["file_name"]
            master = photo_map.get(int(row["master_id"])) if row["master_id"] else None
            if mode == "copy" and master is None:
                srcfile = fpath / name
                if srcfile not in landed and srcfile.is_file():
                    dest_dir = Path(destination).expanduser() / (fpath.name or "Photos")
                    target = _landing(cur, srcfile, dest_dir, row["content_hash"], taken)
                    landed[srcfile] = _copy_file(srcfile, dest_dir, target.name)
                    taken.add(target)
                if srcfile in landed:
                    fpath, name = landed[srcfile].parent, landed[srcfile].name
            elif mode == "copy":
                fpath, name = new_place[int(row["master_id"])]
            new_place[int(row["id"])] = (fpath, name)
            homes[int(row["id"])] = (row["id"], row["master_id"])
            if master is None:
                found = cur.db.execute("SELECT p.id FROM photos p JOIN folders f ON f.id=p.folder_id WHERE f.path=? AND p.file_name=? AND p.master_id IS NULL ORDER BY p.id",
                                       (str(fpath.resolve()), name)).fetchall()
            else:
                found = _same_copies(cur, master, row, brought)
            existing = next((int(r["id"]) for r in found if int(r["id"]) not in used), None)
            if existing is not None:
                nid = existing
                used.add(nid)
                if replace:
                    rev = int(cur.db.execute("SELECT develop_rev FROM photos WHERE id=?", (nid,)).fetchone()[0])
                    fields = _decoded("photos", {k: row[k] for k in ("develop", "meta", "rating", "flag", "label", "capture_time", "gps_lat", "gps_lon", "edited") if k in photo_cols})
                    if "develop" in fields:
                        fields["develop"] = _own_fills(row["develop"], homes[int(row["id"])], nid, src_base / "Masks", config.masks_dir())
                    ch.update("photos", nid, develop_rev=rev + 1, **fields)
                    updated.append(nid)
                    renewed.append((int(row["id"]), nid))
                photo_map[int(row["id"])] = nid
                continue
            data = _decoded("photos", {c: row[c] for c in photo_cols if c in have_cols})
            data["folder_id"] = cur.folder_id(ch, fpath)
            data["file_name"] = name
            data["master_id"] = master
            if row["stack_id"]:
                sid = int(row["stack_id"])
                if sid not in stacks:
                    stacks[sid] = ch.insert("stacks", collapsed=1)
                data["stack_id"] = stacks[sid]
            data["import_time"] = now_iso()
            nid = ch.insert("photos", **data)
            fills = _own_fills(row["develop"], homes[int(row["id"])], nid, src_base / "Masks", config.masks_dir())
            if fills != row["develop"]:
                ch.update("photos", nid, develop=fills)
            photo_map[int(row["id"])] = nid
            used.add(nid)
            added.append(nid)
            copied.append((int(row["id"]), nid))
            if master is not None:
                brought[str(nid)] = data["import_time"]
            if progress is not None:
                progress(i + 1, len(rows), f"Importing {i + 1} of {len(rows)}")
        if brought:
            ch.set_meta("importedCopies", brought)
        for old, nid in photo_map.items():
            for (kid,) in src.execute("SELECT keyword_id FROM photo_keywords WHERE photo_id=?", (old,)).fetchall():
                if int(kid) not in kw_map:
                    chain = _keyword_path(src, int(kid))
                    kw_map[int(kid)] = cur.keyword_id(ch, "|".join(k[1] for k in chain))
                if not cur.db.execute("SELECT 1 FROM photo_keywords WHERE photo_id=? AND keyword_id=?", (nid, kw_map[int(kid)])).fetchone():
                    ch.insert("photo_keywords", photo_id=nid, keyword_id=kw_map[int(kid)])
            if nid in added:
                for table in ("history", "snapshots"):
                    for r in src.execute(f"SELECT name, settings, time FROM {table} WHERE photo_id=?", (old,)).fetchall():
                        ch.insert(table, photo_id=nid, name=r["name"], settings=_own_fills(r["settings"], homes[old], nid, src_base / "Masks", config.masks_dir()), time=r["time"])

        def collection(cid: int) -> int:
            if cid not in col_map:
                c = src.execute("SELECT * FROM collections WHERE id=?", (cid,)).fetchone()
                parent = collection(int(c["parent_id"])) if c["parent_id"] else None
                same = cur.db.execute("SELECT id FROM collections WHERE name=? AND kind=? AND COALESCE(parent_id, 0)=?", (c["name"], c["kind"], parent or 0)).fetchone()
                col_map[cid] = int(same["id"]) if same else ch.insert("collections", **_decoded("collections", {"name": c["name"], "kind": c["kind"], "parent_id": parent,
                                                                                                                "rules": c["rules"], "sort": c["sort"], "position": c["position"],
                                                                                                                "settings": c["settings"]}))
            return col_map[cid]
        for old, nid in photo_map.items():
            for r in src.execute("SELECT cp.collection_id, cp.position FROM collection_photos cp JOIN collections c ON c.id=cp.collection_id "
                                 "WHERE cp.photo_id=? AND c.kind IN ('collection', 'book', 'print', 'slideshow', 'web')", (old,)).fetchall():
                col = collection(int(r[0]))
                if not cur.db.execute("SELECT 1 FROM collection_photos WHERE collection_id=? AND photo_id=?", (col, nid)).fetchone():
                    ch.insert("collection_photos", collection_id=col, photo_id=nid, position=int(r[1]))
        for c in src.execute("SELECT id FROM collections WHERE kind='smart'").fetchall():
            collection(int(c[0]))
    src.close()
    for old, nid in copied:
        _copy_tree(src_base / "Masks" / str(old), config.masks_dir() / str(nid))
        for f in _preview_files(src_base, old):
            if f.name.endswith(("-src.npy", "-src.json")):
                to = config.previews_dir() / f"{nid // 1000:04d}" / f.name.replace(f"{old}-", f"{nid}-", 1)
                to.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(f, to)
    for old, nid in renewed:
        _copy_tree(src_base / "Masks" / str(old), config.masks_dir() / str(nid), keep=True)
    return {"added": added, "updated": updated, "catalog": str(p)}
