import io
import os
import platform
import string
import time
from datetime import date
from pathlib import Path
from typing import Any, Callable

from fastapi import APIRouter, File, UploadFile
from fastapi.responses import JSONResponse, Response

from app.core import config
from app.services import cameras, decode, drives
from app.services.rename import safe, unique

router = APIRouter(prefix="/api/files", tags=["files"])


DRIVE_REMOVABLE, DRIVE_FIXED = 2, 3


def _drive_type(root: str) -> int:
    try:
        import ctypes
        return int(ctypes.windll.kernel32.GetDriveTypeW(root))
    except (AttributeError, OSError):
        return 0


def _has_dcim(p: Path) -> bool:
    try:
        return (p / "DCIM").is_dir()
    except OSError:
        return False


def _drive(letter: str, kind_of: Callable[[str], int] = _drive_type) -> dict:
    root = f"{letter}:\\"
    system = os.environ.get("SystemDrive", "C:").upper().rstrip("\\")
    kind = kind_of(root)
    card = f"{letter}:".upper() != system and kind in (DRIVE_REMOVABLE, DRIVE_FIXED) and _has_dcim(Path(root))
    return {"name": f"{letter}:", "path": root, "kind": "drive", "removable": kind == DRIVE_REMOVABLE, "card": card}


def _volume(child: Path) -> dict:
    try:
        boot = child.resolve() == Path("/")
    except OSError:
        boot = False
    return {"name": child.name, "path": str(child), "kind": "volume", "removable": not boot, "card": not boot and _has_dcim(child)}


def _roots() -> list[dict]:
    home = Path.home()
    out = [{"name": "Home", "path": str(home), "kind": "home"}]
    for name in ("Pictures", "Desktop", "Downloads"):
        p = home / name
        if p.is_dir():
            out.append({"name": name, "path": str(p), "kind": name.lower()})
    system = platform.system()
    if system == "Windows":
        for letter in drives.windows_letters() or [c for c in string.ascii_uppercase if Path(f"{c}:\\").exists()]:
            out.append({**_drive(letter), **_details(f"{letter}:\\")})
    else:
        for child in _mounted_volumes():
            out.append({**_volume(child), **_details(str(child))})
        out.append({"name": "Computer", "path": "/", "kind": "root"})
    return out + [{**c, "removable": False, "card": True} for c in cameras.roots()]


def _user() -> str:
    try:
        import getpass
        return os.environ.get("USER") or getpass.getuser()
    except (ImportError, KeyError, OSError):
        return ""


def _mounted_volumes() -> list[Path]:
    """Every drive a person plugged in or mounted: /Volumes on macOS, and on Linux the mount points under /media,
    /media/[user], /run/media/[user] and /mnt. A folder there that is not a mount point (/media/[user] itself, or an
    empty /mnt/usb) is not a drive and is left out; on macOS every entry of /Volumes is one."""
    found: list[Path] = []
    user = _user()
    bases = ["/Volumes"] if platform.system() == "Darwin" else ["/media", f"/media/{user}", f"/run/media/{user}", "/mnt"]
    for base in bases:
        b = Path(base)
        try:
            children = sorted(b.iterdir(), key=lambda c: c.name.lower()) if b.is_dir() else []
        except OSError:
            continue
        for child in children:
            if child.name.startswith(".") or child.name.startswith("com.apple."):
                continue
            try:
                if not child.is_dir():
                    continue
            except OSError:
                continue
            if platform.system() != "Darwin" and not os.path.ismount(child):
                continue
            if child not in found:
                found.append(child)
    return found


def _details(path: str) -> dict:
    """What the picker and the import dialog show beside a drive: its label, its file system, and whether it can be
    written to or is a network share. Kept apart from _drive and _volume, whose answers stay as they were."""
    try:
        v = drives.info(path)
    except OSError:
        return {}
    return {"label": v["name"], "filesystem": v["filesystem"], "readOnly": v["readOnly"], "network": v["network"]}


@router.get("/roots")
def roots() -> dict:
    return {"roots": _roots(), "library": str(config.library_dir())}


@router.get("/list")
def listing(path: str, hidden: bool = False) -> Any:
    if cameras.is_camera(path):
        try:
            return cameras.listing(path)
        except cameras.CameraError as exc:
            return JSONResponse({"ok": False, "error": str(exc)}, status_code=404)
    p = Path(_whole_drive(path)).expanduser()
    try:
        folder = p.is_dir()
    except OSError as exc:
        return JSONResponse({"ok": False, "error": drives.explain(exc, p)}, status_code=403)
    if not folder:
        v = drives.info(p)
        why = drives.explain(FileNotFoundError(2, "No such folder", str(p)), p) if not v["online"] else f"Not a folder: {path}"
        return JSONResponse({"ok": False, "error": why}, status_code=404)
    dirs, files = [], []
    try:
        entries = sorted(p.iterdir(), key=lambda e: e.name.lower())
    except OSError as exc:
        return JSONResponse({"ok": False, "error": drives.explain(exc, p)}, status_code=403)
    for e in entries:
        if not hidden and e.name.startswith("."):
            continue
        try:
            if e.is_dir():
                dirs.append({"name": e.name, "path": str(e)})
            elif decode.supported(e):
                st = e.stat()
                files.append({"name": e.name, "path": str(e), "size": st.st_size, "mtime": st.st_mtime, "kind": decode.kind_of(e)})
        except OSError:
            continue
    parent = str(p.parent) if p.parent != p else None
    crumbs = [{"name": q.name or (drives.info("/")["name"] if str(q) == "/" else q.anchor.rstrip("\\/") or q.anchor), "path": str(q)} for q in reversed([p, *p.parents])]
    return {"path": str(p), "parent": parent, "dirs": dirs, "files": files, "crumbs": crumbs}


def _whole_drive(path: str) -> str:
    """On Windows "E:" means the folder E: was last in, not the drive; a person who types it means E:\\."""
    raw = (path or "").strip()
    if os.name == "nt" and len(raw) == 2 and raw[1] == ":" and raw[0].isalpha():
        return raw + "\\"
    return raw


@router.get("/check")
def check(path: str, write: bool = True) -> dict:
    """Whether a folder can take a catalog, an export, imported copies or the AI models: the drive it is on, its file
    system, and a sentence when formlit cannot write there."""
    return drives.check(_whole_drive(path), write)


@router.get("/thumb")
def thumb(path: str, long: int = 320) -> Any:
    if cameras.is_camera(path):
        return _camera_thumb(path, long)
    p = Path(path).expanduser()
    if not p.is_file() or not decode.supported(p):
        return JSONResponse({"ok": False, "error": "Not a supported image"}, status_code=404)
    im = decode.embedded_preview(p, max(64, min(long, 1024)))
    if im is None:
        return JSONResponse({"ok": False, "error": "No preview"}, status_code=404)
    buf = io.BytesIO()
    im.convert("RGB").save(buf, "JPEG", quality=80)
    return Response(buf.getvalue(), media_type="image/jpeg", headers={"Cache-Control": "private, max-age=600"})


def _camera_thumb(path: str, long: int) -> Any:
    from PIL import Image, UnidentifiedImageError
    try:
        data = cameras.thumbnail(path)
    except cameras.CameraError as exc:
        return JSONResponse({"ok": False, "error": str(exc)}, status_code=404)
    if not data:
        return JSONResponse({"ok": False, "error": "No preview"}, status_code=404)
    try:
        im = Image.open(io.BytesIO(data))
        im.thumbnail((max(64, min(long, 1024)),) * 2)
    except (UnidentifiedImageError, OSError):
        return JSONResponse({"ok": False, "error": "No preview"}, status_code=404)
    buf = io.BytesIO()
    im.convert("RGB").save(buf, "JPEG", quality=80)
    return Response(buf.getvalue(), media_type="image/jpeg", headers={"Cache-Control": "private, max-age=600"})


@router.post("/upload")
async def upload(files: list[UploadFile] = File(...)) -> dict:
    dest = config.library_dir() / "Uploads" / date.today().isoformat()
    dest.mkdir(parents=True, exist_ok=True)
    saved, skipped = [], []
    for f in files:
        name = safe(Path(f.filename or "upload").name)
        if not decode.supported(Path(name)):
            skipped.append(name)
            continue
        target = unique(dest / name)
        with target.open("wb") as out:
            while chunk := await f.read(1 << 20):
                out.write(chunk)
        saved.append(str(target))
    return {"paths": saved, "skipped": skipped, "folder": str(dest)}


@router.post("/upload/presets")
async def upload_presets(files: list[UploadFile] = File(...)) -> dict:
    dest = config.temp_dir() / "presets-in" / f"{time.time_ns()}"
    dest.mkdir(parents=True, exist_ok=True)
    saved = []
    for f in files:
        name = safe(Path(f.filename or "preset.xmp").name)
        if Path(name).suffix.lower() not in (".xmp", ".lrtemplate", ".flpreset", ".cube", ".dcp", ".zip"):
            continue
        target = unique(dest / name)
        with target.open("wb") as out:
            while chunk := await f.read(1 << 20):
                out.write(chunk)
        saved.append(str(target))
    return {"paths": saved}
