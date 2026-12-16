"""The part of OpenCV formlit's develop pipeline uses, written with numpy and Pillow, for Android only (contract C5, W7).

OpenCV has no Android build for Python 3.13, and developing photos is formlit's core, so android_guard puts this module in
sys.modules as `cv2` on Android. It answers the calls the pipeline makes (resize, Gaussian blur, Sobel, Laplacian,
separable and small 2D filters, affine warps and remaps with OpenCV's border modes, erode and dilate, borders, colour
order, PNG and JPEG encoding, mask files and polygons, phase correlation) the same way within float tolerance, more slowly.
Anything else raises ModuleNotFoundError for cv2, which the engine answers with a plain "Not available on Android".
"""

import io

import numpy as np
from PIL import Image, ImageDraw

__version__ = "formlit-lite"

INTER_NEAREST, INTER_LINEAR, INTER_CUBIC, INTER_AREA, INTER_LANCZOS4 = 0, 1, 2, 3, 4
WARP_INVERSE_MAP = 16
BORDER_CONSTANT, BORDER_REPLICATE, BORDER_REFLECT, BORDER_WRAP, BORDER_REFLECT_101 = 0, 1, 2, 3, 4
BORDER_REFLECT101 = BORDER_DEFAULT = BORDER_REFLECT_101
CV_8U, CV_32F, CV_64F = 0, 5, 6
MORPH_RECT, MORPH_CROSS, MORPH_ELLIPSE = 0, 1, 2
COLOR_RGB2BGR = COLOR_BGR2RGB = 4
COLOR_RGB2GRAY = 7
IMREAD_UNCHANGED = -1
IMWRITE_JPEG_QUALITY, IMWRITE_PNG_COMPRESSION = 1, 16
LINE_AA = 16
_PAD = {BORDER_REPLICATE: "edge", BORDER_REFLECT: "symmetric", BORDER_REFLECT_101: "reflect", BORDER_WRAP: "wrap"}


class error(Exception):
    pass


def _refuse(name: str):
    from app.core import android_guard
    raise ModuleNotFoundError(android_guard.message("cv2"), name="cv2")


def __getattr__(name: str):
    if name.startswith("__"):
        raise AttributeError(name)
    if name.isupper():
        return 0
    return lambda *_a, **_k: _refuse(name)


def _pad(img: np.ndarray, top: int, bottom: int, left: int, right: int, border: int, value: float = 0.0) -> np.ndarray:
    width = [(top, bottom), (left, right)] + [(0, 0)] * (img.ndim - 2)
    if border == BORDER_CONSTANT:
        return np.pad(img, width, mode="constant", constant_values=value)
    return np.pad(img, width, mode=_PAD.get(border, "reflect"))


def copyMakeBorder(src, top, bottom, left, right, borderType, dst=None, value=0):
    v = value[0] if isinstance(value, (tuple, list)) else value
    return _pad(np.asarray(src), int(top), int(bottom), int(left), int(right), int(borderType) & 7, float(v))


def _axis_filter(img: np.ndarray, kernel: np.ndarray, axis: int, border: int) -> np.ndarray:
    k = np.asarray(kernel, np.float64).ravel()
    r = len(k) // 2
    pads = (r, len(k) - 1 - r)
    padded = _pad(img, *(pads if axis == 0 else (0, 0)), *(pads if axis == 1 else (0, 0)), border)
    out = np.zeros(img.shape, np.float32)
    n = img.shape[axis]
    for i, w in enumerate(k):
        if w:
            out += np.float32(w) * (padded[i:i + n] if axis == 0 else padded[:, i:i + n])
    return out


def _back(out: np.ndarray, like: np.ndarray, ddepth: int = -1) -> np.ndarray:
    if ddepth in (CV_32F, CV_64F) or (ddepth == -1 and like.dtype.kind == "f"):
        return out.astype(like.dtype if ddepth == -1 else (np.float32 if ddepth == CV_32F else np.float64), copy=False)
    return np.clip(np.rint(out), 0, 255 if like.dtype == np.uint8 else 65535).astype(like.dtype)


def sepFilter2D(src, ddepth, kernelX, kernelY, dst=None, anchor=None, delta=0, borderType=BORDER_REFLECT_101):
    img = np.asarray(src)
    out = _axis_filter(_axis_filter(img.astype(np.float32, copy=False), kernelX, 1, borderType & 7), kernelY, 0, borderType & 7) + np.float32(delta)
    return _back(out, img, ddepth)


def filter2D(src, ddepth, kernel, dst=None, anchor=None, delta=0, borderType=BORDER_REFLECT_101):
    img = np.asarray(src).astype(np.float32, copy=False)
    k = np.asarray(kernel, np.float32)
    kh, kw = k.shape
    ry, rx = kh // 2, kw // 2
    padded = _pad(img, ry, kh - 1 - ry, rx, kw - 1 - rx, borderType & 7)
    h, w = img.shape[:2]
    out = np.zeros(img.shape, np.float32)
    for y in range(kh):
        for x in range(kw):
            if k[y, x]:
                out += k[y, x] * padded[y:y + h, x:x + w]
    return _back(out + np.float32(delta), np.asarray(src), ddepth)


def getGaussianKernel(ksize: int, sigma: float) -> np.ndarray:
    if sigma <= 0:
        sigma = 0.3 * ((ksize - 1) * 0.5 - 1) + 0.8
    x = np.arange(ksize, dtype=np.float64) - (ksize - 1) / 2.0
    k = np.exp(-(x * x) / (2.0 * sigma * sigma))
    return (k / k.sum()).reshape(-1, 1)


def GaussianBlur(src, ksize, sigmaX, dst=None, sigmaY=0, borderType=BORDER_REFLECT_101):
    img = np.asarray(src)
    sx = float(sigmaX)
    sy = float(sigmaY) or sx
    kw, kh = (int(ksize[0]), int(ksize[1])) if ksize else (0, 0)
    scale = 4 if img.dtype.kind == "f" else 3
    kw = kw or (int(round(sx * scale * 2 + 1)) | 1)
    kh = kh or (int(round(sy * scale * 2 + 1)) | 1)
    return sepFilter2D(img, -1, getGaussianKernel(kw, sx), getGaussianKernel(kh, sy), borderType=borderType)


def Sobel(src, ddepth, dx, dy, dst=None, ksize=3, scale=1, delta=0, borderType=BORDER_REFLECT_101):
    deriv, smooth = np.array([-1.0, 0.0, 1.0]), np.array([1.0, 2.0, 1.0])
    if ksize == 1:
        smooth = np.array([1.0])
    kx = deriv if dx else smooth
    ky = deriv if dy else smooth
    out = sepFilter2D(np.asarray(src), CV_32F, kx * scale, ky, borderType=borderType) + np.float32(delta)
    return _back(out, np.asarray(src), ddepth)


def Laplacian(src, ddepth, dst=None, ksize=1, scale=1, delta=0, borderType=BORDER_REFLECT_101):
    k = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]], np.float32) * scale
    return filter2D(src, ddepth, k, delta=delta, borderType=borderType)


def _resample(img: np.ndarray, size: tuple[int, int], method: int) -> np.ndarray:
    pil = {INTER_NEAREST: Image.NEAREST, INTER_LINEAR: Image.BILINEAR, INTER_CUBIC: Image.BICUBIC, INTER_AREA: Image.BOX, INTER_LANCZOS4: Image.LANCZOS}.get(method, Image.BILINEAR)
    planes = img[..., None] if img.ndim == 2 else img
    mode = "L" if img.dtype == np.uint8 else "F"
    outs = []
    for c in range(planes.shape[2]):
        ch = planes[..., c] if mode == "L" else planes[..., c].astype(np.float32)
        outs.append(np.asarray(Image.fromarray(np.ascontiguousarray(ch), mode).resize(size, pil)))
    out = np.stack(outs, axis=2)
    out = out[..., 0] if img.ndim == 2 else out
    return out.astype(img.dtype, copy=False) if mode == "F" or img.dtype == np.uint8 else out


def resize(src, dsize, dst=None, fx=0, fy=0, interpolation=INTER_LINEAR):
    img = np.asarray(src)
    h, w = img.shape[:2]
    size = (int(dsize[0]), int(dsize[1])) if dsize and dsize[0] else (max(1, round(w * fx)), max(1, round(h * fy)))
    if size == (w, h):
        return img.copy()
    if img.dtype not in (np.uint8, np.float32, np.float64):
        return _resample(img.astype(np.float32), size, interpolation).astype(img.dtype)
    return _resample(img, size, interpolation)


def _border_coords(v: np.ndarray, n: int, border: int) -> np.ndarray:
    if border == BORDER_REPLICATE:
        return np.clip(v, 0, n - 1)
    if border == BORDER_WRAP:
        return np.mod(v, n)
    if n == 1:
        return np.zeros_like(v)
    if border == BORDER_REFLECT:
        p = np.mod(v, 2 * n)
        return np.where(p < n, p, 2 * n - 1 - p)
    p = np.mod(v, 2 * n - 2)
    return np.where(p < n, p, 2 * n - 2 - p)


def _sample(img: np.ndarray, x: np.ndarray, y: np.ndarray, interpolation: int, border: int, value: float) -> np.ndarray:
    h, w = img.shape[:2]
    src = img.astype(np.float32, copy=False)
    if interpolation == INTER_NEAREST:
        xi, yi = np.rint(x).astype(np.int64), np.rint(y).astype(np.int64)
        out = src[_border_coords(yi, h, border) if border != BORDER_CONSTANT else np.clip(yi, 0, h - 1), _border_coords(xi, w, border) if border != BORDER_CONSTANT else np.clip(xi, 0, w - 1)]
        if border == BORDER_CONSTANT:
            outside = (xi < 0) | (xi >= w) | (yi < 0) | (yi >= h)
            out[outside] = value
        return out
    x0 = np.floor(x).astype(np.int64)
    y0 = np.floor(y).astype(np.int64)
    fx = (x - x0).astype(np.float32)
    fy = (y - y0).astype(np.float32)
    if img.ndim == 3:
        fx, fy = fx[..., None], fy[..., None]
    total = None
    for dy, wy in ((0, 1 - fy), (1, fy)):
        for dx, wx in ((0, 1 - fx), (1, fx)):
            xx, yy = x0 + dx, y0 + dy
            if border == BORDER_CONSTANT:
                inside = (xx >= 0) & (xx < w) & (yy >= 0) & (yy < h)
                tap = src[np.clip(yy, 0, h - 1), np.clip(xx, 0, w - 1)]
                tap = np.where(inside[..., None] if img.ndim == 3 else inside, tap, np.float32(value))
            else:
                tap = src[_border_coords(yy, h, border), _border_coords(xx, w, border)]
            part = tap * (wx * wy)
            total = part if total is None else total + part
    return total


def remap(src, map1, map2, interpolation, dst=None, borderMode=BORDER_CONSTANT, borderValue=0):
    img = np.asarray(src)
    v = borderValue[0] if isinstance(borderValue, (tuple, list)) else borderValue
    out = _back(_sample(img, np.asarray(map1, np.float32), np.asarray(map2, np.float32), interpolation & 7, borderMode, float(v)), img)
    if dst is not None:
        dst[...] = out
        return dst
    return out


def invertAffineTransform(m):
    a = np.vstack([np.asarray(m, np.float64), [0.0, 0.0, 1.0]])
    return np.linalg.inv(a)[:2]


def warpAffine(src, M, dsize, dst=None, flags=INTER_LINEAR, borderMode=BORDER_CONSTANT, borderValue=0):
    m = np.asarray(M, np.float64)
    if not flags & WARP_INVERSE_MAP:
        m = invertAffineTransform(m)
    w, h = int(dsize[0]), int(dsize[1])
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float64)
    sx = (m[0, 0] * xs + m[0, 1] * ys + m[0, 2]).astype(np.float32)
    sy = (m[1, 0] * xs + m[1, 1] * ys + m[1, 2]).astype(np.float32)
    return remap(src, sx, sy, flags & 7, borderMode=borderMode, borderValue=borderValue)


def getStructuringElement(shape, ksize, anchor=None):
    kw, kh = int(ksize[0]), int(ksize[1])
    if shape == MORPH_RECT:
        return np.ones((kh, kw), np.uint8)
    if shape == MORPH_CROSS:
        out = np.zeros((kh, kw), np.uint8)
        out[kh // 2, :] = 1
        out[:, kw // 2] = 1
        return out
    out = np.zeros((kh, kw), np.uint8)
    r, c = kh // 2, kw // 2
    inv = 1.0 / (r * r) if r else 0.0
    for i in range(kh):
        dy = i - r
        if abs(dy) <= r:
            dx = int(round(c * np.sqrt(max(0.0, (r * r - dy * dy) * inv)))) if r else c
            out[i, max(c - dx, 0):min(c + dx + 1, kw)] = 1
    return out


def _morph(src, kernel, pick, iterations: int, border: int):
    img = np.asarray(src)
    k = np.asarray(kernel) if kernel is not None else np.ones((3, 3), np.uint8)
    kh, kw = k.shape
    ry, rx = kh // 2, kw // 2
    out = img
    for _ in range(max(1, int(iterations))):
        padded = _pad(out, ry, kh - 1 - ry, rx, kw - 1 - rx, border if border != BORDER_CONSTANT else BORDER_REPLICATE)
        h, w = out.shape[:2]
        acc = None
        for y in range(kh):
            for x in range(kw):
                if k[y, x]:
                    tap = padded[y:y + h, x:x + w]
                    acc = tap.copy() if acc is None else pick(acc, tap)
        out = acc if acc is not None else out
    return out


def erode(src, kernel, dst=None, anchor=None, iterations=1, borderType=BORDER_CONSTANT, borderValue=None):
    return _morph(src, kernel, np.minimum, iterations, borderType & 7)


def dilate(src, kernel, dst=None, anchor=None, iterations=1, borderType=BORDER_CONSTANT, borderValue=None):
    return _morph(src, kernel, np.maximum, iterations, borderType & 7)


def cvtColor(src, code, dst=None):
    img = np.asarray(src)
    if code == COLOR_RGB2BGR:
        return np.ascontiguousarray(img[..., ::-1])
    if code == COLOR_RGB2GRAY:
        out = img[..., 0] * 0.299 + img[..., 1] * 0.587 + img[..., 2] * 0.114
        return _back(out.astype(np.float32), img)
    _refuse("cvtColor")


def imencode(ext, img, params=None):
    arr = np.asarray(img)
    rgb = arr[..., ::-1] if arr.ndim == 3 and arr.shape[2] >= 3 else arr
    if arr.ndim == 3 and arr.shape[2] == 4:
        rgb = arr[..., [2, 1, 0, 3]]
    if rgb.dtype == np.uint16:
        rgb = (rgb >> 8).astype(np.uint8)
    p = list(params or [])
    opts = dict(zip(p[::2], p[1::2]))
    buf = io.BytesIO()
    pil = Image.fromarray(np.ascontiguousarray(rgb))
    if ext.lower() in (".jpg", ".jpeg"):
        pil.save(buf, "JPEG", quality=int(opts.get(IMWRITE_JPEG_QUALITY, 95)))
    else:
        pil.save(buf, "PNG", compress_level=int(opts.get(IMWRITE_PNG_COMPRESSION, 3)))
    return True, np.frombuffer(buf.getvalue(), np.uint8)


def imwrite(path, img, params=None):
    arr = np.asarray(img)
    if arr.ndim == 2 and arr.dtype == np.uint16:
        Image.fromarray(np.ascontiguousarray(arr), "I;16").save(str(path))
        return True
    ok, buf = imencode("." + str(path).rsplit(".", 1)[-1], arr, params)
    with open(path, "wb") as f:
        f.write(buf.tobytes())
    return ok


def imread(path, flags=1):
    try:
        with Image.open(path) as im:
            arr = np.asarray(im)
    except OSError:
        return None
    return np.ascontiguousarray(arr[..., ::-1]) if arr.ndim == 3 and arr.shape[2] in (3, 4) and flags != IMREAD_UNCHANGED else arr


def fillPoly(img, pts, color, lineType=8, shift=0, offset=None):
    h, w = img.shape[:2]
    canvas = Image.new("L", (w, h), 0)
    draw = ImageDraw.Draw(canvas)
    scale = float(1 << int(shift))
    for poly in pts:
        p = np.asarray(poly, np.float64).reshape(-1, 2) / scale
        if len(p) >= 3:
            draw.polygon([tuple(q) for q in p], fill=255)
    mask = np.asarray(canvas) > 0
    value = color[0] if isinstance(color, (tuple, list)) else color
    img[mask] = value
    return img


def phaseCorrelate(src1, src2, window=None):
    a = np.asarray(src1, np.float64)
    b = np.asarray(src2, np.float64)
    fa, fb = np.fft.fft2(a), np.fft.fft2(b)
    cross = fa * np.conj(fb)
    cross /= np.maximum(np.abs(cross), 1e-12)
    r = np.fft.ifft2(cross).real
    py, px = np.unravel_index(int(np.argmax(r)), r.shape)
    h, w = r.shape
    dy = py - h if py > h // 2 else py
    dx = px - w if px > w // 2 else px
    return (-float(dx), -float(dy)), float(r[py, px])
