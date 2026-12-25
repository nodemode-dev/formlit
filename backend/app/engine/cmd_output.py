import bisect
import json
import os
import re
import shutil
import sys
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

from app.core import config, prefs
from app.engine import catalog as catalog_mod
from app.engine import agents, events, tasks
from app.engine.commands import CommandError, command, resolve_ids
from app.engine.records import aspect, loads
from app.output import encode, export, layout, pages, passwords, publish, publish_sdk, slideshow, web
from app.services import rename


def cat():
    return catalog_mod.get()


def _wait(tid: int, wait: bool) -> dict:
    if not wait:
        return {"task": tid}
    t = tasks.wait(tid, 7200)
    if t and t["state"] == "failed":
        raise CommandError(t["error"] or "Failed")
    return {"task": tid, **((t.get("result") or {}) if t else {})}


def _aspects(ids: list[int]) -> dict[int, float]:
    out = {}
    for r in cat().rows("SELECT id, width, height, develop FROM photos WHERE id IN (SELECT value FROM json_each(?))", (json.dumps(ids),)) if ids else []:
        out[int(r["id"])] = aspect(int(r["width"] or 1), int(r["height"] or 1), loads(r["develop"], {}))
    return out


def _ids(ids: Any, collection: int | None = None) -> list[int]:
    if collection is not None:
        from app.engine import query
        return [int(i) for i in query.query(cat(), {"kind": "collection", "id": int(collection)}, stacks=False)["ids"]]
    return resolve_ids(ids)


def _out_dir(kind: str) -> Path:
    p = config.exports_dir() / kind
    p.mkdir(parents=True, exist_ok=True)
    return p


def _out_path(kind: str, name: str, ext: str, path: str | None) -> Path:
    if path:
        p = Path(path).expanduser()
        if export.is_original(p):
            raise CommandError(f"{p.name} is an original in the catalog; choose another file name")
        p.parent.mkdir(parents=True, exist_ok=True)
        return p
    return rename.unique(_out_dir(kind) / f"{rename.safe(name or kind)}.{ext}")


@command("export.options", "Export Options", mutates=False)
def export_options() -> dict:
    import importlib.util
    formats = dict(encode.FORMATS)
    if importlib.util.find_spec("pillow_heif") is None:
        formats.pop("heic", None)
    from app.output import icc
    spaces = {**encode.SPACES, **{f"icc:{p['path']}": p["name"] for p in icc.profiles() if p["space"] == "RGB"}}
    return {"formats": formats, "spaces": spaces, "metadata": encode.METADATA, "tokens": rename.TOKENS, "defaults": export.merged({}),
            "anchors": list(export.ANCHORS), "ffmpeg": bool(shutil.which("ffmpeg"))}


@command("export.presets", "Export Presets", mutates=False)
def export_presets() -> dict:
    return {"presets": export.list_presets(), "previous": cat().get_meta("lastExport", None)}


@command("export.savePreset", "Save Export Preset", {"name": {"type": "string"}, "settings": {"type": "object"}})
def export_save_preset(name: str, settings: dict) -> dict:
    if not name.strip():
        raise CommandError("A preset needs a name")
    return export.save_preset(name.strip(), settings)


@command("export.deletePreset", "Delete Export Preset", {"id": {"type": "string"}})
def export_delete_preset(id: str) -> dict:
    if not export.delete_preset(id):
        raise CommandError("Only your own presets can be deleted")
    return {"deleted": id}


@command("export.run", "Export", {"ids": {"type": "array"}, "settings": {"type": "object"}, "preset": {"type": "string"}, "wait": {"type": "boolean"}})
def export_run(ids: Any = None, settings: dict | None = None, preset: str | None = None, wait: bool = False) -> dict:
    pids = resolve_ids(ids)
    from app.engine.cmd_captions import require_for_export
    require_for_export(pids)
    s: dict = {}
    if preset:
        p = export.find_preset(preset)
        if p is None:
            raise CommandError(f"No export preset {preset}")
        s = layout.deep_merge(s, p["settings"])
    s = layout.deep_merge(s, settings or {})
    with cat().change("Export", undoable=False) as ch:
        ch.set_meta("lastExport", export.scrub(s))

    def job(progress):
        res = export.run(pids, s, progress)
        if progress.cancelled:
            res.pop("settings", None)
            return res
        post = res["settings"]["post"]
        paths = [Path(p) for p in res["paths"]]
        if res["settings"]["destination"].get("addToCatalog") and paths:
            from app.services import importer
            imp = importer.import_files([str(p) for p in paths], "add", "", "", "", "", None, None, None, None, False, False)
            res["imported"] = imp.get("ids", [])
            if res["settings"]["destination"].get("stack"):
                from app.engine.cmd_library import stack_group
                by_path = {str(Path(p).resolve()): src for p, src in zip(res["paths"], res["sources"])}
                for new in res["imported"]:
                    made = cat().photo_path(int(new))
                    src = by_path.get(str(made.resolve())) if made is not None else None
                    if src is None:
                        continue
                    try:
                        stack_group([int(new), int(src)])
                    except CommandError:
                        continue
        if paths and post.get("action") == "reveal":
            export.reveal(paths[0])
        elif paths and post.get("action") == "open" and post.get("app"):
            export.open_with(post["app"], paths)
        elif paths and post.get("action") == "ftp":
            from app.output import web
            try:
                res["sent"] = web.send_files(paths, post.get("ftp") or {}, progress)
            except Exception as exc:
                raise CommandError(f"Exported {len(paths)} files but sending them failed: {exc}") from exc
        res.pop("settings", None)
        return res
    return _wait(tasks.start("export", f"Exporting {len(pids)} {'photo' if len(pids) == 1 else 'photos'}", job), wait)


@command("export.previous", "Export with Previous", {"ids": {"type": "array"}, "wait": {"type": "boolean"}})
def export_previous(ids: Any = None, wait: bool = False) -> dict:
    last = cat().get_meta("lastExport", None)
    if not last:
        raise CommandError("Nothing has been exported yet")
    return export_run(ids, last, None, wait)


def _known_editors() -> list[dict]:
    found = []
    cands = {"darwin": ["/Applications/formvis.app"], "win32": [os.path.expandvars(r"%LOCALAPPDATA%\Programs\formvis\formvis.exe"), r"C:\Program Files\formvis\formvis.exe"]}.get(sys.platform, [])
    for c in cands:
        if Path(c).exists():
            found.append({"name": "formvis", "path": c})
    which = shutil.which("formvis")
    if which and not found:
        found.append({"name": "formvis", "path": which})
    return found


@command("editIn.apps", "External Editors", mutates=False)
def edit_in_apps() -> dict:
    p = prefs.load()
    return {"editors": _known_editors() + list(p.get("editors") or []), "options": p.get("editIn")}


@command("editIn.addApp", "Add External Editor", {"name": {"type": "string"}, "path": {"type": "string"}})
def edit_in_add(name: str, path: str) -> dict:
    p = prefs.load()
    eds = [e for e in (p.get("editors") or []) if e.get("path") != path]
    eds.append({"name": name.strip() or Path(path).stem, "path": path})
    prefs.update({"editors": eds})
    return {"editors": eds}


@command("photo.editIn", "Edit In", {"ids": {"type": "array"}, "app": {"type": "string"}, "mode": {"type": "string", "enum": ["copy", "copyNoEdits", "original", "layers"],
                                                                                                   "description": "layers opens the selection as layers of one PSD"},
                                     "format": {"type": "string", "enum": ["tiff", "psd", "png", "jpeg"]}, "space": {"type": "string"}, "depth": {"type": "integer"}, "wait": {"type": "boolean"}})
def photo_edit_in(ids: Any = None, app: str = "", mode: str = "copy", format: str | None = None, space: str | None = None, depth: int | None = None, wait: bool = True) -> dict:
    pids = resolve_ids(ids)
    opts = dict(prefs.load().get("editIn") or {})
    fmt, sp, dp = format or opts.get("format", "tiff"), space or opts.get("space", "prophoto"), int(depth or opts.get("depth", 16))
    if not app:
        eds = _known_editors() + list(prefs.load().get("editors") or [])
        app = eds[0]["path"] if eds else ""

    def job(progress):
        from app.engine.cmd_ai import _derived
        outs, new_ids = [], []
        if mode == "layers":
            layers = []
            for i, pid in enumerate(pids):
                row = cat().photo(pid)
                if row is None:
                    continue
                out = export.render_photo(pid, {"resize": False}, sp, loads(row["develop"], {}))
                layers.append((str(row["file_name"]), encode.to_u16(out) if dp == 16 else encode.to_u8(out)))
                progress(i + 1, len(pids) + 1, f"Rendering layer {i + 1} of {len(pids)}")
            src = cat().photo_path(pids[0])
            if not layers or src is None:
                raise CommandError("Nothing to open as layers")
            dest = rename.unique(src.with_name(f"{src.stem}-Layers.psd"))
            dest.write_bytes(encode.psd_layers(layers, encode.icc_profile(sp), int(opts.get("ppi", 300))))
            new_ids.append(_derived(pids[0], dest, "Open as Layers", {}, None))
            outs.append(dest)
            launched = export.open_with(app, outs) if app else False
            from app.engine.cmd_library import WATCH
            WATCH.update(new_ids)
            return {"paths": [str(dest)], "ids": new_ids, "launched": launched, "app": app}
        for i, pid in enumerate(pids):
            row = cat().photo(pid)
            src = cat().photo_path(pid)
            if row is None or src is None:
                continue
            if mode == "original":
                outs.append(src)
                continue
            dev = loads(row["develop"], {}) if mode == "copy" else {}
            ext = encode.FORMATS[fmt]["ext"]
            dest = rename.unique(src.with_name(f"{src.stem}-Edit.{ext}"))
            out = export.render_photo(pid, {"resize": False}, sp, dev)
            rec = encode.filtered(json.loads(json.dumps(_detail(pid))), "noRaw", False, False)
            dest.write_bytes(encode.encode(out, fmt, sp, 95, dp if fmt != "jpeg" else 8, int(opts.get("ppi", 300)), rec, "zip"))
            new_ids.append(_derived(pid, dest, "Edit In", {}, None))
            outs.append(dest)
            progress(i + 1, len(pids), f"Preparing {i + 1} of {len(pids)}")
        launched = export.open_with(app, outs) if app else False
        from app.engine.cmd_library import WATCH
        WATCH.update(new_ids if mode != "original" else pids)
        return {"paths": [str(p) for p in outs], "ids": new_ids, "launched": launched, "app": app}
    return _wait(tasks.start("editIn", "Preparing for external editing", job), wait)


def _detail(pid: int) -> dict:
    from app.engine.records import detail
    return detail(cat(), pid) or {}


@command("print.options", "Print Options", mutates=False)
def print_options() -> dict:
    return {"paper": {k: {"name": v[0], "w": v[1], "h": v[2]} for k, v in layout.PAPER.items()}, "packages": layout.PACKAGE_SIZES,
            "templates": layout.PRINT_TEMPLATES, "defaults": layout.PRINT_DEFAULTS}


@command("print.layout", "Print Layout", {"settings": {"type": "object"}, "ids": {"type": "array"}, "collection": {"type": "integer"}}, mutates=False)
def print_layout(settings: dict | None = None, ids: Any = None, collection: int | None = None) -> dict:
    pids = _ids(ids, collection)
    asp = _aspects(pids)
    return _with_overlays(layout.print_pages(settings or {}, [{"id": p, "aspect": asp.get(p, 1.5)} for p in pids]))


def _with_overlays(lay: dict) -> dict:
    total = len(lay["pages"])
    for page in lay["pages"]:
        page["overlays"] = pages._overlays(page, lay, lay["settings"], total)
    return lay


@command("print.printers", "Printers", mutates=False)
def print_printers() -> dict:
    return {"printers": pages.printers()}


@command("print.printerOptions", "Printer Settings", {"printer": {"type": "string"}}, mutates=False)
def print_printer_options(printer: str = "") -> dict:
    return pages.printer_options(printer)


@command("print.printerDialog", "Printer Preferences", {"printer": {"type": "string"}}, mutates=False)
def print_printer_dialog(printer: str) -> dict:
    return {"opened": pages.printer_dialog(printer)}


@command("print.run", "Print", {"settings": {"type": "object"}, "ids": {"type": "array"}, "collection": {"type": "integer"},
                                "output": {"type": "string", "enum": ["pdf", "jpeg", "tiff", "printer"]}, "path": {"type": "string"}, "name": {"type": "string"}, "wait": {"type": "boolean"}})
def print_run(settings: dict | None = None, ids: Any = None, collection: int | None = None, output: str | None = None, path: str | None = None,
              name: str = "Print", wait: bool = False) -> dict:
    lay = print_layout(settings, ids, collection)
    out = output or (lay["settings"].get("job") or {}).get("output", "pdf")

    def job(progress):
        if out in ("jpeg", "tiff"):
            folder = Path(path).expanduser() if path else rename.unique(_out_dir("Print") / rename.safe(name))
            files = (pages.write_tiffs if out == "tiff" else pages.write_jpegs)(lay, folder, rename.safe(name), progress)
            return {"paths": [str(f) for f in files], "folder": str(folder)}
        pdf = _out_path("Print", name, "pdf", path if out == "pdf" else None)
        pages.write_pdf(lay, pdf, progress)
        res: dict = {"path": str(pdf), "pages": len(lay["pages"])}
        if out == "printer":
            j = lay["settings"].get("job") or {}
            res["printer"] = pages.send_to_printer(pdf, j.get("printer", ""), int(j.get("copies", 1)), j.get("driver") or {})
        return res
    return _wait(tasks.start("print", "Printing" if out == "printer" else f"Rendering {len(lay['pages'])} {'page' if len(lay['pages']) == 1 else 'pages'}", job), wait)


@command("book.options", "Book Options", mutates=False)
def book_options() -> dict:
    from app.output import icc
    return {"sizes": {k: {"name": v[0], "w": v[1], "h": v[2]} for k, v in layout.BOOK_SIZES.items()},
            "templates": {k: {"name": v["name"], "cells": v["cells"], "texts": v["texts"], **{f: True for f in ("spread", "wrap", "hidden", "custom") if v.get(f)}}
                          for k, v in layout.templates().items()}, "defaults": layout.BOOK_DEFAULTS,
            "presets": layout.BOOK_PRESETS, "textStyles": layout.TEXT_STYLES, "bleed": layout.BLEED,
            "cmykProfiles": [{"name": p["name"], "path": p["path"]} for p in icc.profiles() if p["space"] == "CMYK"]}


@command("book.saveTemplate", "Save as Custom Page", {"name": {"type": "string"}, "settings": {"type": "object"}, "page": {"type": "integer", "description": "1-based page number; 0 is the cover"}})
def book_save_template(name: str, settings: dict | None = None, page: int = 1) -> dict:
    from app.core import prefs
    s = layout.deep_merge(layout.BOOK_DEFAULTS, settings)
    src = [s["cover"]] + list(s["pages"])
    if not 0 <= int(page) < len(src):
        raise CommandError("No such page")
    pg = src[int(page)]
    t = layout.templates().get(pg.get("template", "single"))
    if t is None or t.get("spread") or t.get("wrap") or t.get("hidden"):
        raise CommandError("Custom pages are made from single-page templates")
    pads = list(pg.get("pads") or [])
    cells = [[round(v, 4) for v in layout._padded(x, y, w, h, float(pads[i]) if i < len(pads) and pads[i] else 0.0)] for i, (x, y, w, h) in enumerate(t["cells"])]
    key = f"custom-{rename.safe(name).lower().replace(' ', '-')}"
    user = dict(prefs.load().get("bookTemplates") or {})
    user[key] = {"name": name, "cells": cells, "texts": t["texts"], "custom": True}
    prefs.update({"bookTemplates": user})
    return {"template": key}


@command("book.deleteTemplate", "Delete Custom Page", {"template": {"type": "string"}})
def book_delete_template(template: str) -> dict:
    from app.core import prefs
    user = dict(prefs.load().get("bookTemplates") or {})
    if template not in user:
        raise CommandError("No such custom page")
    user.pop(template)
    prefs.update({"bookTemplates": user})
    return {"template": template}


@command("book.autoLayout", "Auto Layout Book", {"ids": {"type": "array"}, "collection": {"type": "integer"}, "mode": {"type": "string", "enum": ["mixed", "one"]}}, mutates=False)
def book_auto(ids: Any = None, collection: int | None = None, mode: str = "mixed") -> dict:
    pids = _ids(ids, collection)
    return {"pages": layout.auto_book(pids, _aspects(pids), mode), "cover": {"template": "cover", "photos": pids[:1], "texts": ["Untitled", ""]}}


@command("book.layout", "Book Layout", {"settings": {"type": "object"}}, mutates=False)
def book_layout(settings: dict | None = None) -> dict:
    s = layout.deep_merge(layout.BOOK_DEFAULTS, settings)
    used = [int(p) for pg in [s["cover"]] + list(s["pages"]) for p in (pg.get("photos") or []) if p is not None]
    return _with_overlays(layout.book_pages(s, _aspects(used)))


PRINTERS = {
    "blurb": {"name": "Blurb", "upload": "https://www.blurb.com/pdf-to-book"},
    "lulu": {"name": "Lulu", "gutterBleed": True, "safe": 0.5, "upload": "https://www.lulu.com/create"},
    "kdp": {"name": "Amazon KDP", "gutterBleed": False, "safe": 0.375, "minPages": 24, "upload": "https://kdp.amazon.com",
            "gutter": ((150, 0.375), (300, 0.5), (500, 0.625), (700, 0.75), (10 ** 6, 0.875))},
    "ingramspark": {"name": "IngramSpark", "gutterBleed": False, "safe": 0.5, "lastBlank": True, "upload": "https://www.ingramspark.com"},
}


def _printer_checks(lay: dict, spec: dict, interior: list[dict]) -> list[str]:
    notes = []
    if spec.get("minPages") and len(interior) < spec["minPages"]:
        notes.append(f"{spec['name']} needs at least {spec['minPages']} interior pages; this book has {len(interior)}")
    safe, b = float(spec.get("safe") or 0.0), float(lay.get("bleed") or 0.0)
    close = sorted({p["number"] for p in interior for t in p.get("texts") or [] if str(t.get("text", "")).strip() and safe and
                    (t["x"] - b < safe or t["y"] - b < safe or (p["w"] - b) - (t["x"] + t["w"]) < safe or (p["h"] - b) - (t["y"] + t["h"]) < safe)})
    if close:
        notes.append(f"Text within {safe:g} in of the trim on page{'s' if len(close) > 1 else ''} {', '.join(map(str, close[:12]))}: {spec['name']} asks for that much margin")
    if spec.get("gutter"):
        inside = next(m for top, m in spec["gutter"] if len(interior) <= top)
        near = sorted({p["number"] for p in interior for t in p.get("texts") or [] if str(t.get("text", "")).strip() and inside > safe and
                       ((t["x"] - b) if p["number"] % 2 else ((p["w"] - b) - (t["x"] + t["w"]))) < inside})
        if near:
            notes.append(f"Text within {inside:g} in of the binding on page{'s' if len(near) > 1 else ''} {', '.join(map(str, near[:12]))}: {spec['name']} asks for an inside margin of {inside:g} in for {len(interior)} pages")
    return notes


@command("book.export", "Export Book", {"settings": {"type": "object"}, "format": {"type": "string", "enum": ["pdf", "jpeg", "blurb", "lulu", "kdp", "ingramspark"]}, "path": {"type": "string"},
                                        "name": {"type": "string"}, "wait": {"type": "boolean"}},
         description="Exports a book as a PDF, JPEG pages, or print-ready files for a book printer: blurb, lulu (0.125 in bleed on all sides), kdp and ingramspark (0.125 in bleed except on the binding side; interior and cover as separate PDFs, pages made even, text near the trim reported).")
def book_export(settings: dict | None = None, format: str = "pdf", path: str | None = None, name: str = "Book", wait: bool = False) -> dict:
    spec = PRINTERS.get(format)
    profile = ((settings or {}).get("job") or {}).get("cmykProfile")
    if profile:
        try:
            pages._cmyk_transform(str(profile))
        except Exception as exc:
            raise CommandError(f"Cannot use {profile} for CMYK: {exc}") from exc
    strict = bool(((settings or {}).get("job") or {}).get("pdfx"))
    if strict and not profile:
        raise CommandError("PDF/X needs a CMYK profile: choose the printer's profile in Colour")
    if spec:
        s = dict(settings or {})
        s["job"] = {**(s.get("job") or {}), "output": "blurb", "bleed": True}
        cover = dict(s.get("cover") or {})
        if not layout.templates().get(str(cover.get("template", "cover")), {}).get("wrap"):
            cover["template"] = "wrap-front"
        s["cover"] = cover
        settings = s
    lay = book_layout(settings)

    def job(progress):
        if spec:
            folder = Path(path).expanduser() if path else rename.unique(_out_dir("Books") / rename.safe(f"{name} for {spec['name']}"))
            folder.mkdir(parents=True, exist_ok=True)
            blank = lambda n: {"cells": [], "texts": [], "number": n, "template": "blank", "w": lay["page"]["w"], "h": lay["page"]["h"]}
            interior = {**lay, "pages": [p for p in lay["pages"] if not p.get("cover")]}
            if len(interior["pages"]) % 2:
                interior["pages"].append(blank(len(interior["pages"]) + 1))
            last = interior["pages"][-1] if interior["pages"] else None
            if spec.get("lastBlank") and last is not None and (last.get("cells") or any(str(t.get("text", "")).strip() for t in last.get("texts") or [])):
                interior["pages"] += [blank(len(interior["pages"]) + 1), blank(len(interior["pages"]) + 2)]
            if spec.get("gutterBleed") is False:
                interior["settings"] = {**interior["settings"], "job": {**(interior["settings"].get("job") or {}), "gutterTrim": float(lay.get("bleed") or 0.0)}}
            cover = {**lay, "pages": [p for p in lay["pages"] if p.get("cover")]}
            pages.write_pdf(interior, folder / f"{rename.safe(name)} interior.pdf", progress)
            pages.write_pdf(cover, folder / f"{rename.safe(name)} cover.pdf")
            notes = _printer_checks(lay, spec, interior["pages"])
            out = {"folder": str(folder), "paths": [str(folder / f"{rename.safe(name)} interior.pdf"), str(folder / f"{rename.safe(name)} cover.pdf")], "printer": spec["name"],
                   "pages": len(interior["pages"]), "spine": lay.get("spine"), "bleed": lay.get("bleed"), "upload": spec["upload"], "notes": notes}
            if strict:
                from app.output import pdfx
                found = {Path(p).name: pdfx.check(Path(p)) for p in out["paths"]}
                out["pdfx"] = {"version": pdfx.VERSION, "issues": found}
                notes.extend(f"{f}: {i}" for f, issues in found.items() for i in issues)
            return out
        if format == "jpeg":
            folder = Path(path).expanduser() if path else rename.unique(_out_dir("Books") / rename.safe(name))
            files = pages.write_jpegs(lay, folder, rename.safe(name), progress)
            return {"paths": [str(f) for f in files], "folder": str(folder)}
        pdf = _out_path("Books", name, "pdf", path)
        pages.write_pdf(lay, pdf, progress)
        return {"path": str(pdf), "pages": len(lay["pages"])}
    return _wait(tasks.start("book", f"Exporting book, {len(lay['pages'])} pages", job), wait)


@command("slideshow.options", "Slideshow Options", mutates=False)
def slideshow_options() -> dict:
    return {"templates": slideshow.TEMPLATES, "defaults": slideshow.DEFAULTS, "sizes": {k: {"w": v[0], "h": v[1]} for k, v in slideshow.SIZES.items()},
            "ffmpeg": bool(shutil.which("ffmpeg"))}


@command("slideshow.layout", "Slideshow Layout", {"ids": {"type": "array"}, "collection": {"type": "integer"}, "settings": {"type": "object"}}, mutates=False)
def slideshow_layout(ids: Any = None, collection: int | None = None, settings: dict | None = None) -> dict:
    pids = _ids(ids, collection)
    s = slideshow.merged(settings)
    lay = _with_overlays(slideshow.page_layout(pids, _aspects(pids), s, for_pdf=False, clip_info=slideshow.clips(pids)))
    lay["slideshow"] = s
    music = slideshow.tracks(s)
    if music and (s.get("music") or {}).get("fit"):
        still = round(slideshow.still_seconds(lay["pages"], s, music), 3)
        for page in lay["pages"]:
            page.setdefault("seconds", still)
    lay["tracks"] = music
    lay["gains"] = dict(zip(("video", "music"), slideshow.gains(s)))
    return lay


@command("slideshow.musicIn", "Music in Folder", {"folder": {"type": "string"}}, mutates=False)
def slideshow_music_in(folder: str) -> dict:
    try:
        return {"tracks": slideshow.music_in(folder)}
    except RuntimeError as exc:
        raise CommandError(str(exc)) from exc


@command("slideshow.export", "Export Slideshow", {"ids": {"type": "array"}, "collection": {"type": "integer"}, "settings": {"type": "object"},
                                                  "format": {"type": "string", "enum": ["mp4", "pdf", "jpeg"]}, "path": {"type": "string"}, "name": {"type": "string"}, "wait": {"type": "boolean"}})
def slideshow_export(ids: Any = None, collection: int | None = None, settings: dict | None = None, format: str = "mp4", path: str | None = None,
                     name: str = "Slideshow", wait: bool = False) -> dict:
    pids = _ids(ids, collection)
    asp = _aspects(pids)
    s = slideshow.merged(settings)

    def job(progress):
        if format == "mp4":
            p = _out_path("Slideshows", name, "mp4", path)
            slideshow.write_video(pids, asp, s, p, progress)
            return {"path": str(p)}
        lay = slideshow.page_layout(pids, asp, s, for_pdf=format == "pdf")
        if format == "jpeg":
            folder = Path(path).expanduser() if path else rename.unique(_out_dir("Slideshows") / rename.safe(name))
            return {"paths": [str(f) for f in pages.write_jpegs(lay, folder, rename.safe(name), progress)], "folder": str(folder)}
        p = _out_path("Slideshows", name, "pdf", path)
        pages.write_pdf(lay, p, progress)
        return {"path": str(p)}
    return _wait(tasks.start("slideshow", f"Exporting slideshow ({format.upper()})", job), wait)


@command("web.options", "Web Gallery Options", mutates=False)
def web_options() -> dict:
    return {"templates": web.TEMPLATES, "defaults": web.DEFAULTS}


@command("web.preview", "Preview Web Gallery", {"ids": {"type": "array"}, "collection": {"type": "integer"}, "settings": {"type": "object"}, "base": {"type": "string"}}, mutates=False)
def web_preview(ids: Any = None, collection: int | None = None, settings: dict | None = None, base: str = "") -> dict:
    return {"html": web.preview_html(_ids(ids, collection), settings or {}, base)}


@command("web.export", "Export Web Gallery", {"ids": {"type": "array"}, "collection": {"type": "integer"}, "settings": {"type": "object"}, "folder": {"type": "string"},
                                              "name": {"type": "string"}, "upload": {"type": "boolean"}, "wait": {"type": "boolean"}})
def web_export(ids: Any = None, collection: int | None = None, settings: dict | None = None, folder: str | None = None, name: str = "Web Gallery",
               upload: bool = False, wait: bool = False) -> dict:
    pids = _ids(ids, collection)
    s = web.merged(settings)
    if upload:
        s["upload"] = passwords.open_web(s["upload"])
    dest = Path(folder).expanduser() if folder else rename.unique(_out_dir("Web") / rename.safe(name))

    def job(progress):
        index = web.write_site(pids, s, dest, progress)
        res: dict = {"path": str(index), "folder": str(dest), "photos": len(pids)}
        if progress.cancelled:
            res["photos"] = len(list((dest / "images" / "large").glob("*.jpg")))
        elif upload:
            res["uploaded"] = web.upload(dest, s["upload"], progress)
        return res
    return _wait(tasks.start("web", "Uploading web gallery" if upload else "Exporting web gallery", job), wait)


@command("proof.export", "Export Proofing Gallery", {"ids": {"type": "array"}, "collection": {"type": "integer"}, "folder": {"type": "string"}, "title": {"type": "string"},
                                                    "note": {"type": "string"}, "size": {"type": "integer", "minimum": 800, "maximum": 4000}, "names": {"type": "boolean"},
                                                    "limit": {"type": "integer", "minimum": 0, "description": "most photos the client may pick; 0 for no limit"}, "wait": {"type": "boolean"}},
         description="Makes a self-contained proofing gallery folder: the client opens index.html in any browser (no account, no server), picks, rejects, rates and comments, and sends back a small selections file for proof.import.")
def proof_export(ids: Any = None, collection: int | None = None, folder: str | None = None, title: str = "Proofs", note: str = "", size: int = 1600, names: bool = False,
                 limit: int = 0, wait: bool = False) -> dict:
    from app.output import proof
    pids = _ids(ids, collection)
    if not pids:
        raise CommandError("Choose the photos to proof first")
    dest = Path(folder).expanduser() if folder else rename.unique(_out_dir("Proofs") / rename.safe(title or "Proofs"))
    if dest.exists() and any(dest.iterdir()):
        raise CommandError(f"{dest} is not empty; choose a new folder")

    def job(progress):
        return proof.write(pids, dest, title or "Proofs", note, int(size), bool(names), progress, int(limit or 0))
    return _wait(tasks.start("proof", "Exporting proofing gallery", job), wait)


@command("proof.import", "Import Client Selections", {"path": {"type": "string", "description": "the selections .json file the client sent"}, "text": {"type": "string", "description": "or the copied text"},
                                                       "flags": {"type": "boolean"}, "ratings": {"type": "boolean"}},
         description="Applies a client's selections from a proofing gallery: picks and rejects as flags, stars as ratings, comments onto the photos, and a collection of the picks.")
def proof_import(path: str = "", text: str = "", flags: bool = True, ratings: bool = True) -> dict:
    from app.output import proof
    if path:
        try:
            text = Path(path).expanduser().read_text(encoding="utf-8")
        except OSError as exc:
            raise CommandError(f"Could not read {path}") from exc
    if not text.strip():
        raise CommandError("Give the selections file or paste its text")
    try:
        data = proof.parse(text)
    except ValueError as exc:
        raise CommandError(str(exc)) from exc
    res = proof.apply(data, bool(flags), bool(ratings))
    if not res["matched"]:
        raise CommandError("None of these photos are in this catalog")
    return res


@command("publish.services", "Publish Services", mutates=False)
def publish_services() -> dict:
    passwords.seal_plain(cat())
    return {"services": publish.services(), "kinds": publish_sdk.kinds()}


@command("publish.createService", "New Publish Service", {"kind": {"type": "string", "description": "folder, ftp, webdav, s3 or a plug-in kind from publish.plugins"}, "name": {"type": "string"}, "settings": {"type": "object"}})
def publish_create_service(kind: str, name: str, settings: dict | None = None) -> dict:
    if kind not in publish.KINDS and publish_sdk.get(kind) is None:
        raise CommandError(f"No publish service kind {kind}; see publish.plugins")
    settings = passwords.keep_service(settings or {})
    with cat().change("New Publish Service") as ch:
        sid = ch.insert("publish_services", kind=kind, name=name.strip() or publish_sdk.label(kind), settings=settings)
    return {"id": sid}


@command("publish.plugins", "Plug-in Manager", mutates=False)
def publish_plugins() -> dict:
    return publish_sdk.plugins()


@command("publish.reloadPlugins", "Reload Plug-ins", mutates=False)
def publish_reload_plugins() -> dict:
    publish_sdk.load(force=True)
    events.publish("list.changed", list="publish")
    return publish_sdk.plugins()


@command("publish.comments", "Published Photo Comments", {"id": {"type": "integer"}}, mutates=False)
def publish_comments(id: int) -> dict:
    from app.output import proof
    return {"threads": proof.comment_threads(int(id)) + publish.comments(int(id))}


@command("publish.addComment", "Add Comment", {"collection": {"type": "integer"}, "id": {"type": "integer"}, "text": {"type": "string"}}, mutates=False)
def publish_add_comment(collection: int, id: int, text: str) -> dict:
    if not text.strip():
        raise CommandError("Write a comment first")
    try:
        publish.add_comment(int(collection), int(id), text.strip())
    except RuntimeError as exc:
        raise CommandError(str(exc)) from exc
    return {"threads": publish.comments(int(id))}


@command("publish.updateService", "Edit Publish Service", {"id": {"type": "integer"}, "name": {"type": "string"}, "settings": {"type": "object"}})
def publish_update_service(id: int, name: str | None = None, settings: dict | None = None) -> dict:
    fields: dict = {}
    if name is not None:
        fields["name"] = name.strip()
    old = loads(cat().scalar("SELECT settings FROM publish_services WHERE id=?", (int(id),)), {})
    if settings is not None:
        fields["settings"] = passwords.keep_service(settings, old)
    with cat().change("Edit Publish Service") as ch:
        ch.update("publish_services", int(id), **fields)
    if settings is not None:
        passwords.forget_service(old, fields["settings"])
    return {"id": int(id)}


@command("publish.deleteService", "Remove Publish Service", {"id": {"type": "integer"}})
def publish_delete_service(id: int) -> dict:
    old = loads(cat().scalar("SELECT settings FROM publish_services WHERE id=?", (int(id),)), {})
    with cat().change("Remove Publish Service") as ch:
        for r in cat().rows("SELECT id FROM collections WHERE kind IN ('published', 'publishedSet') AND service_id=?", (int(id),)):
            ch.delete("published", collection_id=int(r["id"]))
            ch.delete("collection_photos", collection_id=int(r["id"]))
            ch.delete("collections", id=int(r["id"]))
        ch.delete("publish_services", id=int(id))
    passwords.forget_service(old)
    return {"deleted": int(id)}


@command("publish.status", "Publish Status", {"collection": {"type": "integer"}}, mutates=False)
def publish_status(collection: int) -> dict:
    return publish.status(int(collection))


@command("publish.markRepublish", "Mark to Republish", {"collection": {"type": "integer"}, "ids": {"type": "array", "description": "photos to mark; omit for every published photo in the collection"}})
def publish_mark_republish(collection: int, ids: Any = None) -> dict:
    pids = resolve_ids(ids) if ids else None
    return {"marked": publish.mark(int(collection), pids, False)}


@command("publish.markUpToDate", "Mark as Up-to-Date", {"collection": {"type": "integer"}, "ids": {"type": "array", "description": "photos to mark; omit for every new and modified photo"}})
def publish_mark_up_to_date(collection: int, ids: Any = None) -> dict:
    pids = resolve_ids(ids) if ids else None
    return {"marked": publish.mark(int(collection), pids, True)}


@command("publish.run", "Publish", {"collection": {"type": "integer"}, "wait": {"type": "boolean"}})
def publish_run(collection: int, wait: bool = False) -> dict:
    name = cat().scalar("SELECT name FROM collections WHERE id=?", (int(collection),)) or "collection"
    return _wait(tasks.start("publish", f"Publishing {name}", lambda progress: publish.run(int(collection), progress)), wait)


@command("video.trim", "Trim Video", {"id": {"type": "integer"}, "start": {"type": "number", "description": "seconds"}, "end": {"type": "number", "description": "seconds, 0 for the end"}})
def video_trim(id: int, start: float = 0.0, end: float = 0.0) -> dict:
    from app.engine.cmd_develop import after, current, store
    pid = int(id)
    if (cat().scalar("SELECT kind FROM photos WHERE id=?", (pid,)) or "") != "video":
        raise CommandError("Trim works on videos")
    start, end = max(0.0, float(start)), max(0.0, float(end))
    if end and end <= start:
        raise CommandError("The out point must come after the in point")
    dev, _ = current(pid)
    new = json.loads(json.dumps(dev))
    if start or end:
        new["video"] = {"trimStart": round(start, 3), "trimEnd": round(end, 3)}
    else:
        new.pop("video", None)
    with cat().change("Trim Video") as ch:
        store(ch, pid, new, "Trim Video")
    after([pid])
    return {"id": pid, "trimStart": start, "trimEnd": end}


@command("video.captureFrame", "Capture Frame", {"id": {"type": "integer"}, "time": {"type": "number", "description": "seconds into the video"}})
def video_capture_frame(id: int, time: float = 0.0) -> dict:
    import subprocess
    from app.engine.cmd_library import stack_group
    from app.services import importer
    pid = int(id)
    src = cat().photo_path(pid)
    if src is None or not src.is_file():
        raise CommandError("The video file is missing")
    if not shutil.which("ffmpeg"):
        raise CommandError("Capture Frame needs ffmpeg installed")
    t = max(0.0, float(time))
    out = rename.unique(src.with_name(f"{src.stem}-frame-{int(t * 1000):07d}.jpg"))
    r = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", str(src), "-frames:v", "1", "-q:v", "2", str(out)], capture_output=True, text=True)
    if r.returncode or not out.is_file():
        raise CommandError(f"ffmpeg could not read a frame at {t:.2f} s: {r.stderr.strip()[:200]}")
    res = importer.import_files([str(out)], "add", "", "", "", "", None, None, None, None, False, False)
    ids = [int(i) for i in res.get("ids") or []]
    if ids:
        try:
            stack_group([pid] + ids)
        except CommandError:
            pass
    return {"ids": ids, "path": str(out)}


@command("photo.setGps", "Set Location", {"ids": {"type": "array"}, "lat": {"type": "number"}, "lon": {"type": "number"}, "alt": {"type": "number"}})
def photo_set_gps(ids: Any = None, lat: float | None = None, lon: float | None = None, alt: float | None = None) -> dict:
    pids = resolve_ids(ids)
    if (lat is None) != (lon is None):
        raise CommandError("Pass both lat and lon, or neither to clear the location")
    if lat is not None and not (-90 <= float(lat) <= 90 and -180 <= float(lon) <= 180):
        raise CommandError("lat is -90 to 90 and lon is -180 to 180")
    with cat().change("Set Location" if lat is not None else "Remove Location") as ch:
        for pid in pids:
            ch.update("photos", pid, gps_lat=lat, gps_lon=lon, gps_alt=alt)
    return {"ids": pids, "lat": lat, "lon": lon}


_search_last = [0.0]


@command("gps.search", "Search the Map", {"query": {"type": "string", "description": "a place name or address"}, "limit": {"type": "integer"}}, mutates=False)
def gps_search(query: str, limit: int = 6) -> dict:
    import time as _time
    import httpx
    from app import __version__
    q = (query or "").strip()
    if not q:
        return {"results": []}
    m = re.match(r"^\s*(-?\d+(?:\.\d+)?)\s*[, ]\s*(-?\d+(?:\.\d+)?)\s*$", q)
    if m and -90 <= float(m.group(1)) <= 90 and -180 <= float(m.group(2)) <= 180:
        return {"results": [{"name": f"{float(m.group(1)):.6f}, {float(m.group(2)):.6f}", "lat": float(m.group(1)), "lon": float(m.group(2)), "bbox": None}]}
    wait = 1.05 - (_time.time() - _search_last[0])
    if wait > 0:
        _time.sleep(wait)
    _search_last[0] = _time.time()
    try:
        with httpx.Client(headers={"User-Agent": f"formlit/{__version__} (desktop photo library; map search)", "Accept-Language": "en"}, timeout=15) as client:
            resp = client.get("https://nominatim.openstreetmap.org/search", params={"q": q, "format": "jsonv2", "limit": max(1, min(10, int(limit)))})
    except httpx.HTTPError as e:
        raise CommandError(f"Map search is unavailable: {e}") from e
    if resp.status_code != 200:
        raise CommandError(f"Map search failed ({resp.status_code})")
    out = []
    for r in resp.json() or []:
        bb = r.get("boundingbox")
        out.append({"name": r.get("display_name", ""), "lat": float(r["lat"]), "lon": float(r["lon"]), "kind": r.get("type", ""),
                    "bbox": [float(bb[0]), float(bb[1]), float(bb[2]), float(bb[3])] if bb and len(bb) == 4 else None})
    return {"results": out, "attribution": "Data from OpenStreetMap contributors, ODbL 1.0"}


@command("gps.lookupAddress", "Look Up Addresses", {"ids": {"type": "array"}, "overwrite": {"type": "boolean"}, "wait": {"type": "boolean"}})
def gps_lookup(ids: Any = None, overwrite: bool = False, wait: bool = True) -> dict:
    import time as _time
    import httpx
    from app import __version__
    pids = resolve_ids(ids)
    rows = [r for r in cat().rows("SELECT id, gps_lat, gps_lon, meta FROM photos WHERE id IN (SELECT value FROM json_each(?)) AND gps_lat IS NOT NULL", (json.dumps(pids),))] if pids else []

    def job(progress):
        groups: dict[tuple, list] = {}
        for r in rows:
            groups.setdefault((round(float(r["gps_lat"]), 4), round(float(r["gps_lon"]), 4)), []).append(r)
        filled = 0
        with httpx.Client(headers={"User-Agent": f"formlit/{__version__} (desktop photo library; address lookup)", "Accept-Language": "en"}, timeout=20) as client:
            for i, ((la, lo), members) in enumerate(groups.items()):
                if progress.cancelled:
                    break
                resp = client.get("https://nominatim.openstreetmap.org/reverse", params={"lat": la, "lon": lo, "format": "jsonv2", "zoom": 16, "addressdetails": 1})
                if resp.status_code == 200:
                    a = (resp.json() or {}).get("address") or {}
                    found = {"city": a.get("city") or a.get("town") or a.get("village") or a.get("hamlet") or a.get("municipality") or "",
                             "state": a.get("state") or a.get("region") or a.get("county") or "", "country": a.get("country") or "",
                             "isoCountryCode": (a.get("country_code") or "").upper(),
                             "sublocation": a.get("road") or a.get("neighbourhood") or a.get("suburb") or ""}
                    with cat().change("Look Up Addresses") as ch:
                        for r in members:
                            meta = loads(r["meta"], {})
                            for k, v in found.items():
                                if v and (overwrite or not meta.get(k)):
                                    meta[k] = v
                            ch.update("photos", int(r["id"]), meta=meta)
                            filled += 1
                progress(i + 1, len(groups), f"Looking up {i + 1} of {len(groups)} places")
                _time.sleep(1.05)
        return {"photos": filled, "places": len(groups), "attribution": "Data from OpenStreetMap contributors, ODbL 1.0"}
    return _wait(tasks.start("geocode", "Looking up addresses", job), wait)


@command("location.list", "Saved Locations", mutates=False)
def location_list() -> dict:
    out = []
    for r in cat().rows("SELECT * FROM locations ORDER BY name COLLATE NOCASE"):
        n = 0
        lat, lon, rad = float(r["lat"]), float(r["lon"]), float(r["radius"])
        dlat = rad / 111.0
        for p in cat().rows("SELECT gps_lat, gps_lon FROM photos WHERE gps_lat BETWEEN ? AND ?", (lat - dlat, lat + dlat)):
            if _km(lat, lon, float(p["gps_lat"]), float(p["gps_lon"])) <= rad:
                n += 1
        out.append({"id": int(r["id"]), "name": r["name"], "lat": lat, "lon": lon, "radius": rad, "private": bool(r["private"]), "count": n})
    return {"locations": out}


def _km(a: float, b: float, c: float, d: float) -> float:
    import math
    p1, p2 = math.radians(a), math.radians(c)
    dp, dl = p2 - p1, math.radians(d - b)
    h = math.sin(dp / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(dl / 2) ** 2
    return 6371.0 * 2 * math.asin(min(1.0, math.sqrt(h)))


@command("location.save", "Save Location", {"id": {"type": "integer"}, "name": {"type": "string"}, "lat": {"type": "number", "minimum": -90, "maximum": 90},
                                            "lon": {"type": "number", "minimum": -180, "maximum": 180}, "radius": {"type": "number", "minimum": 0, "maximum": 20000}, "private": {"type": "boolean"}})
def location_save(name: str, lat: float, lon: float, radius: float = 0.2, private: bool = False, id: int | None = None) -> dict:
    with cat().change("Save Location") as ch:
        if id is None:
            lid = ch.insert("locations", name=name.strip() or "Location", lat=float(lat), lon=float(lon), radius=max(0.01, float(radius)), private=int(bool(private)))
        else:
            lid = int(id)
            ch.update("locations", lid, name=name.strip() or "Location", lat=float(lat), lon=float(lon), radius=max(0.01, float(radius)), private=int(bool(private)))
    return {"id": lid}


@command("location.delete", "Delete Location", {"id": {"type": "integer"}})
def location_delete(id: int) -> dict:
    with cat().change("Delete Location") as ch:
        ch.delete("locations", id=int(id))
    return {"deleted": int(id)}


def _gpx_points(text: str) -> list[tuple[float, float, float, float | None]]:
    root = ET.fromstring(text)
    pts = []
    for el in root.iter():
        if not el.tag.endswith("trkpt") and not el.tag.endswith("rtept"):
            continue
        t = next((c.text for c in el if c.tag.endswith("time")), None)
        ele = next((c.text for c in el if c.tag.endswith("ele")), None)
        if not t:
            continue
        when = datetime.fromisoformat(t.strip().replace("Z", "+00:00"))
        if when.tzinfo is None:
            when = when.replace(tzinfo=timezone.utc)
        pts.append((when.timestamp(), float(el.get("lat")), float(el.get("lon")), float(ele) if ele else None))
    pts.sort()
    return pts


@command("gps.tracklog", "Auto-Tag from Track Log", {"ids": {"type": "array"}, "path": {"type": "string"}, "gpx": {"type": "string"}, "offsetMinutes": {"type": "number"},
                                                     "maxGapMinutes": {"type": "number"}, "apply": {"type": "boolean"}})
def gps_tracklog(ids: Any = None, path: str | None = None, gpx: str | None = None, offsetMinutes: float | None = None, maxGapMinutes: float = 30.0,
                 apply: bool = True) -> dict:
    text = gpx if gpx else Path(path or "").expanduser().read_text(encoding="utf-8") if path else ""
    if not text:
        raise CommandError("Pass a GPX file path or its contents")
    pts = _gpx_points(text)
    if not pts:
        raise CommandError("The track log has no timed points")
    pids = resolve_ids(ids)
    explicit = offsetMinutes is not None
    if offsetMinutes is None:
        local = datetime.now().astimezone().utcoffset() or timedelta(0)
        offsetMinutes = local.total_seconds() / 60
    times = [p[0] for p in pts]
    matched: dict[int, list[float]] = {}
    for r in cat().rows("SELECT id, capture_time FROM photos WHERE id IN (SELECT value FROM json_each(?))", (json.dumps(pids),)):
        if not r["capture_time"]:
            continue
        try:
            when = datetime.fromisoformat(r["capture_time"])
        except ValueError:
            continue
        if when.tzinfo is not None and not explicit:
            ts = when.timestamp()
        else:
            ts = (when.replace(tzinfo=None) - timedelta(minutes=offsetMinutes)).replace(tzinfo=timezone.utc).timestamp()
        i = bisect.bisect_left(times, ts)
        cands = [j for j in (i - 1, i) if 0 <= j < len(pts)]
        if not cands:
            continue
        if 0 < i < len(pts) and times[i] - times[i - 1] <= maxGapMinutes * 60:
            a, b = pts[i - 1], pts[i]
            k = (ts - a[0]) / max(1e-6, b[0] - a[0])
            matched[int(r["id"])] = [a[1] + (b[1] - a[1]) * k, a[2] + (b[2] - a[2]) * k]
        else:
            j = min(cands, key=lambda j: abs(times[j] - ts))
            if abs(times[j] - ts) <= maxGapMinutes * 60:
                matched[int(r["id"])] = [pts[j][1], pts[j][2]]
    if apply and matched:
        with cat().change("Auto-Tag Locations") as ch:
            for pid, (la, lo) in matched.items():
                ch.update("photos", pid, gps_lat=la, gps_lon=lo)
    return {"matched": {str(k): v for k, v in matched.items()}, "count": len(matched), "points": len(pts), "track": [[p[1], p[2]] for p in pts[:: max(1, len(pts) // 2000)]],
            "start": datetime.fromtimestamp(pts[0][0], timezone.utc).isoformat(), "end": datetime.fromtimestamp(pts[-1][0], timezone.utc).isoformat(), "offsetMinutes": offsetMinutes}


@command("output.reveal", "Show in Folder", {"path": {"type": "string"}}, mutates=False)
def output_reveal(path: str) -> dict:
    p = Path(path).expanduser()
    if not p.exists():
        raise CommandError(f"Not found: {p}")
    export.reveal(p)
    return {"path": str(p), "desktop": config.is_desktop()}


@command("prefs.get", "Preferences", mutates=False)
def prefs_get() -> dict:
    return prefs.load()


@command("prefs.set", "Set Preferences", {"values": {"type": "object"}})
def prefs_set(values: dict) -> dict:
    if "templates" in values:
        values = {**values, "templates": passwords.keep_templates(values["templates"])}
    out = prefs.update(values)
    if {"autoWriteXmp", "xmpIntoFiles"} & set(values):
        from app.services import xmpwrite
        xmpwrite.configure()
    if "outsideAgents" in values:
        agents.changed()
    return out
