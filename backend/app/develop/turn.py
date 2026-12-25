import copy
import json
import math
import re
from pathlib import Path
from typing import Any, Callable

import cv2
import numpy as np

from app.core import config
from app.develop.geometry import KEYSTONE_MAX, rot_x, rot_y, rot_z
from app.develop.masks import bitmap_path

SIDE = re.compile(r"-r[0-3](?:-\d+)?$")


def _num(v: Any) -> bool:
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _tidy(v: float, digits: int = 9) -> float:
    r = round(float(v), digits) + 0.0
    return int(r) if r == int(r) else r


def orientation(dev: dict | None) -> int:
    v = (dev or {}).get("orientation")
    return int(v) % 4 if _num(v) else 0


def base_key(key: str) -> str:
    return SIDE.sub("", key)


def side_key(key: str, side: int) -> str:
    return f"{base_key(key)}-r{side % 4}" if side % 4 else base_key(key)


def _pair(v: Any) -> bool:
    return isinstance(v, (list, tuple)) and len(v) >= 2 and _num(v[0]) and _num(v[1])


def _point(p: Any, turns: int) -> Any:
    if not _pair(p):
        return p
    x, y = p[0], p[1]
    x, y = ((1 - y, x), (1 - x, 1 - y), (y, 1 - x))[turns - 1]
    return [_tidy(x), _tidy(y), *p[2:]]


def _offset(p: Any, turns: int) -> Any:
    if not _pair(p):
        return p
    x, y = p[0], p[1]
    x, y = ((-y, x), (-x, -y), (y, -x))[turns - 1]
    return [_tidy(x), _tidy(y), *p[2:]]


def _points(v: Any, turns: int) -> Any:
    return [_point(p, turns) for p in v] if isinstance(v, list) else v


def _rect(r: Any, turns: int) -> Any:
    if not isinstance(r, (list, tuple)) or len(r) != 4 or not all(_num(v) for v in r):
        return r
    a, b = _point(r[:2], turns), _point(r[2:], turns)
    return [min(a[0], b[0]), min(a[1], b[1]), max(a[0], b[0]), max(a[1], b[1])]


def turned_box(x: float, y: float, w: float, h: float, turns: int) -> tuple:
    turns = int(turns) % 4
    if not turns or not all(_num(v) for v in (x, y, w, h)):
        return x, y, w, h
    x0, y0, x1, y1 = _rect([x, y, x + w, y + h], turns)
    return x0, y0, _tidy(x1 - x0), _tidy(y1 - y0)


def turned_masks(masks: list, side: int) -> list:
    out = copy.deepcopy(masks)
    for m in out:
        for c in m.get("components") or []:
            key = (c.get("shape") or {}).get("bitmap")
            if key:
                c["shape"]["bitmap"] = side_key(key, side)
    return out


def _swap(d: dict, a: str, b: str) -> None:
    va, vb = d.pop(a, None), d.pop(b, None)
    if vb is not None:
        d[a] = vb
    if va is not None:
        d[b] = va


def _strokes(v: Any, turns: int) -> Any:
    return [{**s, "points": _points(s.get("points"), turns)} if isinstance(s, dict) else s for s in v] if isinstance(v, list) else v


def _free(side: Callable[[str], Path], key: str, to: int, same: Callable[[Path], bool]) -> tuple[str, bool]:
    base = base_key(key)
    if side(base).is_file() and same(side(base)):
        return base, True
    name, n = f"{base}-r{to}", 1
    while side(name).is_file():
        if same(side(name)):
            return name, True
        name, n = f"{base}-r{to}-{n}", n + 1
    return name, False


def _inside(key: str) -> bool:
    return not Path(key).is_absolute() and ".." not in Path(key).parts


def _turn_bitmap(photo_id: int, key: str, to: int, turns: int) -> tuple[str, int, int]:
    if not _inside(key):
        return key, 0, 0
    old = bitmap_path(photo_id, key)
    raw = cv2.imread(str(old), cv2.IMREAD_UNCHANGED) if old.is_file() else None
    if raw is None:
        return side_key(key, to), 0, 0
    want = np.ascontiguousarray(np.rot90(raw, -turns))

    def same(p: Path) -> bool:
        have = cv2.imread(str(p), cv2.IMREAD_UNCHANGED)
        return have is not None and have.dtype == want.dtype and np.array_equal(have, want)
    name, there = _free(lambda k: bitmap_path(photo_id, k), key, to, same)
    if not there and not cv2.imwrite(str(bitmap_path(photo_id, name)), want):
        raise OSError(f"The mask {name} could not be written")
    return name, old.stat().st_size, bitmap_path(photo_id, name).stat().st_size


def _turn_patch(key: str, to: int, turns: int) -> str:
    def path(k: str) -> Path:
        return config.masks_dir() / f"{k}.npy"
    if not _inside(key):
        return key
    try:
        arr = np.load(path(key), allow_pickle=False)
        note = json.loads(path(key).with_suffix(".json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return key
    want = np.ascontiguousarray(np.rot90(arr, -turns))

    def same(p: Path) -> bool:
        have = np.load(p, allow_pickle=False)
        return have.dtype == want.dtype and np.array_equal(have, want, equal_nan=True)
    name, there = _free(path, key, to, same)
    if not there:
        np.save(path(name), want)
        path(name).with_suffix(".json").write_text(json.dumps({**note, "rect": _rect(note.get("rect"), turns)}), encoding="utf-8")
    return name


def _geometry(geo: dict, turns: int) -> None:
    angles = {k: float(geo[k]) if _num(geo.get(k)) else 0.0 for k in ("vertical", "horizontal", "rotate")}
    quarter = rot_z(math.pi / 2 * turns)
    if angles["vertical"] or angles["horizontal"]:
        m = quarter @ rot_x(math.radians(-angles["vertical"] / 100.0 * KEYSTONE_MAX)) @ rot_y(math.radians(angles["horizontal"] / 100.0 * KEYSTONE_MAX)) \
            @ rot_z(math.radians(angles["rotate"])) @ quarter.T
        found = {"vertical": -math.degrees(math.atan2(-m[1, 2], m[2, 2])) / KEYSTONE_MAX * 100.0,
                 "horizontal": math.degrees(math.asin(min(1.0, max(-1.0, m[0, 2])))) / KEYSTONE_MAX * 100.0,
                 "rotate": math.degrees(math.atan2(-m[0, 1], m[0, 0]))}
        for k, v in found.items():
            geo[k] = _tidy(v, 4)
    if turns % 2 and _num(geo.get("aspect")):
        geo["aspect"] = _tidy(-geo["aspect"])
    x, y = (float(geo[k]) if _num(geo.get(k)) else 0.0 for k in ("offsetX", "offsetY"))
    if x or y:
        geo["offsetX"], geo["offsetY"] = (_tidy(v) for v in ((y, -x), (-x, -y), (-y, x))[turns - 1])
    vals = geo.get("uprightTransform")
    if isinstance(vals, list) and len(vals) == 9 and all(_num(v) for v in vals):
        geo["uprightTransform"] = [_tidy(v) for v in (quarter @ np.array(vals, np.float64).reshape(3, 3) @ quarter.T).reshape(-1)]
    if isinstance(geo.get("uprightGuides"), list):
        geo["uprightGuides"] = [_offset(g[:2], turns) + _offset(g[2:], turns) if isinstance(g, list) and len(g) == 4 else g for g in geo["uprightGuides"]]


def turned(dev: dict, turns: int, photo_id: int) -> dict:
    turns = int(turns) % 4
    out = copy.deepcopy(dev)
    if not turns:
        return out
    to = (orientation(dev) + turns) % 4
    out["orientation"] = to
    done: dict[str, tuple[str, int, int]] = {}

    def bitmap(key: str) -> tuple[str, int, int]:
        if key not in done:
            done[key] = _turn_bitmap(photo_id, key, to, turns)
        return done[key]

    def shape(s: dict) -> None:
        for k in ("start", "end", "center"):
            if k in s:
                s[k] = _point(s[k], turns)
        if turns % 2:
            _swap(s, "rx", "ry")
        for k in ("strokes", "points", "box"):
            if k in s:
                s[k] = {"strokes": _strokes, "points": _points, "box": _rect}[k](s[k], turns)
        key = s.get("bitmap") or ("depth" if s.get("kind") == "depthRange" else None)
        name, was, now = bitmap(key) if isinstance(key, str) else ("", 0, 0)
        if name:
            s["bitmap"] = name
        edge = s.get("outline")
        if isinstance(edge, dict):
            for k in ("edit", "orig"):
                if isinstance(edge.get(k), list):
                    edge[k] = [_points(p, turns) for p in edge[k]]
            if was and edge.get("sig") == was:
                edge["sig"] = now

    def components(owner: Any) -> None:
        for c in (owner.get("components") if isinstance(owner, dict) else None) or []:
            if isinstance(c, dict) and isinstance(c.get("shape"), dict):
                shape(c["shape"])

    crop = out.get("crop")
    if isinstance(crop, dict):
        if "rect" in crop:
            crop["rect"] = _rect(crop["rect"], turns)
        if turns % 2:
            _swap(crop, "flipH", "flipV")
    if isinstance(out.get("geometry"), dict):
        _geometry(out["geometry"], turns)
    for m in out.get("masks") or []:
        components(m)
    for layer in out.get("layers") or []:
        components(layer.get("mask") if isinstance(layer, dict) else None)
    for s in out.get("spots") or []:
        s["points"] = _points(s.get("points"), turns)
        if s.get("source"):
            s["source"] = _offset(s["source"], turns)
        if isinstance(s.get("sampleFrom"), list):
            s["sampleFrom"] = _rect(s["sampleFrom"], turns)
        moved = {k: _turn_patch(k, to, turns) for k in {s.get("patch"), *(s.get("variants") or [])} if isinstance(k, str) and k}
        if s.get("patch") in moved:
            s["patch"] = moved[s["patch"]]
        if isinstance(s.get("variants"), list):
            s["variants"] = [moved.get(k, k) for k in s["variants"]]
    for e in out.get("redEye") or []:
        e["center"] = _point(e.get("center"), turns)
        if isinstance(e.get("catchlight"), list):
            e["catchlight"] = _point(e["catchlight"], turns)
        if turns % 2:
            _swap(e, "rx", "ry")
    blur = out.get("lensBlur")
    if isinstance(blur, dict):
        if isinstance(blur.get("depth"), str) and blur["depth"]:
            blur["depth"] = bitmap(blur["depth"])[0]
        if "refine" in blur:
            blur["refine"] = _strokes(blur["refine"], turns)
    return out
