from pathlib import Path

from app.core import config, prefs
from app.engine import catalog as catalog_mod
from app.engine import query
from app.engine.commands import command

CATALOGS = 5
RECENT = {"kind": "recent"}


def _recent(c, limit: int) -> tuple[list[dict], int]:
    args: list = []
    where, _ = query.source_clause(c, RECENT, args)
    count = int(c.scalar(f"SELECT COUNT(*) FROM photos p WHERE {where}", tuple(args)) or 0)
    found = query.query(c, RECENT, sort={"by": "importTime", "desc": True}, stacks=False, limit=limit)
    under = {int(r["id"]) for r in c.rows("SELECT p.id FROM photos p JOIN stacks s ON s.id=p.stack_id WHERE s.collapsed=1 AND p.stack_pos>"
                                          "(SELECT MIN(o.stack_pos) FROM photos o WHERE o.stack_id=p.stack_id)")}
    return [found["photos"][i] for i in found["ids"] if i not in under], count


def _covers(c) -> dict[int, dict]:
    first: dict[int, int] = {}
    for r in c.rows("SELECT id, kind, cover_id, (SELECT cp.photo_id FROM collection_photos cp WHERE cp.collection_id=c.id ORDER BY cp.position LIMIT 1) AS lead "
                    "FROM collections c WHERE kind NOT IN ('set', 'quick')"):
        cid, pid = int(r["id"]), r["cover_id"] or r["lead"]
        if pid is None and r["kind"] == "smart":
            pid = next(iter(query.query(c, {"kind": "collection", "id": cid}, stacks=False, limit=1)["ids"]), None)
        if pid is not None:
            first[cid] = int(pid)
    if not first:
        return {}
    photos = query.query(c, {"kind": "ids", "ids": sorted(set(first.values()))}, stacks=False)["photos"]
    return {cid: photos[pid] for cid, pid in first.items() if pid in photos}


def _catalogs(current: str) -> list[dict]:
    known = [p for p in (prefs.load().get("recentCatalogs") or []) if isinstance(p, str)]
    own = str(config.data_dir() / "Catalog" / "formlit.fldb")
    paths = [p for p in dict.fromkeys([current, *known, own]) if p == current or Path(p).is_file()]
    return [{"path": p, "name": Path(p).stem, "current": p == current} for p in paths[:CATALOGS]]


@command("home.start", "Home", {"limit": {"type": "integer", "minimum": 1, "maximum": 200}}, mutates=False,
         description="What formlit's Home shows: the newest imports, a cover photo for each collection, the catalogs opened lately, and Home's own settings.")
def home_start(limit: int = 60) -> dict:
    c = catalog_mod.get()
    recent, count = _recent(c, max(1, min(200, int(limit))))
    kept = prefs.load()
    return {"recent": recent, "recentCount": count, "covers": _covers(c), "catalogs": _catalogs(str(c.path)),
            "atStart": kept["homeAtStart"], "nav": kept["homeNav"], "navHidden": kept["homeNavHidden"]}
