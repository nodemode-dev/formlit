import asyncio
import base64
import io
import json
import os
import urllib.parse
import uuid
from pathlib import Path
from typing import Any, Callable

from fastapi import APIRouter, Request, Response

from app import __version__
from app.core import agent_paths, config
from app.engine import agents, claude_code
from app.engine import catalog as catalog_mod
from app.engine import events
from app.engine.commands import REGISTRY, WINDOW_REFUSED, CommandError, catalogue, dispatch, window_only
from app.routers.mcp_workflows import WORKFLOWS

router = APIRouter()
VERSIONS = ["2026-07-28", "2025-11-25"]
INSTRUCTIONS = ("formlit is a photo library and raw developer running on this computer, a Lightroom alternative. Every tool works on its catalog "
                "with or without the window open, and every change is one undoable step (undo). Start with get_catalog, then find_photos to get "
                "photo ids. Measure with analyze_photo (tonal zones, clipping, colour cast, findings with suggested values) and look with get_preview before and after developing; "
                "both take proposed values or a preset without saving. list_presets takes a query (\"moody forest\", \"bw street\") and describes each preset. "
                "match_look copies a reference photo's look in one call. For a new job, setup_shoot with a recipe builds the shoot's collections and imports with its naming, metadata and keywords; "
                "list_templates and apply_template give the filename, metadata, keyword set, intelligent collection and export templates. Be efficient: batch every slider into one develop_set, pass report true on edits instead of a separate analyze_photo, and preview at max_size 512. Develop values use dotted ids from get_develop_controls (for "
                "example light.exposure, color.vibrance, effects.clarity); pass delta true to nudge. Long jobs (import, AI, export) wait until done. For a full "
                "plan, get the culling_workflow or develop_strategy prompt. run_command reaches every engine command listed by list_commands. The first call asks the person "
                "to allow outside agents in formlit's window; if a call is refused with a message about outside agents, tell them to open formlit and answer there, or to "
                "change AI agents in Preferences, and stop instead of retrying.")
CULLING = """How to cull a shoot in formlit.

1. find_photos with source {"kind": "previousImport"} (or a folder id from get_catalog) lists the shoot.
2. analyze_culling scores sharpness, exposure, faces and groups near-duplicates; it writes nothing visible.
3. apply_culling with pickBest true flags the best frame of each group of near-duplicates as a pick; rejectBlurry rejects frames whose sharpness score is under the threshold (35 by default) and rejectDuplicates rejects the rest of each group. Check a few with get_preview.
4. set_flag, set_rating and set_label adjust by hand. Ratings 0 to 5, flags pick, reject or none.
5. find_photos with filter {"flags": ["pick"]} gives the selects; create_collection with those ids keeps them together.
6. Nothing is deleted. Rejected photos stay in the catalog until a person removes them in the window.
"""
DEVELOP = """How to develop a photo in formlit.

1. get_photo tells you the camera, lens, exposure and current settings; get_preview shows it (long side up to 2048); analyze_photo measures it: luminance percentiles, tonal zones, clipping, colour cast and findings with suggested values.
2. auto_tone gives a balanced starting point, or a preset: list_presets with a query finds one by purpose, and get_preview or analyze_photo with preset and amount previews it before apply_preset. develop_set refines. Basic ids: wb.temp, wb.tint, light.exposure, light.contrast, light.highlights, light.shadows, light.whites, light.blacks, effects.texture, effects.clarity, effects.dehaze, color.vibrance, color.saturation. get_develop_controls lists every id with its range.
3. Preview a change before committing: get_preview and analyze_photo with values render the proposal without saving it. Colour grading (grading.shadows.hue, .sat, grading.blending, grading.balance) reads best at saturation 7 to 20.
4. Local edits: add_ai_mask with kind sky, subject, background, people or depth and an adjust object (exposure, contrast, highlights, shadows, temp, tint, saturation, clarity, dehaze, texture, sharpness, noise). add_gradient_mask adds a linear or radial mask.
5. Presets: list_presets then apply_preset with an amount. sync_settings copies one photo's look to others, by group (whiteBalance, basicTone, presence, toneCurve, colorMixer, colorGrading, treatment, detail, lensCorrections, transform, effects, calibration, profile, crop, masks); with no groups it copies everything except crop, masks, spots and red eye.
6. Geometry: auto_straighten levels the horizon; upright applies auto, level, vertical or full perspective correction.
7. Check with get_preview after every step; undo steps back one change.
8. Deliver with export_photos (a preset such as builtin.web, or settings) to an absolute folder.
"""
PROMPTS = [
    {"name": "culling_workflow", "title": "Cull a shoot", "description": "Score, group, pick and reject a shoot with formlit's tools.", "arguments": []},
    {"name": "develop_strategy", "title": "Develop a photo", "description": "The order formlit's develop tools work best in, with the setting ids.", "arguments": []},
] + [{"name": k, "title": v["title"], "description": v["description"], "arguments": []} for k, v in WORKFLOWS.items()]
ALLOW_DELETE = os.environ.get("FORMLIT_MCP_ALLOW_DELETE") == "1"
BLOCKED = {"photo.delete", "folder.remove", "catalog.open", "catalog.create", "agents.respond", "demo.open"}
NEVER = {"agents.respond"}
PERSON_PREFS = {"outsideAgents", "claudeBin", "codexBin", "cursorBin", "antigravityBin", "grokBin", "opencodeBin", "ollamaBin", "claudeFirstMessage", "claudeFolder", "editors", "agentFolders", "providers", "assistant"}
WINDOW_ONLY = {"terminal", "claudecode", "chat", "extensions", "providers", "assistant"}
LIST_CACHE = {"ttlMs": 60_000, "cacheScope": "private"}
SESSIONS: dict[str, str] = {}
MAX_SESSIONS = 64


NO_ALWAYS = frozenset({"run_command", "extension_command"})


def _hints(*, readOnlyHint: bool, destructiveHint: bool, idempotentHint: bool, openWorldHint: bool) -> dict:
    hints = {"readOnlyHint": readOnlyHint, "destructiveHint": destructiveHint, "idempotentHint": idempotentHint, "openWorldHint": openWorldHint}
    bad = [k for k, v in hints.items() if not isinstance(v, bool)]
    if bad:
        raise TypeError(f"{', '.join(bad)} must be true or false")
    if readOnlyHint and destructiveHint:
        raise ValueError("a read-only tool cannot be destructive")
    return hints


def _tool(name: str, title: str, hints: dict, description: str, props: dict, required: list[str] | None = None) -> dict:
    if not isinstance(title, str) or not title.strip() or title == name:
        raise ValueError(f"tool {name} needs a human title")
    if not isinstance(hints, dict) or sorted(hints) != sorted(("readOnlyHint", "destructiveHint", "idempotentHint", "openWorldHint")):
        raise TypeError(f"tool {name}: hints come from _hints with all four booleans")
    hints = _hints(**hints)
    unknown = sorted(set(required or []) - set(props))
    if unknown:
        raise ValueError(f"tool {name} requires arguments it does not list: {', '.join(unknown)}")
    return {"name": name, "title": title, "description": description,
            "inputSchema": {"type": "object", "properties": props, "required": required or [], "additionalProperties": False},
            "annotations": {"title": title, **hints}}


IDS = {"type": "array", "items": {"type": "integer"}, "description": "Photo ids from find_photos."}
OVERWRITE = {"type": "boolean", "default": False, "description": "Replace an existing file, or write into a folder that already holds files; without it formlit refuses."}
ID = {"type": "integer", "description": "A photo id from find_photos."}
WAIT = {"type": "boolean", "default": True, "description": "Wait for the job to finish (default) or return its task id."}


def _cmd(cid: str, **params: Any) -> Any:
    return dispatch(cid, {k: v for k, v in params.items() if v is not None})


def _control_maps(args: dict) -> dict:
    r = _cmd("ai.controlMaps", id=int(args["id"]), kinds=args.get("kinds") or ["edges", "lines", "depth", "subject"], size=768)
    kinds = [k for k in ("edges", "lines", "depth", "subject") if isinstance(r.get(k), str)]
    return {"__images": [r[k].split(",", 1)[1] for k in kinds], "meta": {"images": kinds, "lineCount": r.get("lineCount"), "missing": r.get("missing")}}


def _remove(args: dict) -> dict:
    pid = int(args["id"])
    spot = {"points": [[float(args["x"]), float(args["y"])]], "size": float(args.get("size", 0.03)), "source": None, "feather": 0, "opacity": 100, "mode": "remove",
            "detect": bool(args.get("detect", True)), "shadows": bool(args.get("shadows", False)), "seed": int(args.get("seed", 0))}
    if args.get("keep_lines"):
        spot["keepLines"] = True
    if args.get("sample_same_surface"):
        spot["sampleFrom"] = "sameSurface"
    elif args.get("sample_same_depth"):
        spot["sampleFrom"] = "sameDepth"
    elif args.get("sample_from"):
        spot["sampleFrom"] = [float(v) for v in args["sample_from"]][:4]
    got = _cmd("develop.removeFill", id=pid, spot=spot, detect=spot["detect"], shadows=spot["shadows"], seed=spot["seed"])
    spot.update(patch=got["patch"], variants=got["variants"])
    spots = (_cmd("develop.get", id=pid)["settings"].get("spots") or []) + [spot]
    _cmd("develop.update", ids=[pid], patch={"spots": spots}, label="Remove")
    return {"id": pid, "spot": len(spots) - 1, "variants": len(got["variants"]), "shadows": got.get("shadows"), "seed": spot["seed"]}


def _describe(args: dict) -> dict:
    st = _cmd("search.status")
    if st["ready"] and st["missing"]:
        if st["missing"] <= 500:
            _cmd("search.index", wait=True)
        else:
            _cmd("search.status", start=True)
    out = _cmd("search.describe", text=args["text"], ids=args.get("ids"), limit=args.get("limit", 50), strict=args.get("strict", False))
    if out["missing"]:
        out["note"] = f"{out['missing']} photos are still being indexed in the background; search again later to include them"
    return out


def _straighten(args: dict) -> dict:
    from app.develop.geometry import crop_fit_angle
    from app.engine import catalog as catalog_mod
    from app.engine.commands import resolve_ids
    out = []
    for pid in resolve_ids(args.get("ids")):
        angle = float(dispatch("develop.autoStraighten", {"id": pid})["angle"])
        r = catalog_mod.get().row("SELECT width, height FROM photos WHERE id=?", (pid,))
        w, h = (float(r["width"] or 3), float(r["height"] or 2)) if r else (3.0, 2.0)
        rect = [round(v, 6) for v in crop_fit_angle(w, h, angle)]
        dispatch("develop.update", {"ids": [pid], "patch": {"crop": {"angle": angle, "rect": rect}}, "label": "Auto Straighten"})
        out.append({"id": pid, "angle": angle})
    return {"photos": out}


def _preview(args: dict) -> dict:
    from PIL import Image
    from app.develop import settings as S
    from app.engine.records import loads
    from app.services import previews
    pid = int(args["id"])
    long = max(64, min(2048, int(args.get("max_size", 1024))))
    dev = None
    if args.get("values") or args.get("before") or args.get("preset"):
        row = catalog_mod.get().row("SELECT develop FROM photos WHERE id=?", (pid,))
        if row is None:
            raise CommandError(f"No photo with id {pid}", 404)
        dev = {} if args.get("before") else json.loads(json.dumps(loads(row["develop"], {})))
        if args.get("preset") and not args.get("before"):
            from app.engine import presets
            dev = presets.blended(dev, str(args["preset"]), float(args.get("amount", 100)))
        for k, v in (args.get("values") or {}).items():
            S.put(dev, k, float(v))
    rgb = previews.render_rgb8(pid, long, dev)
    buf = io.BytesIO()
    Image.fromarray(rgb, "RGB").save(buf, "JPEG", quality=88)
    meta = {"id": pid, "width": int(rgb.shape[1]), "height": int(rgb.shape[0]), "proposed": bool(args.get("values") or args.get("preset")), "before": bool(args.get("before"))}
    if args.get("analyze"):
        from app.engine import cmd_analyze
        meta["analysis"] = cmd_analyze.quick(pid, rgb)
    return {"__image": base64.b64encode(buf.getvalue()).decode(), "meta": meta}


def _report(args: dict, result: Any, ids: Any) -> Any:
    if not args.get("report"):
        return result
    from app.engine import cmd_analyze
    from app.engine.commands import resolve_ids
    out = result if isinstance(result, dict) else {"result": result}
    out["report"] = [cmd_analyze.quick(p) for p in resolve_ids(ids)[:12]]
    return out


REPORT = {"type": "boolean", "default": False, "description": "Return a compact measurement of each changed photo (median, end points, contrast, clipping, saturation, cast, issues) so no separate analyze_photo call is needed."}


def _find(args: dict) -> dict:
    res = _cmd("library.query", source=args.get("source") or {"kind": "all"}, filter=args.get("filter"), sort=args.get("sort"), stacks=False)
    ids = list(res.get("ids") or [])
    limit = int(args.get("limit", 200))
    photos = res.get("photos") or {}
    keys = {"file": "file", "t": "captureTime", "r": "rating", "f": "flag", "l": "label", "e": "edited", "w": "width", "h": "height", "kind": "kind", "gps": "gps"}
    out = []
    for pid in ids[:limit]:
        p = photos.get(str(pid)) or photos.get(pid) or {}
        out.append({"id": pid, **{v: p.get(k) for k, v in keys.items() if p.get(k) not in (None, "")}})
    return {"total": len(ids), "returned": len(out), "photos": out}


def _catalog(_: dict) -> dict:
    t = _cmd("library.tree")
    cols = [{k: c[k] for k in ("id", "name", "kind", "count", "parent")} for c in t.get("collections", []) if c["kind"] != "quick"]
    folders = [{k: f[k] for k in ("id", "path", "count", "online")} for f in t.get("folders", [])]
    kws = [{"id": k["id"], "name": k["name"], "count": k["count"], "parent": k["parent"]} for k in t.get("keywords", [])]
    return {"catalog": t.get("catalog"), "folders": folders, "collections": cols, "keywords": kws[:300], "sources": ["all", "folder (id)", "collection (id)", "keyword (id)", "person (id)", "previousImport", "quick", "ids (ids)"]}


def _add_mask(args: dict, shape: dict | None = None) -> dict:
    pid = int(args["id"])
    kind = args.get("kind", "subject")
    shapes = [shape] if shape is not None else []
    if not shapes and (args.get("parts") or kind == "landscape"):
        group = "landscape" if kind == "landscape" else "people"
        shapes = _cmd("develop.aiParts", id=pid, group=group, parts=args.get("parts") or [], person=args.get("person"))["shapes"]
    elif not shapes:
        shapes = [_cmd("develop.aiMask", id=pid, kind=kind, box=args.get("box"))["shape"]]
    empty = [str(s.get("part") or s.get("kind")) for s in shapes if "coverage" in s and float(s["coverage"]) < 0.002]
    shapes = [s for s in shapes if "coverage" not in s or float(s["coverage"]) >= 0.002]
    if not shapes:
        raise CommandError(f"The {', '.join(empty)} mask came out empty: the model found nothing there in this photo, so no mask was added. Try another kind (subject, people, a box with object) or a gradient.", 422)
    edge = {k: max(-100.0 if k == "shift" else 0.0, min(100.0, float(args[k]))) for k in ("refine", "shift", "feather") if args.get(k) is not None}
    if edge:
        shapes = [{**s, **edge} if s.get("kind") in ("subject", "sky", "background", "object", "people", "landscape") else s for s in shapes]
    shape = shapes[0]
    dev = _cmd("develop.get", id=pid)["settings"]
    masks = list(dev.get("masks") or [])
    mid = max([int(m.get("id", 0)) for m in masks] + [0]) + 1
    masks.append({"id": mid, "name": args.get("name") or f"{str(shape.get('label') or shape.get('kind', 'Mask')).title()} {mid}", "visible": True,
                  "components": [{"shape": s, "op": "add"} for s in shapes], "adjust": args.get("adjust") or {}})
    _cmd("develop.update", ids=[pid], patch={"masks": masks}, label=f"Add {shape.get('kind', 'mask')} mask")
    out = {"id": pid, "mask": mid, "masks": len(masks), "coverage": {str(s.get("part") or s.get("kind")): s["coverage"] for s in shapes if "coverage" in s}}
    if empty:
        out["empty"] = empty
    return out


def _gradient(args: dict) -> dict:
    kind = args.get("kind", "linear")
    if kind == "radial":
        shape = {"kind": "radial", "center": args.get("center") or [0.5, 0.5], "rx": float(args.get("rx", 0.3)), "ry": float(args.get("ry", 0.25)), "angle": float(args.get("angle", 0)),
                 "feather": float(args.get("feather", 50)), "invert": bool(args.get("invert", False))}
    else:
        shape = {"kind": "linear", "start": args.get("start") or [0.5, 0.0], "end": args.get("end") or [0.5, 0.45]}
    return _add_mask(args, shape)


def _snapshot(args: dict) -> Any:
    action = args.get("action")
    if action == "create":
        if args.get("id") is None:
            raise CommandError("snapshot create needs id (the photo) and a name")
        return _cmd("snapshot.create", id=args["id"], name=args.get("name") or "")
    if action == "list":
        if args.get("id") is None:
            raise CommandError("snapshot list needs id (the photo)")
        return _cmd("snapshot.list", id=args["id"])
    if action == "apply":
        if args.get("snapshot") is None:
            raise CommandError("snapshot apply needs snapshot (an id from snapshot list)")
        return _cmd("snapshot.apply", snapshot=args["snapshot"])
    raise CommandError("action is create, list or apply")


def _apply_template(args: dict) -> Any:
    kind, ref = args.get("kind"), args.get("template")
    if kind == "metadata":
        return _cmd("template.applyMetadata", ids=args.get("ids"), template=ref, values=args.get("values"))
    if kind == "keywordSet":
        return _cmd("template.applyKeywords", ids=args.get("ids"), set=ref, keywords=args.get("keywords"))
    if kind == "filename":
        return _cmd("template.rename", ids=args.get("ids"), template=ref, custom=args.get("custom") or "", preview=args.get("preview", False))
    if kind == "smartCollection":
        return _cmd("template.smartCollection", template=ref, name=args.get("name") or "", within=args.get("within"), parent=args.get("parent"))
    raise CommandError("kind is metadata, keywordSet, filename or smartCollection")


def _params(args: dict) -> dict:
    raw = args.get("params", args.get("args"))
    if isinstance(raw, str):
        try:
            raw = json.loads(raw) if raw.strip() else {}
        except ValueError:
            raise CommandError("params must be an object, for example {\"command\": \"ai.download\", \"params\": {\"model\": \"objects\"}}") from None
    out = dict(raw) if isinstance(raw, dict) else {}
    skip = {"command", "params", "args"} | ({"id"} if not args.get("command") else set())
    for k, v in args.items():
        if k not in skip:
            out.setdefault(k, v)
    return out


def _refuse_command(cid: str, params: dict) -> None:
    if cid.split(".")[0] in WINDOW_ONLY:
        raise CommandError(f"{cid} is only available in the formlit window, so a person runs it.", 403)
    if cid in NEVER or (cid in BLOCKED and not ALLOW_DELETE):
        raise CommandError(f"{cid} is only available in the formlit window, so a person confirms it.", 403)
    values = params.get("values")
    if cid == "prefs.set" and isinstance(values, dict) and PERSON_PREFS & set(values):
        raise CommandError(f"prefs.set cannot change {', '.join(sorted(PERSON_PREFS & set(values)))}: a person changes these in formlit's Preferences.", 403)
    if window_only(cid, params):
        raise CommandError(WINDOW_REFUSED, 403)
    _refuse_service_change(cid, params)


def _run_command(args: dict) -> Any:
    cid = str(args.get("command") or args.get("id") or "")
    params = _params(args)
    _refuse_command(cid, params)
    return dispatch(cid, params)


def _show(args: dict) -> dict:
    events.publish("agent.show", module=args.get("module"), photo=args.get("photo"), reference=args.get("reference"), source=args.get("source"), message=args.get("message"))
    return {"shown": True, "note": "The formlit window follows when it is open."}


TOOLS: list[tuple[dict, Callable[[dict], Any]]] = [
    (_tool("get_catalog", "Read the catalog", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False),
           "The catalog: name and counts, folders (id, path, count), collections (id, name, kind, count) and keywords. Use the ids as find_photos sources.", {}), _catalog),
    (_tool("find_photos", "Find photos", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Lists photos: source picks where (kind all, folder, collection, keyword, person, previousImport, quick, ids), filter narrows (text, which also takes field operators such as iso>=3200, rating>=3, camera:x100, lens:35; rating with ratingOp >= <= =, flags [pick reject none], labels, kinds [raw jpeg video...], edited, cameras, lenses, keywords [ids], dates [YYYY or YYYY-MM-DD]), sort orders (by captureTime, importTime, editTime, fileName, rating; desc). Returns ids with file, capture time, rating, flag, label and size.",
           {"source": {"type": "object"}, "filter": {"type": "object"}, "sort": {"type": "object"}, "limit": {"type": "integer", "minimum": 1, "maximum": 5000, "default": 200}}), _find),
    (_tool("get_photo", "Read one photo", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False),
           "One photo in full: path, camera, lens, exposure, GPS, metadata, keywords, collections and develop settings.", {"id": ID}, ["id"]), lambda a: _cmd("photo.get", id=a["id"])),
    (_tool("get_preview", "Look at a photo as developed", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False), "The photo as developed, as a JPEG image (long side max_size; 512 is enough to judge a look and costs a quarter of 1024). values renders proposed develop values without saving them; preset (an id or name from list_presets) with amount previews a preset before apply_preset; before true shows it with no edits; analyze true adds the compact measurement of the same render.",
           {"id": ID, "max_size": {"type": "integer", "minimum": 64, "maximum": 2048, "default": 768}, "values": {"type": "object", "description": "Develop ids to values, e.g. {\"light.exposure\": 0.5}."},
            "preset": {"type": "string"}, "amount": {"type": "number", "minimum": 0, "maximum": 200, "default": 100}, "before": {"type": "boolean", "default": False}, "analyze": {"type": "boolean", "default": False}}, ["id"]), _preview),
    (_tool("analyze_photo", "Measure a photo", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Measures a photo as developed, or with proposed values or a preset without saving: luminance percentiles and tonal zones (blacks, shadows, midtones, highlights, whites), clipping, saturation, colour cast in neutral areas, the share and strength of each colour-mixer band, and findings with suggested develop values. Use it before and after edits instead of judging exposure by eye. Pass ids instead of id for one compact line per photo and the spread across the set.",
           {"id": ID, "ids": IDS, "values": {"type": "object", "description": "Proposed develop ids to values."}, "preset": {"type": "string"}, "amount": {"type": "number", "minimum": 0, "maximum": 200, "default": 100}}, []),
     lambda a: _cmd("develop.analyze", id=a.get("id"), ids=a.get("ids") if a.get("id") is None else None, values=a.get("values"), preset=a.get("preset"), amount=a.get("amount", 100))),
    (_tool("match_look", "Match a reference photo's look", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Matches photos to a reference photo's look in one call: measures the reference as developed, then adjusts each target's exposure, contrast, highlights, shadows, whites, blacks, saturation, white balance and colour-mixer saturation and luminance over several internal render rounds until tone and colour converge. Returns the changes and the distance before and after. Use it when the person points at an example (\"make these look like this one\") or to make a set consistent; then add creative grading or masks.",
           {"ids": IDS, "reference": ID, "strength": {"type": "number", "minimum": 0, "maximum": 100, "default": 100}, "tone": {"type": "boolean", "default": True}, "color": {"type": "boolean", "default": True},
            "apply": {"type": "boolean", "default": True, "description": "false returns the proposal without saving."}, "report": REPORT}, ["ids", "reference"]),
     lambda a: _report(a, _cmd("develop.match", ids=a["ids"], reference=a["reference"], strength=a.get("strength", 100), tone=a.get("tone", True), color=a.get("color", True), apply=a.get("apply", True)), a["ids"])),
    (_tool("import_photos", "Import photos", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Adds photos from folders or files (absolute paths) to the catalog the way working photographers ingest: mode add keeps them in place, copy or move put them under destination, dng copies as DNG. folderTemplate builds the folders (default {date:%Y}/{date:%Y-%m-%d}); renameTemplate renames files with tokens {custom} {shoot} {date:%Y%m%d} {seq:4} {name} {camera} {iso}; metadata applies a copyright preset to every file ({\"copyright\": ..., \"creator\": ..., \"city\": ...}); develop applies a preset id at import; backup makes a second copy in another folder; buildPreviews standard or 1:1; collection adds them to a collection id.",
           {"paths": {"type": "array", "items": {"type": "string"}}, "mode": {"type": "string", "enum": ["add", "copy", "move", "dng"], "default": "add"}, "destination": {"type": "string"},
            "folderTemplate": {"type": "string"}, "renameTemplate": {"type": "string"}, "custom": {"type": "string"}, "metadata": {"type": "object"}, "develop": {"type": "string"},
            "keywords": {"type": "array", "items": {"type": "string"}}, "collection": {"type": "integer"}, "backup": {"type": "string"}, "skipDuplicates": {"type": "boolean", "default": True},
            "buildPreviews": {"type": "string", "enum": ["", "standard", "1:1"]}, "smartPreviews": {"type": "boolean", "default": False}}, ["paths"]),
     lambda a: _cmd("library.import", paths=a["paths"], mode=a.get("mode", "add"), destination=a.get("destination") or "", keywords=a.get("keywords"), wait=True,
                    **{k: a[k] for k in ("folderTemplate", "renameTemplate", "custom", "metadata", "develop", "collection", "backup", "skipDuplicates", "buildPreviews", "smartPreviews") if k in a})),
    (_tool("refine_photos", "Refine a cull", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Lightroom's Refine Photos for a multi-pass cull: unflagged photos become rejects and picks become unflagged, so the next pass sees only the survivors. Rejects stay rejects; nothing is deleted.",
           {"ids": IDS}, ["ids"]), lambda a: _cmd("library.refine", ids=a["ids"])),
    (_tool("match_exposures", "Even out exposures", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Lightroom's Match Total Exposures: evens out the brightness of a run of photos of the same scene to the first id (the best-exposed frame), using their exposure metadata. For bracket sets and uneven series; match_look also matches colour.",
           {"ids": IDS, "report": REPORT}, ["ids"]), lambda a: _report(a, _cmd("develop.matchExposure", ids=a["ids"]), a["ids"])),
    (_tool("virtual_copy", "Make virtual copies", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Makes virtual copies (catalog-only versions that share the original file) for alternate edits such as colour and black and white, or another crop; returns the new ids.",
           {"ids": IDS, "name": {"type": "string"}}, ["ids"]), lambda a: _cmd("photo.virtualCopy", ids=a["ids"], name=a.get("name"))),
    (_tool("snapshot", "Save, list or apply develop snapshots", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Named develop states inside one photo: action create saves the current settings under name, list shows them, apply restores one by its id.",
           {"action": {"type": "string", "enum": ["create", "list", "apply"]}, "id": ID, "name": {"type": "string"}, "snapshot": {"type": "integer"}}, ["action"]),
     lambda a: _snapshot(a)),
    (_tool("setup_shoot", "Set up a shoot from a recipe", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Starts a job from a shoot recipe (wedding, portrait, headshots, event, news-sports, landscape, real-estate, product, concert, stock, family, astro; list_templates kind shoot): makes a collection set named for the shoot with All Photos and intelligent collections for Picks, To Edit, Edited, Portfolio and Rejects limited to it, in one undo step. With paths it imports straight into it with the recipe's folder and file naming, metadata template, keyword set and previews, then applies noise reduction by ISO when the recipe calls for it. values fills the metadata (creator, email, url, client, event, job; creator, email and url are remembered). Returns the stage collection ids, the recipe's export presets and its workflow prompt to follow next.",
           {"recipe": {"type": "string"}, "name": {"type": "string", "description": "the shoot, client or event, used for the set, the folders and {custom} in names"}, "values": {"type": "object"},
            "paths": {"type": "array", "items": {"type": "string"}}, "mode": {"type": "string", "enum": ["add", "copy", "move", "dng"], "default": "copy"}, "destination": {"type": "string"}, "backup": {"type": "string"},
            "skipDuplicates": {"type": "boolean", "default": True}}, ["recipe", "name"]),
     lambda a: _cmd("workflow.setupShoot", recipe=a["recipe"], name=a["name"], values=a.get("values"), paths=a.get("paths"), mode=a.get("mode", "copy"), destination=a.get("destination") or "",
                    backup=a.get("backup") or "", skipDuplicates=a.get("skipDuplicates", True))),
    (_tool("list_templates", "List templates", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Built-in templates: filename (rename patterns), folder (import folder patterns), metadata (copyright, Creative Commons, editorial, client licences), keywordSet, smartCollection, shoot (whole-job recipes) and export (delivery presets with what each is for). kind and query narrow it; the result also shows the remembered creator, email and url.",
           {"kind": {"type": "string", "enum": ["filename", "folder", "metadata", "keywordSet", "smartCollection", "shoot", "export"]}, "query": {"type": "string"}}),
     lambda a: _cmd("template.list", kind=a.get("kind"), query=a.get("query"))),
    (_tool("apply_template", "Apply a template", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Applies a template by id or name: kind metadata writes its IPTC fields (values fills creator, email, url, client, event, job); keywordSet adds its keywords (or the listed subset); filename renames the files on disk (custom fills {custom}; preview true shows the names first); smartCollection creates an intelligent collection (within limits it to a collection id, parent puts it in a set). One undo step each.",
           {"kind": {"type": "string", "enum": ["metadata", "keywordSet", "filename", "smartCollection"]}, "template": {"type": "string"}, "ids": IDS, "values": {"type": "object"},
            "keywords": {"type": "array", "items": {"type": "string"}}, "custom": {"type": "string"}, "preview": {"type": "boolean", "default": False}, "name": {"type": "string"},
            "within": {"type": "integer"}, "parent": {"type": "integer"}}, ["kind", "template"]), _apply_template),
    (_tool("noise_by_iso", "Set noise reduction by ISO", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Lightroom's ISO adaptive noise reduction: gives each photo the Noise by ISO preset for its own ISO (800, 1600, 3200, 6400, 12800 and up), Detail only, in one undo step; photos under ISO 800 or without ISO are counted and left alone. AI denoise (denoise) is still better for the worst raws.",
           {"ids": IDS, "amount": {"type": "number", "minimum": 0, "maximum": 200, "default": 100}, "report": REPORT}, ["ids"]),
     lambda a: _report(a, _cmd("develop.noiseByIso", ids=a["ids"], amount=a.get("amount", 100)), a["ids"])),
    (_tool("set_rating", "Set star ratings", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Sets star ratings, 0 to 5.", {"ids": IDS, "rating": {"type": "integer", "minimum": 0, "maximum": 5}}, ["ids", "rating"]), lambda a: _cmd("photo.rate", ids=a["ids"], rating=a["rating"])),
    (_tool("set_flag", "Set flags", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Flags photos as pick, reject or none.", {"ids": IDS, "flag": {"type": "string", "enum": ["pick", "reject", "none"]}}, ["ids", "flag"]), lambda a: _cmd("photo.flag", ids=a["ids"], flag=a["flag"])),
    (_tool("set_label", "Set colour labels", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Sets colour labels.", {"ids": IDS, "label": {"type": "string", "enum": ["red", "yellow", "green", "blue", "purple", "none"]}}, ["ids", "label"]), lambda a: _cmd("photo.label", ids=a["ids"], label=a["label"])),
    (_tool("add_keywords", "Add keywords", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Adds keywords; a | separates levels (Places|France|Paris).", {"ids": IDS, "keywords": {"type": "array", "items": {"type": "string"}}}, ["ids", "keywords"]), lambda a: _cmd("photo.addKeywords", ids=a["ids"], keywords=a["keywords"])),
    (_tool("set_metadata", "Set metadata fields", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Sets IPTC fields: title, caption, headline, creator, copyright, location, city, state, country and the rest of the Metadata panel. Codes from the active code replacement set (=code= by default) expand to their text, and variables {date}, {time}, {camera}, {lens}, {filename}, {city}, {event} and the like fill from each photo; codes not in the set come back as unknownCodes.", {"ids": IDS, "fields": {"type": "object"}}, ["ids", "fields"]), lambda a: _cmd("photo.setMeta", ids=a["ids"], fields=a["fields"])),
    (_tool("set_code_replacements", "Save a code replacement set", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=True, openWorldHint=False), "Saves a code replacement set for captions (one code per line: code, a tab or comma, the replacement, such as a team roster '23<TAB>LeBron James (23) of the Los Angeles Lakers') and makes it active. codes.state through run_command lists the sets.",
           {"name": {"type": "string"}, "text": {"type": "string"}}, ["name", "text"]), lambda a: _cmd("codes.save", name=a["name"], text=a["text"])),
    (_tool("check_required_metadata", "Check required metadata", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Which photos are missing required metadata fields (the person's list in Metadata, Required Fields, or the fields given): per photo and per field. Run it before export_photos for editorial delivery.",
           {"ids": IDS, "required": {"type": "array", "items": {"type": "string"}}}, ["ids"]), lambda a: _cmd("metadata.checkRequired", ids=a["ids"], required=a.get("required"))),
    (_tool("set_location", "Set or clear the GPS location", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Sets GPS coordinates (decimal degrees), or clears them when lat and lon are left out.", {"ids": IDS, "lat": {"type": "number"}, "lon": {"type": "number"}}, ["ids"]), lambda a: _cmd("photo.setGps", ids=a["ids"], lat=a.get("lat"), lon=a.get("lon"))),
    (_tool("create_collection", "Make a collection", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Makes a collection holding the photos; returns its id.", {"name": {"type": "string"}, "ids": IDS}, ["name"]), lambda a: _cmd("collection.create", name=a["name"], ids=a.get("ids") or [])),
    (_tool("add_to_collection", "Add photos to a collection", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Adds photos to a collection by id.", {"collection": {"type": "integer"}, "ids": IDS}, ["collection", "ids"]), lambda a: _cmd("collection.addPhotos", id=a["collection"], ids=a["ids"])),
    (_tool("stack_photos", "Stack photos", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Stacks photos together, the first on top.", {"ids": IDS}, ["ids"]), lambda a: _cmd("stack.group", ids=a["ids"])),
    (_tool("analyze_culling", "Score photos for culling", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Scores sharpness and exposure, finds faces when the faces model is installed, and groups near-duplicates. Writes the scores; changes no flags.", {"ids": IDS, "wait": WAIT}, ["ids"]), lambda a: _cmd("cull.analyze", ids=a["ids"], wait=a.get("wait", True))),
    (_tool("apply_culling", "Flag picks and rejects from cull scores", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "After analyze_culling: pickBest flags the best of each group as a pick; rejectBlurry and rejectDuplicates flag the rest as rejects.",
           {"ids": IDS, "pickBest": {"type": "boolean", "default": True}, "rejectBlurry": {"type": "boolean", "default": False}, "rejectDuplicates": {"type": "boolean", "default": False},
            "threshold": {"type": "number", "minimum": 0, "maximum": 100, "default": 35, "description": "Sharpness score under which rejectBlurry rejects."}}, ["ids"]),
     lambda a: _cmd("cull.apply", ids=a["ids"], pickBest=a.get("pickBest", True), rejectBlurry=a.get("rejectBlurry", False), rejectDuplicates=a.get("rejectDuplicates", False), threshold=a.get("threshold", 35))),
    (_tool("get_cull_groups", "Read near-duplicate groups", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False), "After analyze_culling: the photos in the order given, gathered into near-duplicate groups with the best frame of each, and each photo's sharpness, exposure, eyes-open and per-face scores (face boxes 0 to 1 across the photo as shown). The same view the window's Cull mode shows.",
           {"ids": IDS}, ["ids"]), lambda a: _cmd("cull.groups", ids=a["ids"])),
    (_tool("find_faces", "Find faces", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Finds faces in the photos (all when ids is left out) and groups them by person.", {"ids": IDS, "wait": WAIT}), lambda a: _cmd("ai.findFaces", ids=a.get("ids"), all=not a.get("ids"), wait=a.get("wait", True))),
    (_tool("list_people", "List people", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False),
           "Named people with counts, and unnamed face groups with their face and photo ids.", {}), lambda a: _cmd("people.list")),
    (_tool("name_person", "Name a person", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Names a group of faces (face ids from list_people); adds a People keyword to their photos.", {"faces": {"type": "array", "items": {"type": "integer"}}, "name": {"type": "string"}}, ["faces", "name"]), lambda a: _cmd("people.name", faces=a["faces"], name=a["name"])),
    (_tool("get_develop_controls", "List develop controls", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False),
           "Every develop setting id with its label, range and default, the local (mask) adjustment ids, white balance presets and crop aspects.", {}), lambda a: _cmd("develop.controls")),
    (_tool("get_develop", "Read develop settings", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False),
           "A photo's develop settings and their effective values.", {"id": ID}, ["id"]), lambda a: _cmd("develop.get", id=a["id"])),
    (_tool("develop_set", "Set develop values", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Sets develop values on photos in one undo step: values maps ids from get_develop_controls to numbers (send every change together rather than one call per slider); delta true adds to the current values; report true returns the measurement after the change.",
           {"ids": IDS, "values": {"type": "object"}, "delta": {"type": "boolean", "default": False}, "report": REPORT}, ["ids", "values"]),
     lambda a: _report(a, _cmd("develop.set", ids=a["ids"], values=a["values"], delta=a.get("delta", False)), a["ids"])),
    (_tool("develop_patch", "Change develop settings", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Merges a nested develop object into the photos' settings: treatment (\"color\" or \"bw\"), crop (rect [x0,y0,x1,y1] 0 to 1, angle), geometry, masks, curve points. Plain numbers such as grading.shadows.hue go through develop_set.", {"ids": IDS, "patch": {"type": "object"}, "label": {"type": "string"}, "report": REPORT}, ["ids", "patch"]),
     lambda a: _report(a, _cmd("develop.update", ids=a["ids"], patch=a["patch"], label=a.get("label") or "Agent edit"), a["ids"])),
    (_tool("auto_tone", "Auto tone", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Auto exposure, contrast, highlights, shadows, whites and blacks, like the Auto button.", {"ids": IDS}, ["ids"]), lambda a: _cmd("develop.auto", ids=a["ids"])),
    (_tool("auto_white_balance", "Auto white balance", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Auto white balance.", {"ids": IDS}, ["ids"]), lambda a: _cmd("develop.autoWhiteBalance", ids=a["ids"])),
    (_tool("reset_develop", "Reset develop settings", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False),
           "Resets develop settings to defaults (undoable).", {"ids": IDS}, ["ids"]), lambda a: _cmd("develop.reset", ids=a["ids"])),
    (_tool("list_presets", "List develop presets", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Develop presets with ids for apply_preset, each with its group, a description of what it does and what it suits, and tags. query (for example \"moody forest\", \"portrait warm\", \"bw street\") and group narrow the list.",
           {"query": {"type": "string"}, "group": {"type": "string"}}), lambda a: _cmd("preset.list", query=a.get("query"), group=a.get("group"))),
    (_tool("apply_preset", "Apply a develop preset", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Applies a develop preset at an amount (0 to 200 percent).", {"ids": IDS, "preset": {"type": "string"}, "amount": {"type": "number", "minimum": 0, "maximum": 200, "default": 100}, "report": REPORT}, ["ids", "preset"]),
     lambda a: _report(a, _cmd("preset.apply", ids=a["ids"], preset=a["preset"], amount=a.get("amount", 100)), a["ids"])),
    (_tool("save_preset", "Save a develop preset", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Saves a photo's current develop settings as a user preset the person can apply in the window and that list_presets returns. groups limits what it stores (whiteBalance, basicTone, presence, toneCurve, colorMixer, bwMix, treatment, colorGrading, detail, effects, calibration, profile, masks); by default everything but crop, masks, spots and red eye.",
           {"id": ID, "name": {"type": "string"}, "group": {"type": "string", "default": "User Presets"}, "groups": {"type": "array", "items": {"type": "string"}}}, ["id", "name"]),
     lambda a: _cmd("preset.create", id=a["id"], name=a["name"], group=a.get("group") or "User Presets", groups=a.get("groups"))),
    (_tool("sync_settings", "Copy develop settings to other photos", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Copies develop settings from one photo to others, limited to groups when given (whiteBalance, basicTone, presence, toneCurve, colorMixer, pointColor, bwMix, treatment, colorGrading, detail, lensCorrections, transform, effects, calibration, profile, crop, masks, spots, redEye, lensBlur); with no groups, everything but crop, masks, spots and red eye.",
           {"from": ID, "ids": IDS, "groups": {"type": "array", "items": {"type": "string"}}, "report": REPORT}, ["from", "ids"]),
     lambda a: _report(a, _cmd("develop.sync", ids=a["ids"], **{"from": a["from"]}, groups=a.get("groups")), a["ids"])),
    (_tool("add_ai_mask", "Add an AI mask", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Adds a local adjustment through an AI mask: sky, subject, background, people, object (with box [x0,y0,x1,y1] 0 to 1), depth, or parts: kind people with parts (faceSkin, bodySkin, eyebrows, sclera, iris, lips, teeth, hair, clothes; person for one person by index) or kind landscape with parts (sky, water, vegetation, mountains, architecture, naturalGround, artificialGround), several parts in one mask. adjust uses local ids: exposure, contrast, highlights, shadows, whites, blacks, temp, tint, hue, saturation, texture, clarity, dehaze, sharpness, noise, plus a local colour grade: colorHue (0 to 359) with colorSat (0 to 100) tints the masked area, and curve ({\"master\"|\"red\"|\"green\"|\"blue\": [[x, y], ...]}, 0 to 1) is a local tone curve. To grade a subject and its background differently, add a subject mask and a background mask with different adjust values. The result reports each mask's coverage of the frame; an empty mask is refused. Each kind runs a local model (subject and background: U2-Net; people: U2-Net human segmentation; face, hair, eye, lip and teeth parts also need the YuNet face model; sky: the sky segmenter; object: SAM 2.1; depth: Depth Anything V2); a refusal names the exact install call.",
           {"id": ID, "kind": {"type": "string", "enum": ["sky", "subject", "background", "people", "object", "depth", "landscape"]}, "parts": {"type": "array", "items": {"type": "string"}},
            "person": {"type": "integer"}, "box": {"type": "array", "items": {"type": "number"}}, "adjust": {"type": "object"}, "name": {"type": "string"},
            "refine": {"type": "number", "minimum": 0, "maximum": 100, "description": "Refine Edge: snaps the mask edge to edges in the photo (hair, fur, soft outlines)"},
            "shift": {"type": "number", "minimum": -100, "maximum": 100, "description": "Shift Edge: grows (positive) or shrinks (negative) the mask, up to 2 percent of the long side"},
            "feather": {"type": "number", "minimum": 0, "maximum": 100, "description": "Feather: softens the edge, up to 3 percent of the long side"}}, ["id", "kind"]), _add_mask),
    (_tool("add_gradient_mask", "Add a gradient mask", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Adds a linear gradient (start and end points, 0 to 1 of the frame) or a radial gradient (center, rx, ry, feather, invert) with local adjust values.",
           {"id": ID, "kind": {"type": "string", "enum": ["linear", "radial"]}, "start": {"type": "array", "items": {"type": "number"}}, "end": {"type": "array", "items": {"type": "number"}},
            "center": {"type": "array", "items": {"type": "number"}}, "rx": {"type": "number"}, "ry": {"type": "number"}, "feather": {"type": "number"}, "invert": {"type": "boolean"}, "adjust": {"type": "object"}}, ["id", "kind"]), _gradient),
    (_tool("add_layer", "Add an adjustment layer", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Adds an adjustment layer: the photo's colour and tone settings copied into a layer you change separately (any develop control id except white balance, crop, geometry, lens corrections, noise reduction and profile, so tone curves, colour mixer, grading and effects too), blended through a mask (subject, sky, background, people, object, photo for the whole frame, or the id or name of an existing mask) at an opacity. Masks only reach 17 local sliders; layers reach everything. values maps control ids to absolute values for the layer.",
           {"id": ID, "values": {"type": "object"}, "mask": {"type": "string"}, "invert": {"type": "boolean"}, "opacity": {"type": "number", "minimum": 0, "maximum": 100, "default": 100},
            "name": {"type": "string"}, "refine": {"type": "number"}, "shift": {"type": "number"}, "feather": {"type": "number"}}, ["id"]),
     lambda a: _cmd("develop.addLayer", id=a["id"], values=a.get("values"), mask=a.get("mask"), invert=a.get("invert", False), opacity=a.get("opacity", 100), name=a.get("name", ""),
                    refine=a.get("refine"), shift=a.get("shift"), feather=a.get("feather"))),
    (_tool("set_layer", "Change an adjustment layer", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Changes an adjustment layer by id, name or position: values (control ids to absolute values), opacity, visible, name, mask, invert; remove true deletes it. get_develop lists a photo's layers.",
           {"id": ID, "layer": {"type": "string"}, "values": {"type": "object"}, "opacity": {"type": "number", "minimum": 0, "maximum": 100}, "visible": {"type": "boolean"},
            "name": {"type": "string"}, "mask": {"type": "string"}, "invert": {"type": "boolean"}, "remove": {"type": "boolean"}}, ["id", "layer"]),
     lambda a: _cmd("develop.setLayer", id=a["id"], layer=a["layer"], values=a.get("values"), opacity=a.get("opacity"), visible=a.get("visible"), name=a.get("name"),
                    mask=a.get("mask"), invert=a.get("invert"), remove=a.get("remove", False))),
    (_tool("auto_straighten", "Straighten the horizon", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Levels the horizon from the lines in the photo.", {"ids": IDS}, ["ids"]), _straighten),
    (_tool("upright", "Correct perspective", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Perspective correction: auto, level, vertical or full.", {"ids": IDS, "mode": {"type": "string", "enum": ["auto", "level", "vertical", "full", "off"]}}, ["ids", "mode"]), lambda a: _cmd("develop.upright", ids=a["ids"], mode=a["mode"])),
    (_tool("denoise", "Denoise into a new DNG", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "AI Denoise: writes an enhanced DNG next to each raw and stacks it.", {"ids": IDS, "amount": {"type": "number", "minimum": 0, "maximum": 100, "default": 50}, "wait": WAIT}, ["ids"]),
     lambda a: _cmd("ai.denoise", ids=a["ids"], amount=a.get("amount", 50), wait=a.get("wait", True))),
    (_tool("super_resolution", "Double the resolution into a new DNG", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Doubles the resolution into an enhanced DNG, stacked with the original.", {"ids": IDS, "wait": WAIT}, ["ids"]), lambda a: _cmd("ai.superResolution", ids=a["ids"], wait=a.get("wait", True))),
    (_tool("merge_hdr", "Merge brackets into an HDR DNG", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Merges bracketed exposures into an HDR DNG, stacked with the brackets.", {"ids": IDS, "deghost": {"type": "string", "enum": ["off", "low", "medium", "high"], "default": "off"}, "wait": WAIT}, ["ids"]),
     lambda a: _cmd("ai.hdrMerge", ids=a["ids"], deghost=a.get("deghost", "off"), wait=a.get("wait", True))),
    (_tool("merge_focus_stack", "Merge a focus stack into a DNG", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Merges photos of one scene focused at different distances (macro, product, landscape near-to-far) into a DNG sharp throughout: aligned for focus breathing, sharpest frame kept at each point, cropped to the shared area. Check the result with get_preview.",
           {"ids": IDS, "align": {"type": "boolean", "default": True}, "autoCrop": {"type": "boolean", "default": True}, "createStack": {"type": "boolean", "default": True}, "wait": WAIT}, ["ids"]),
     lambda a: _cmd("ai.focusStack", ids=a["ids"], align=a.get("align", True), autoCrop=a.get("autoCrop", True), createStack=a.get("createStack", True), wait=a.get("wait", True))),
    (_tool("merge_astro_stack", "Stack night-sky frames into a DNG", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Stacks night-sky frames shot from a tripod into one clean DNG: aligns on the stars as the sky turns, removes hot pixels, and averages with outlier rejection (satellites, planes and meteors vanish; noise falls by about the square root of the frame count). ground fixed keeps the landscape sharp (needs the sky model), aligned moves everything with the stars. Check the result with get_preview.",
           {"ids": IDS, "reject": {"type": "string", "enum": ["sigma", "median", "mean"], "default": "sigma"}, "ground": {"type": "string", "enum": ["fixed", "aligned"], "default": "fixed"},
            "createStack": {"type": "boolean", "default": True}, "wait": WAIT}, ["ids"]),
     lambda a: _cmd("ai.astroStack", ids=a["ids"], reject=a.get("reject", "sigma"), ground=a.get("ground", "fixed"), createStack=a.get("createStack", True), wait=a.get("wait", True))),
    (_tool("proofing_gallery", "Make a client proofing gallery", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Makes a client proofing gallery folder with no account or server: the client opens index.html in any browser, picks, rejects, rates and comments, and sends back a selections file for import_client_selections. Returns the folder; zip it to send.",
           {"ids": IDS, "title": {"type": "string"}, "note": {"type": "string", "description": "a line for the client, such as how many to pick and by when"}, "size": {"type": "integer", "default": 1600}, "folder": {"type": "string"},
            "limit": {"type": "integer", "default": 0, "description": "most photos the client may pick (the package size); 0 for no limit"}}, ["ids", "title"]),
     lambda a: _cmd("proof.export", ids=a["ids"], title=a["title"], note=a.get("note", ""), size=a.get("size", 1600), limit=a.get("limit", 0), **({"folder": a["folder"]} if a.get("folder") else {}), wait=True)),
    (_tool("import_client_selections", "Apply a client's selections", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Applies a client's selections from a proofing gallery: picks and rejects as flags, stars as ratings, comments onto the photos, and a collection of the picks.",
           {"path": {"type": "string", "description": "the selections .json file"}, "text": {"type": "string", "description": "or its text"}, "flags": {"type": "boolean", "default": True}, "ratings": {"type": "boolean", "default": True}}, []),
     lambda a: _cmd("proof.import", path=a.get("path", ""), text=a.get("text", ""), flags=a.get("flags", True), ratings=a.get("ratings", True))),
    (_tool("search_photos_by_description", "Search photos by description", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Finds photos by what is in them from a plain description, such as 'bride and groom under an umbrella' or 'empty road through a desert', best match first with a score from 0 to 1. Works without keywords; runs on this computer (needs the search model, installed with ai.download model search). Indexes new photos first. ids limits the search to those photos; strict keeps only close matches.",
           {"text": {"type": "string"}, "ids": IDS, "limit": {"type": "integer", "default": 50}, "strict": {"type": "boolean", "default": False}}, ["text"]),
     _describe),
    (_tool("find_similar_photos", "Find similar photos", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Photos that look most like a given one (same scene, subject or look, not only exact duplicates), most similar first with a similarity from 0 to 1.",
           {"id": {"type": "integer"}, "limit": {"type": "integer", "default": 30}}, ["id"]),
     lambda a: _cmd("search.similar", id=a["id"], limit=a.get("limit", 30))),
    (_tool("check_my_style", "Measure how well the person's style is learnt", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Before apply_my_style: measures on this catalog how close it gets to the person's own edits (each edited photo predicted from the others), beside the average edit and no edit, as exposure in stops and other sliders in points. better says whether it beats both. Changes nothing.",
           {"k": {"type": "integer", "default": 5}}, []),
     lambda a: _cmd("develop.styleCheck", k=a.get("k", 5))),
    (_tool("apply_my_style", "Develop in the person's own style", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Develops photos the way the person edits: learns from their already edited photos (at least three, indexed for search) and gives each photo the tone and presence settings of the edited photos most like it, weighted by likeness, with exposure matched to its brightness. amount 0 to 100 blends with the current settings; one undo step. Returns which photos each was learned from. Check with get_preview.",
           {"ids": IDS, "amount": {"type": "number", "default": 100}, "k": {"type": "integer", "default": 5}}, ["ids"]),
     lambda a: _cmd("develop.applyStyle", ids=a["ids"], amount=a.get("amount", 100), k=a.get("k", 5))),
    (_tool("get_control_maps", "Read a photo's structure maps", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Structure maps of a photo as images: edges (what Edge Range masks select), straight lines, depth (near is bright) and subject, to plan masks and Remove (Same Depth and Same Surface sampling). Read only.",
           {"id": {"type": "integer"}, "kinds": {"type": "array", "items": {"type": "string", "enum": ["edges", "lines", "depth", "subject"]}}}, ["id"]),
     _control_maps),
    (_tool("remove_object", "Remove an object", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Generative remove at a point (x, y from 0 to 1 across the photo): detect grows the area to the whole object under the point, shadows also takes the shadow it casts and its reflection below it. Three fills are made, plainest first (least new detail inside, so nothing new is invented); seed 0 gives the standard set, another number a new set. Adds a Remove spot; check with get_preview, and call again with a new seed if the fill is wrong.",
           {"id": {"type": "integer"}, "x": {"type": "number"}, "y": {"type": "number"}, "size": {"type": "number", "default": 0.03, "description": "brush radius as a fraction of the long side"},
            "detect": {"type": "boolean", "default": True}, "shadows": {"type": "boolean", "default": False}, "seed": {"type": "integer", "default": 0},
            "sample_from": {"type": "array", "items": {"type": "number"}, "description": "[x0, y0, x1, y1] from 0 to 1: copy only from this area (for example clean sky or plain wall)"},
            "sample_same_depth": {"type": "boolean", "default": False, "description": "copy only from parts of the photo at the same distance as the area around the object (needs the depth model)"},
            "sample_same_surface": {"type": "boolean", "default": False, "description": "copy only from the surface the object sits on or against (wall, floor, sky, water), segmented around it (needs the objects model)"},
            "keep_lines": {"type": "boolean", "default": False, "description": "carry straight lines and edges that cross the object (tile joints, railings, horizons, window frames) through the fill"}}, ["id", "x", "y"]),
     _remove),
    (_tool("merge_flash_blend", "Blend a flash bracket into a DNG", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Real estate and interiors: blends a tripod bracket into one DNG. Ambient frames are merged as HDR; a flash frame gives the room clean colour (flambient: light from the ambient frames, colour from the flash); windows are pulled from the darker frames in darken mode so frames and mullions stay and flash reflections on glass go. flash names the flash frame (else the one tagged Flash fired); windowEv sets how many stops the view sits above the room. Check with get_preview.",
           {"ids": IDS, "flash": {"type": "integer"}, "flashAmount": {"type": "number", "default": 50}, "colorAmount": {"type": "number", "default": 100},
            "windowPull": {"type": "boolean", "default": True}, "windowEv": {"type": "number", "default": 1}, "createStack": {"type": "boolean", "default": True},
            "perWindow": {"type": "boolean", "default": True, "description": "each window its own exposure, so a sunlit and a shaded window both read"}}, ["ids"]),
     lambda a: _cmd("ai.flashBlend", ids=a["ids"], flash=a.get("flash"), flashAmount=a.get("flashAmount", 50), colorAmount=a.get("colorAmount", 100), windowPull=a.get("windowPull", True),
                    windowEv=a.get("windowEv", 1), createStack=a.get("createStack", True), perWindow=a.get("perWindow", True), wait=True)),
    (_tool("retouch_skin", "Retouch skin", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Batch skin retouching for a portrait session: on every photo with a face, a Skin Retouch mask over face and body skin (smooth softens texture, shine tames bright skin) and heal spots on blemishes it finds (red spots only while keepFreckles is on, so freckles and moles stay). Everything lands as normal editable settings; photos without a face are skipped; running again replaces its own mask and spots. Check a result with get_preview. Needs the faces and people models.",
           {"ids": IDS, "smooth": {"type": "number", "default": 40}, "shine": {"type": "number", "default": 0}, "blemishes": {"type": "boolean", "default": True},
            "sensitivity": {"type": "number", "default": 50}, "keepFreckles": {"type": "boolean", "default": True},
            "maxSize": {"type": "number", "default": 3, "description": "largest spot healed, percent of the face width (0.5 to 8); raise for larger marks, lower to leave moles"}}, ["ids"]),
     lambda a: _cmd("retouch.skin", ids=a["ids"], smooth=a.get("smooth", 40), shine=a.get("shine", 0), blemishes=a.get("blemishes", True), sensitivity=a.get("sensitivity", 50), keepFreckles=a.get("keepFreckles", True), maxSize=a.get("maxSize", 3), wait=True)),
    (_tool("session", "Manage a studio session", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "A studio session: a folder with Capture, Selects, Output and Trash; tethered shots land in Capture, exports default to Output, and each photo's settings are kept in the folder so it opens on any machine. action state shows the open session and its folders (ids for find_photos by folder), new makes one (parent folder and name), open opens a session folder or .flsession file and brings back saved settings, close closes it.",
           {"action": {"type": "string", "enum": ["state", "new", "open", "close"]}, "parent": {"type": "string"}, "name": {"type": "string"}, "path": {"type": "string"}}, ["action"]),
     lambda a: _cmd({"state": "session.state", "new": "session.new", "open": "session.open", "close": "session.close"}[a["action"]],
                    **({"parent": a.get("parent", ""), "name": a.get("name", "")} if a["action"] == "new" else {"path": a.get("path", "")} if a["action"] == "open" else {}))),
    (_tool("session_move", "Move session photos on disk", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Moves photos of the open session on disk, settings with them: to selects (keepers), trash (the session's Trash folder, not deleted) or capture (back from Selects or Trash).",
           {"ids": IDS, "to": {"type": "string", "enum": ["selects", "trash", "capture"]}}, ["ids", "to"]),
     lambda a: _cmd({"selects": "session.select", "trash": "session.trash", "capture": "session.restore"}[a["to"]], ids=a["ids"])),
    (_tool("merge_panorama", "Stitch a panorama into a DNG", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Stitches overlapping photos into a panorama DNG.", {"ids": IDS, "projection": {"type": "string", "enum": ["spherical", "cylindrical", "plane"], "default": "spherical"}, "wait": WAIT}, ["ids"]),
     lambda a: _cmd("ai.panoMerge", ids=a["ids"], projection=a.get("projection", "spherical"), wait=a.get("wait", True))),
    (_tool("list_export_presets", "List export presets", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False),
           "Export presets (id and name) and the last export's settings.", {}), lambda a: _cmd("export.presets")),
    (_tool("export_photos", "Export photos to files", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Exports photos to files: a preset id (builtin.web, builtin.full, builtin.tiff, builtin.print, builtin.original, builtin.dng or a user preset) and/or settings (destination.folder absolute path, file.format jpeg png tiff webp avif heic dng original, file.quality, size.resize with size.mode long and size.value, sharpen, metadata.include, watermark). Returns the written paths.",
           {"ids": IDS, "preset": {"type": "string"}, "settings": {"type": "object"}, "folder": {"type": "string", "description": "Absolute output folder; shorthand for settings.destination.folder."}}, ["ids"]),
     lambda a: _cmd("export.run", **_export_params(a), wait=True)),
    (_tool("print_pdf", "Print to a PDF", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False),
           "Lays photos out for print (settings as the Print module: paper, orientation, rows, cols, margins, style grid or package, fill, caption) and writes a PDF; path optional. An existing file is replaced only with overwrite true.",
           {"ids": IDS, "settings": {"type": "object"}, "path": {"type": "string"}, "overwrite": OVERWRITE}, ["ids"]), lambda a: _cmd("print.run", ids=a["ids"], settings=a.get("settings") or {}, output="pdf", path=a.get("path"), name="Print", wait=True)),
    (_tool("make_book", "Make a book PDF", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False), "Auto-lays out the photos as a book (size, title) and writes a PDF, or print-ready interior and cover PDFs for a printer: printer blurb, lulu, kdp (Amazon KDP) or ingramspark. Printer files come with notes on anything the printer will reject (too few pages, text too near the trim).",
           {"ids": IDS, "title": {"type": "string"}, "size": {"type": "string", "default": "standard-landscape"}, "path": {"type": "string"}, "overwrite": OVERWRITE,
            "printer": {"type": "string", "enum": ["pdf", "blurb", "lulu", "kdp", "ingramspark"], "default": "pdf"},
            "cmyk_profile": {"type": "string", "description": "path of a CMYK ICC profile (the printer's, for example GRACoL or FOGRA39) to write CMYK PDFs; leave out for RGB"},
            "pdfx": {"type": "boolean", "default": False, "description": "with cmyk_profile: PDF/X-1a:2001 files (PDF 1.3) (fonts embedded, output intent, trim and bleed boxes), self-checked; the result lists any problem found"}}, ["ids"]), lambda a: _book(a)),
    (_tool("export_slideshow", "Export a slideshow", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False),
           "Writes a slideshow of the photos as MP4 (needs ffmpeg) or PDF; settings as the Slideshow module (duration, fade, panZoom, fill, music.path). An existing file is replaced only with overwrite true.",
           {"ids": IDS, "format": {"type": "string", "enum": ["mp4", "pdf"], "default": "mp4"}, "settings": {"type": "object"}, "path": {"type": "string"}, "overwrite": OVERWRITE}, ["ids"]),
     lambda a: _cmd("slideshow.export", ids=a["ids"], format=a.get("format", "mp4"), settings=a.get("settings") or {}, path=a.get("path"), wait=True)),
    (_tool("export_web_gallery", "Export a web gallery", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=False),
           "Writes a web gallery folder (index.html plus images); settings as the Web module (site.title, layout, colors). A folder that already holds files is written into only with overwrite true.",
           {"ids": IDS, "settings": {"type": "object"}, "folder": {"type": "string"}, "overwrite": OVERWRITE}, ["ids"]),
     lambda a: _cmd("web.export", ids=a["ids"], settings=a.get("settings") or {}, folder=a.get("folder"), wait=True)),
    (_tool("publish", "Publish a collection", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=True),
           "Publishes a published collection: new and edited photos go out, removed ones are deleted from the service.", {"collection": {"type": "integer"}}, ["collection"]), lambda a: _cmd("publish.run", collection=a["collection"], wait=True)),
    (_tool("show_in_window", "Show something in the window", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Shows something in the formlit window if it is open: a module (library, develop, map, book, slideshow, print, web), a photo id, a source like find_photos takes, and a short message for the person. reference (a photo id) opens Develop's Reference View with that photo fixed on the left and photo on the right, so the person can compare a match_look result with its reference.",
           {"module": {"type": "string"}, "photo": {"type": "integer"}, "reference": {"type": "integer"}, "source": {"type": "object"}, "message": {"type": "string", "maxLength": 200}}), _show),
    (_tool("undo", "Undo the last change", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Undoes the last change.", {}), lambda a: _cmd("edit.undo")),
    (_tool("redo", "Redo the last undone change", _hints(readOnlyHint=False, destructiveHint=False, idempotentHint=False, openWorldHint=False), "Redoes the last undone change.", {}), lambda a: _cmd("edit.redo")),
    (_tool("list_commands", "List engine commands", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False),
           "Every engine command (id, group, parameters) for run_command, optionally one group.", {"group": {"type": "string"}}),
     lambda a: {"commands": [{k: c[k] for k in ("id", "label", "group", "mutates", "params")} for c in catalogue() if not a.get("group") or c["group"] == a["group"]]}),
    (_tool("run_command", "Run an engine command", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=True),
           "Runs any engine command by id with its params (see list_commands). Deleting files and switching catalogs stay in the window. formlit asks the person in its window on every call.",
           {"command": {"type": "string"}, "id": {"type": "string", "description": "Another name for command."}, "params": {"type": ["object", "string"], "description": "The command's parameters, as an object or a JSON object string."},
            "args": {"type": ["object", "string"], "description": "Another name for params."}}), _run_command),
    (_tool("extensions_list", "List extensions", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False), "The extensions installed in formlit (from FormPortal, or run from a folder by form.ext): id, name, version, source (catalogue, sideload, development), state (ready, needs-permission, refused with the reason) and the commands each contributes for extension_command.", {}),
     lambda a: _cmd("extensions.agentList")),
    (_tool("extension_command", "Run an extension command", _hints(readOnlyHint=False, destructiveHint=True, idempotentHint=False, openWorldHint=True), "Runs a command an extension contributes (ids from extensions_list) in formlit's window, which must be open. The first run of an extension version asks the person there to allow its permissions; a refusal ends the call. What it changes is one undoable step.",
           {"id": {"type": "string", "description": "The extension id."}, "command": {"type": "string", "description": "The command id."}, "args": {"type": "object"}}, ["id", "command"]),
     lambda a: _cmd("extensions.run", id=a["id"], command=a["command"], args=a.get("args") or {})),
    (_tool("get_agent_access", "Read outside agent access", _hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True, openWorldHint=False), "Whether outside agents such as Claude may use formlit (outsideAgents: ask, allowed or blocked), which clients have called since formlit started, and whether a call is waiting for the person's answer. Like every tool it is refused while the setting is blocked.", {}), lambda a: _cmd("agents.status")),
]


def _book(a: dict) -> dict:
    lay = _cmd("book.autoLayout", ids=a["ids"])
    lay["cover"]["texts"] = [a.get("title") or "Untitled", ""]
    s = {"size": a.get("size", "standard-landscape"), "cover": lay["cover"], "pages": lay["pages"],
         **({"job": {"cmykProfile": a["cmyk_profile"], "pdfx": bool(a.get("pdfx")), "title": a.get("title") or "Book"}} if a.get("cmyk_profile") else {})}
    return _cmd("book.export", settings=s, format=a.get("printer") or "pdf", path=a.get("path"), name=a.get("title") or "Book", wait=True)


SPECS = {t[0]["name"]: t for t in TOOLS}


def _local_origin(origin: str | None) -> bool:
    if not origin:
        return True
    host = urllib.parse.urlparse(origin).hostname or ""
    return host in ("localhost", "127.0.0.1", "::1", "tauri.localhost") or origin.startswith("tauri://")


def _client_name(info: Any) -> str:
    if not isinstance(info, dict):
        return ""
    return str(info.get("title") or info.get("name") or "").strip()[:80]


def _open_session(client: str) -> str:
    sid = uuid.uuid4().hex
    SESSIONS[sid] = client
    while len(SESSIONS) > MAX_SESSIONS:
        SESSIONS.pop(next(iter(SESSIONS)))
    return sid


def _caller(request: Request, params: dict) -> tuple[str, str]:
    if claude_code.is_inapp(request.headers.get("x-formlit-inapp", "")):
        return agents.INAPP_CLIENT, "inapp"
    header = request.headers.get("x-formlit-agent", "").strip()
    if header:
        return header[:80], "stdio"
    meta = params.get("_meta")
    named = _client_name(meta.get("io.modelcontextprotocol/clientInfo") if isinstance(meta, dict) else None)
    return named or SESSIONS.get(request.headers.get("mcp-session-id", ""), ""), "http"


def _ok(req_id, result: dict, modern: bool) -> dict:
    return {"jsonrpc": "2.0", "id": req_id, "result": {**result, **({"resultType": "complete"} if modern else {})}}


def _err(req_id, code: int, message: str) -> dict:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _result(value: Any) -> dict:
    if isinstance(value, dict) and "__image" in value:
        return {"content": [{"type": "image", "data": value["__image"], "mimeType": "image/jpeg"}, {"type": "text", "text": json.dumps(value.get("meta") or {})}], "structuredContent": value.get("meta") or {}}
    if isinstance(value, dict) and "__images" in value:
        return {"content": [{"type": "image", "data": d, "mimeType": "image/jpeg"} for d in value["__images"]] + [{"type": "text", "text": json.dumps(value.get("meta") or {})}],
                "structuredContent": value.get("meta") or {}}
    data = _redacted(value if isinstance(value, dict) else {"result": value})
    text = json.dumps(data, default=str)
    if len(text) > 200_000:
        text = text[:200_000] + " ... (truncated: narrow the request)"
    return {"content": [{"type": "text", "text": text}], "structuredContent": data}


JSON_TYPES = {"string": (str,), "integer": (int,), "number": (int, float), "boolean": (bool,), "object": (dict,), "array": (list,), "null": (type(None),)}
OVERWRITES = {"print_pdf": "path", "make_book": "path", "export_slideshow": "path", "export_web_gallery": "folder"}


def _typed(value: Any, kinds: Any) -> bool:
    for kind in kinds if isinstance(kinds, list) else [kinds]:
        if kind in ("integer", "number") and isinstance(value, bool):
            continue
        if kind not in JSON_TYPES or isinstance(value, JSON_TYPES[kind]):
            return True
    return False


def _takes(schema: dict) -> str:
    props = schema.get("properties") or {}
    need = set(schema.get("required") or [])
    if not props:
        return "it takes no arguments"
    return "it takes " + ", ".join(f"{k} ({'/'.join(v['type']) if isinstance(v.get('type'), list) else v.get('type', 'any')}{', required' if k in need else ''})" for k, v in props.items())


def _bad_args(name: str, args: Any) -> str | None:
    schema = SPECS[name][0]["inputSchema"]
    if not isinstance(args, dict):
        return f"{name}: arguments must be an object; {_takes(schema)}."
    props = schema.get("properties") or {}
    problems = [f"unknown argument {k}" for k in args if k not in props]
    problems += [f"missing argument {k}" for k in schema.get("required") or [] if k not in args]
    for key, value in args.items():
        spec = props.get(key) or {}
        if key in props and "type" in spec and not _typed(value, spec["type"]):
            problems.append(f"{key} must be {spec['type'] if isinstance(spec['type'], str) else ' or '.join(spec['type'])}")
        elif key in props and "enum" in spec and value not in spec["enum"]:
            problems.append(f"{key} must be one of {', '.join(map(str, spec['enum']))}")
    if name == "run_command" and not (args.get("command") or args.get("id")):
        problems.append("missing argument command")
    return f"{name}: {'; '.join(problems)}. {_takes(schema)[0].upper()}{_takes(schema)[1:]}." if problems else None


def _export_params(a: dict) -> dict:
    settings = a.get("settings") or {}
    if a.get("folder"):
        settings = {**settings, "destination": {**(settings.get("destination") or {}), "folder": a["folder"]}}
    return {"ids": a.get("ids"), "preset": a.get("preset"), "settings": settings}


def _export_folders(params: dict) -> list[str]:
    from app.engine.commands import resolve_ids
    from app.output import export, layout

    merged: dict = {}
    if params.get("preset"):
        found = export.find_preset(str(params["preset"]))
        merged = layout.deep_merge(merged, found["settings"]) if found else merged
    settings = params.get("settings")
    s = export.merged(layout.deep_merge(merged, settings if isinstance(settings, dict) else {}))
    agent_paths.named({"destination": {k: v for k, v in s["destination"].items() if k in ("sameAsOriginal", "useSubfolder", "subfolder")}})
    folders = set() if s["destination"].get("sameAsOriginal") else {str(export.folder_path(None, s, base_only=True))}
    try:
        pids = resolve_ids(params.get("ids"))
    except CommandError:
        pids = []
    for pid in pids:
        try:
            folders.add(str(export.folder_path(export._record(pid), s)))
        except (CommandError, KeyError, LookupError, OSError):
            continue
    return sorted(folders)


SERVICE_REFUSED = ("Agents may publish to the services a person set up, but not create one or change its connection or sign-in settings; "
                   "a person does that in the formlit window (Publish Services).")


def _refuse_service_change(cid: str, params: dict) -> None:
    from app.output import publish_sdk

    if cid == "publish.createService" and params.get("kind") != "folder":
        raise CommandError(SERVICE_REFUSED, 403)
    if cid != "publish.updateService" or "settings" not in params:
        return
    try:
        stored = json.loads(catalog_mod.get().scalar("SELECT settings FROM publish_services WHERE id=?", (int(params.get("id")),)) or "{}")
    except (TypeError, ValueError) as exc:
        raise CommandError(SERVICE_REFUSED, 403) from exc
    given = params["settings"]
    if not isinstance(given, dict) or publish_sdk.PRIVATE & set(given) or not publish_sdk.same_address(given, stored):
        raise CommandError(SERVICE_REFUSED, 403)


def _export_away(name: str, args: dict) -> list[str]:
    if name == "export_photos":
        params = _export_params(args)
    elif name == "run_command" and str(args.get("command") or args.get("id") or "") == "export.run":
        params = _params(args)
    elif name == "run_command" and str(args.get("command") or args.get("id") or "") == "export.previous":
        last = catalog_mod.get().get_meta("lastExport", None)
        params = {"ids": _params(args).get("ids"), "settings": last if isinstance(last, dict) else {}}
    else:
        return []
    folders = agent_paths.granted()
    return [f"{os.path.realpath(f)} (export folder)" for f in _export_folders(params) if not agent_paths.inside(Path(f), folders)]


def _clobbers(name: str, args: dict) -> str | None:
    key = OVERWRITES.get(name)
    raw = args.get(key) if key else None
    if not isinstance(raw, str) or not raw.strip() or args.get("overwrite") is True:
        return None
    target = Path(os.path.expanduser(raw))
    if target.is_file() or (target.is_dir() and any(target.iterdir())):
        return f"{name}: {target} already exists; pass overwrite true to replace it, or choose a new {key}."
    return None


def _paths_of(name: str, args: dict) -> dict:
    if name == "run_command":
        return _params(args)
    if name == "extension_command":
        return args.get("args") if isinstance(args.get("args"), dict) else {}
    return args


def _tool_error(text: str) -> dict:
    return {"content": [{"type": "text", "text": text}], "structuredContent": {"error": text}, "isError": True}


def _redacted(value: Any) -> Any:
    return agents.masked(value, mask=lambda v: "(hidden)")


def _asked(name: str, args: dict) -> dict:
    cid = str(args.get("command") or args.get("id") or "")[:80] if name == "run_command" else ""
    spec = REGISTRY.get(cid)
    what = f"run the command {spec.label if spec else cid}" if cid else f"use the tool {name}"
    return {"tool": name, "command": cid, "what": what, "label": SPECS[name][0]["description"].split(".")[0][:80]}


async def call_tool(name: str, args: dict, client: str = "", channel: str = "http", gone=None) -> dict:
    tool, fn = SPECS[name]
    wrong = _bad_args(name, args)
    if wrong:
        return _tool_error(wrong)
    cid = str(args.get("command") or args.get("id") or "") if name == "run_command" else ""
    try:
        if name == "run_command":
            _refuse_command(cid, _params(args))
        named = agent_paths.outside(_paths_of(name, args))
        away = [] if channel == "inapp" else [*named, *_export_away(name, args)]
        clash = None if away else _clobbers(name, args)
        if clash:
            return _tool_error(clash)
        await agents.require(client, channel, _asked(name, args), gone, read_only=bool(tool["annotations"]["readOnlyHint"]), outside=away,
                             every_call=cid in BLOCKED or args.get("overwrite") is True, never_always=name in NO_ALWAYS, args=args)
        clash = _clobbers(name, args) if away else None
        if clash:
            return _tool_error(clash)
    except (CommandError, agent_paths.RelativePath) as exc:
        return _tool_error(str(exc))
    events.publish("agent.activity", tool=name, label=tool["description"].split(".")[0][:80])
    try:
        value = await asyncio.to_thread(fn, args)
    except CommandError as exc:
        return _tool_error(str(exc))
    except KeyError as exc:
        return _tool_error(f"Missing argument {exc}.")
    except Exception as exc:
        return _tool_error(f"{type(exc).__name__}: {exc}")
    return _result(value)


@router.post("/mcp")
async def mcp(request: Request) -> Response:
    if not _local_origin(request.headers.get("origin")):
        return Response(status_code=403, content=json.dumps(_err(None, -32600, "Origin not allowed")), media_type="application/json")
    try:
        msg = json.loads(await request.body())
    except ValueError:
        return Response(content=json.dumps(_err(None, -32700, "Parse error")), media_type="application/json", status_code=400)
    if isinstance(msg, list):
        return Response(content=json.dumps(_err(None, -32600, "Batches are not supported")), media_type="application/json", status_code=400)
    if not isinstance(msg, dict):
        return Response(content=json.dumps(_err(None, -32600, "Invalid request: expected a JSON-RPC object")), media_type="application/json", status_code=400)
    req_id, method, params = msg.get("id"), msg.get("method"), msg.get("params") or {}
    if req_id is None:
        return Response(status_code=202)
    if not isinstance(params, dict):
        return Response(content=json.dumps(_err(req_id, -32602, "params must be an object")), media_type="application/json")
    meta = params.get("_meta") or {}
    version = meta.get("io.modelcontextprotocol/protocolVersion") or request.headers.get("mcp-protocol-version") or "2025-11-25"
    modern = version == "2026-07-28"
    server = {"name": "formlit", "version": __version__}
    caps = {"tools": {}, "prompts": {}}
    headers: dict[str, str] = {}
    if version not in VERSIONS and method != "initialize":
        out = _err(req_id, -32602, f"Unsupported protocol version {version}; supported: {', '.join(VERSIONS)}")
    elif method == "server/discover":
        out = _ok(req_id, {"supportedVersions": VERSIONS, "capabilities": caps, "_meta": {"io.modelcontextprotocol/serverInfo": server}, "instructions": INSTRUCTIONS}, True)
    elif method == "initialize":
        asked = params.get("protocolVersion")
        out = _ok(req_id, {"protocolVersion": asked if asked in VERSIONS else "2025-11-25", "capabilities": caps, "serverInfo": server, "instructions": INSTRUCTIONS}, False)
        named = _client_name(params.get("clientInfo"))
        if named:
            headers["Mcp-Session-Id"] = _open_session(named)
    elif method == "ping":
        out = _ok(req_id, {}, modern)
    elif method == "prompts/list":
        out = _ok(req_id, {"prompts": PROMPTS, **(LIST_CACHE if modern else {})}, modern)
    elif method == "prompts/get":
        text = {"culling_workflow": CULLING, "develop_strategy": DEVELOP, **{k: v["text"] for k, v in WORKFLOWS.items()}}.get(params.get("name") if isinstance(params.get("name"), str) else "")
        out = _ok(req_id, {"description": next(p["description"] for p in PROMPTS if p["name"] == params.get("name")), "messages": [{"role": "user", "content": {"type": "text", "text": text}}]}, modern) if text else _err(req_id, -32602, f"No prompt named {params.get('name')}")
    elif method == "tools/list":
        out = _ok(req_id, {"tools": [t[0] for t in TOOLS], **(LIST_CACHE if modern else {})}, modern)
    elif method == "tools/call":
        name, args = params.get("name"), params.get("arguments") or {}
        if not isinstance(name, str) or not isinstance(args, dict):
            out = _err(req_id, -32602, "tools/call needs a tool name and an arguments object")
        else:
            client, channel = _caller(request, params)
            out = _ok(req_id, await call_tool(name, args, client, channel, request.is_disconnected), modern) if name in SPECS else _err(req_id, -32602, f"No tool named {name}")
    else:
        out = _err(req_id, -32601, f"Method not found: {method}")
    return Response(content=json.dumps(out, default=str), media_type="application/json", headers=headers)


@router.get("/api/mcp/status")
def status() -> dict:
    return {"endpoint": config.engine_url() + "/mcp", "tools": len(TOOLS), "commands": len(REGISTRY), "versions": VERSIONS, "deleteAllowed": ALLOW_DELETE}
