import io
import json
import os
import re
import shutil
import struct
import subprocess
from pathlib import Path

from app.services import metadata
from app.services.xmpembed import TYPE_SIZE, _ifd0

TIFF = {".tif", ".tiff", ".dng"}
IN_PLACE = TIFF | {".jpg", ".jpeg", ".jpe", ".heic", ".heif", ".hif", ".avif", ".webp"}
GPS_IFD = 0x8825
GEO_TAGS = {33550, 33922, 34264, 34735, 34736, 34737}
IFD_LINKS = {330, 34665}
WHOLE_RAW = 50828
IIM_PLACES = {26, 27, 90, 92, 95, 100, 101}
HEAD = 8 * 1024 * 1024
NAMES = rb"(?:(?i:gps)[\w.-]*|City|State|Country|CountryCode|Location|LocationCreated|LocationShown|shotLocation)(?![\w.-])"
PACKET = re.compile(rb"<(?:[\w.-]+:)?RDF\b.*?</(?:[\w.-]+:)?RDF\s*>", re.S)
NODE = re.compile(rb"<([\w.-]+:" + NAMES + rb")(?:[^>\"']|\"[^\"]*\"|'[^']*')*?(?:/>|>.*?</\1\s*>)", re.S)
ATTR = re.compile(rb"\s[\w.-]+:" + NAMES + rb"\s*=\s*(?:\"[^\"]*\"|'[^']*')")
NAMED = re.compile(rb"[<\s/][\w.-]+:" + NAMES + rb"\s*[=/>\s]")
EXIF = re.compile(rb"(?:Exif\0\0|EXIF.{4})(?=II\*\0|MM\0\*)", re.S)
IRB = re.compile(rb"\xff\xed(..)Photoshop 3\.0\0(?=8BIM)", re.S)
CLIP = re.compile(rb"\0\0\0([\x10-\xff])(?:\xa9xyz|loci)", re.S)
POINTER = re.compile(rb"\x25\x88[\x04\x0d]\0\x01\0\0\0|\x88\x25\0[\x04\x0d]\0\0\0\x01", re.S)
SEALED = re.compile(rb"Raw profile type (?:exif|APP1|xmp|iptc|8bim)|brob(?:Exif|xml )|com\.apple\.quicktime\.location")
TAGS = re.compile(r"location|gps|xyz", re.I)
PLACE = re.compile(r"([+-]\d{1,3}\.\d+)([+-]\d{1,3}\.\d+)")
LOCI = re.compile(rb"loci\0{4}..[^\0]*\0.(.{8})", re.S)


def refuse(name: str) -> ValueError:
    return ValueError(f"formlit cannot remove the location from {name}. Choose another format for it")


def _clear(data: bytearray, at: int, size: int, fill: bytes = b"\0") -> None:
    if at + size > len(data):
        raise ValueError("a value lies outside the file")
    data[at:at + size] = fill * size


def _iim(data: bytearray, at: int, end: int) -> None:
    while at + 5 <= end and data[at] == 0x1C:
        size = struct.unpack_from(">H", data, at + 3)[0]
        if size & 0x8000:
            raise ValueError("a long IPTC value")
        if data[at + 1] == 2 and data[at + 2] in IIM_PLACES:
            _clear(data, at + 5, size, b" ")
        at += 5 + size


def _irb(data: bytearray, at: int, end: int) -> None:
    while at + 12 <= end and data[at:at + 4] == b"8BIM":
        kind, name = struct.unpack_from(">HB", data, at + 4)
        at += 6 + (name + 2) // 2 * 2
        size = struct.unpack_from(">I", data, at)[0]
        at += 4
        if kind == 1028:
            _iim(data, at, at + size)
        elif kind == 1058 and size > 8 and not data.startswith(b"Exif", at):
            _ifds(data, at)
        at += size + size % 2


def _ifds(data: bytearray, base: int, camera_only: bool = False) -> None:
    e, first = _ifd0(bytes(data[base:base + 8]))
    todo, seen = [(first, True)], {0}
    while todo:
        off, chained = todo.pop()
        at = base + off
        if off in seen or at + 2 > len(data):
            continue
        seen.add(off)
        n = struct.unpack_from(e + "H", data, at)[0]
        p = at + 2
        while p < at + 2 + 12 * n:
            tag, typ, count, val = struct.unpack_from(e + "HHII", data, p)
            size = TYPE_SIZE.get(typ, 1) * count
            if tag == WHOLE_RAW and not camera_only:
                raise ValueError("the raw file is packed inside")
            if tag == GPS_IFD or (tag in GEO_TAGS and not camera_only):
                if tag == GPS_IFD:
                    _empty(data, base, val, e)
                elif size > 4:
                    _clear(data, base + val, size)
                end = at + 2 + 12 * n + 4
                data[p:end] = data[p + 12:end] + bytes(12)
                n -= 1
                struct.pack_into(e + "H", data, at, n)
                continue
            if tag in IFD_LINKS:
                todo.extend((o, False) for o in ([val] if size <= 4 else struct.unpack_from(f"{e}{count}I", data, base + val)))
            elif tag == 33723 and size > 4 and not camera_only:
                _iim(data, base + val, base + val + size)
            elif tag == 34377 and size > 4 and not camera_only:
                _irb(data, base + val, base + val + size)
            p += 12
        if chained:
            todo.append((struct.unpack_from(e + "I", data, at + 2 + 12 * n)[0], True))


def _empty(data: bytearray, base: int, off: int, e: str) -> None:
    at = base + off
    n = struct.unpack_from(e + "H", data, at)[0]
    for k in range(n):
        _, typ, count, val = struct.unpack_from(e + "HHII", data, at + 2 + 12 * k)
        size = TYPE_SIZE.get(typ, 1) * count
        if size > 4:
            _clear(data, base + val, size)
    _clear(data, at, 2 + 12 * n)


def _blank(m: re.Match) -> bytes:
    return b" " * len(m.group())


def _clean(data: bytearray, tiff: bool) -> None:
    if tiff:
        _ifds(data, 0)
    for m in list(EXIF.finditer(data)):
        _ifds(data, m.end())
    for m in list(IRB.finditer(data)):
        _irb(data, m.end(), m.start() + 2 + int.from_bytes(m.group(1), "big"))
    for m in list(PACKET.finditer(data)):
        data[m.start():m.end()] = ATTR.sub(_blank, NODE.sub(_blank, m.group()))
    for m in list(CLIP.finditer(data)):
        size = m.group(1)[0]
        data[m.start() + 4:m.start() + size] = b"free" + bytes(size - 8)


def _held(path: Path, data: bytes | bytearray) -> bool:
    exif = metadata.read_exif(path)
    if exif.get("gpsLat") is not None or exif.get("gpsLon") is not None or (not exif and POINTER.search(data)):
        return True
    return any(NAMED.search(m.group()) for m in PACKET.finditer(data)) or bool(CLIP.search(data) or SEALED.search(data))


def copy_without(src: Path, dest: Path) -> None:
    data = bytearray(src.read_bytes())
    ext = src.suffix.lower()
    if ext not in IN_PLACE:
        if _held(src, data):
            raise refuse(src.name)
        shutil.copy2(src, dest)
        return
    part = dest.with_name(dest.name + ".part")
    try:
        _clean(data, ext in TIFF)
        part.write_bytes(data)
        if _held(part, data):
            raise refuse(src.name)
        shutil.copystat(src, part)
        os.replace(part, dest)
    except (ValueError, struct.error, IndexError) as exc:
        raise refuse(src.name) from exc
    finally:
        part.unlink(missing_ok=True)


def drop_camera_place(path: Path) -> None:
    if metadata.read_exif(path).get("gpsLat") is None:
        return
    data = bytearray(path.read_bytes())
    part = path.with_name(path.name + ".part")
    try:
        if path.suffix.lower() in TIFF:
            _ifds(data, 0, True)
        for m in list(EXIF.finditer(data)):
            _ifds(data, m.end(), True)
        part.write_bytes(data)
        if metadata.read_exif(part).get("gpsLat") is not None:
            raise ValueError("the camera's location is still there")
        os.replace(part, path)
    except (struct.error, IndexError) as exc:
        raise ValueError("its EXIF cannot be read") from exc
    finally:
        part.unlink(missing_ok=True)


def _probe(path: Path) -> list[dict]:
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format_tags:stream=codec_type:stream_tags", "-of", "json", str(path)], capture_output=True, timeout=60)
    found = json.loads(out.stdout or b"{}") if out.returncode == 0 else {}
    return [found["format"], *(found.get("streams") or [])] if "format" in found else []


def _gps_in_picture(src: Path) -> bool:
    if src.suffix.lower() not in (".mts", ".m2ts"):
        return False
    with src.open("rb") as f:
        head = f.read(HEAD)
    return any(0xB1 <= t <= 0xB4 for m in re.finditer(rb"MDPM(.)", head, re.S) for t in head[m.end():m.end() + 5 * m.group(1)[0]:5])


def video_args(src: Path, copied: bool) -> list[str]:
    if not shutil.which("ffmpeg"):
        raise ValueError(f"formlit needs ffmpeg to remove the location from {src.name}")
    parts = _probe(src)
    if not parts or (copied and _gps_in_picture(src)):
        raise refuse(src.name)
    if not any(TAGS.search(k) for p in parts for k in p.get("tags") or {}) and all(p.get("codec_type") in ("video", "audio") for p in parts[1:]):
        return []
    drop = [a for k in parts[0].get("tags") or {} if TAGS.search(k) for a in ("-metadata", f"{k}=")]
    return [*(["-map", "0:v", "-map", "0:a?"] if copied else ["-sn", "-dn"]), *drop]


def check_video(path: Path, name: str) -> None:
    parts = _probe(path)
    if not parts or any(TAGS.search(k) for p in parts for k in p.get("tags") or {}):
        raise refuse(name)


def of_photo(path: Path) -> dict:
    exif = metadata.read_exif(path)
    data = b"" if exif else path.read_bytes()
    m = EXIF.search(data)
    if not m:
        return exif
    import exifread
    tags = exifread.process_file(io.BytesIO(data[m.end():]), details=False)
    return {"gpsLat": metadata._gps(tags, "GPSLatitude", "GPSLatitudeRef"), "gpsLon": metadata._gps(tags, "GPSLongitude", "GPSLongitudeRef")}


def of_video(path: Path) -> dict:
    if shutil.which("ffprobe"):
        texts = [str(v) for p in _probe(path) for k, v in (p.get("tags") or {}).items() if TAGS.search(k)]
    else:
        with path.open("rb") as f:
            head = f.read(HEAD)
            f.seek(max(0, path.stat().st_size - HEAD))
            ends = head + f.read()
        for box in LOCI.finditer(ends):
            lon, lat = struct.unpack(">ii", box.group(1))
            if (lon or lat) and abs(lat) <= 90 << 16 and abs(lon) <= 180 << 16:
                return {"gpsLat": lat / 65536, "gpsLon": lon / 65536}
        texts = [ends.decode("latin-1")]
    for m in filter(None, map(PLACE.search, texts)):
        return {"gpsLat": float(m.group(1)), "gpsLon": float(m.group(2))}
    return {}
