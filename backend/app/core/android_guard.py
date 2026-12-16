"""What the Android engine cannot carry (contract C5, group B).

Chaquopy publishes numpy, Pillow, cryptography, bcrypt and PyNaCl for Python 3.13 on arm64-v8a, the pure Python
packages install as they are, and setup/android_wheels.py builds pydantic-core. OpenCV, numba, rawpy, pillow-heif,
imagecodecs, pikepdf and ONNX Runtime have no Android build for this Python, so the app does not carry them.

Developing photos is formlit's core, so it is ported rather than turned off: `cv2` is app/core/cv2_lite.py (the OpenCV
calls the pipeline makes, in numpy and Pillow) and numba's decorators leave functions as Python. What is left over and
every other missing package is a stand-in that lets imports finish and answers any use with ModuleNotFoundError naming
the package; the engine turns that into a plain "Not available on Android" sentence (501) through refusal().
available() answers from what is really installed, never from a stand-in.
"""

import importlib.util
import sys
from types import ModuleType

from app.core import config

FEATURES: dict[str, str] = {
    "cv2": "finding a healing source automatically, Auto Mask edge snapping of brush strokes, the merges (HDR, panorama, focus stacking) and the AI tools that need OpenCV's own routines (faces, Remove)",
    "rawpy": "camera raw files",
    "pillow_heif": "HEIC and HEIF photos",
    "imagecodecs": "JPEG XL, AVIF and compressed TIFF files",
    "pikepdf": "PDF/X output",
    "ptyprocess": "the terminal and the agent tabs (agents run in Termux on Android)",
}
NAMES = {"cv2": "OpenCV", "pillow_heif": "pillow-heif", "onnxruntime": "ONNX Runtime"}
MESSAGE = "Not available on Android: {what}. It needs {package}, which has no Android build."
_REAL: dict[str, bool] = {}


def available(name: str) -> bool:
    if name in _REAL:
        return _REAL[name]
    try:
        return importlib.util.find_spec(name) is not None
    except (ImportError, ValueError):
        return False


def message(name: str) -> str:
    return MESSAGE.format(what=FEATURES.get(name, "this feature"), package=NAMES.get(name, name))


def missing() -> list[dict]:
    return [{"package": name, "feature": what, "message": message(name)} for name, what in FEATURES.items() if not available(name)]


class _Refused:
    """What `from <missing> import Name` gives: anything done with it raises the package's ModuleNotFoundError."""

    def __init__(self, package: str) -> None:
        self._package = package

    def _refuse(self, *_args, **_kwargs):
        raise ModuleNotFoundError(message(self._package), name=self._package)

    __call__ = _refuse

    def __getattr__(self, attr: str):
        if attr.startswith("__"):
            raise AttributeError(attr)
        self._refuse()


class _Missing(ModuleType):
    def __getattr__(self, attr: str):
        if attr.startswith("__"):
            raise AttributeError(attr)
        if attr.isupper():
            return 0
        return _Refused(self.__name__)


class _PlainNumba(ModuleType):
    """numba's decorators leave the function as Python, so the helpers of lens correction, masks and retouching run,
    slowly; the develop finish itself uses its numpy reference (kernel.best_finish), since the kernels are never warmed."""
    prange = range

    def njit(self, *args, **kwargs):
        if len(args) == 1 and callable(args[0]) and not kwargs:
            return args[0]
        return lambda fn: fn

    jit = njit

    @staticmethod
    def get_num_threads() -> int:
        return 1

    def __getattr__(self, attr: str):
        if attr.startswith("__"):
            raise AttributeError(attr)
        return _Refused("numba")


SLOWER: dict[str, str] = {
    "cv2": "On Android, formlit develops photos with its own numpy and Pillow versions of the OpenCV steps it uses, so renders take longer than on a computer.",
    "numba": "On Android, the develop pipeline runs as numpy instead of compiled numba code, so renders take longer than on a computer.",
    "onnxruntime": "On Android, formlit runs its AI models in its window with onnxruntime-web, on the GPU where the WebView offers WebGPU and otherwise on the CPU.",
}


def slower() -> list[dict]:
    return [{"package": name, "message": text} for name, text in SLOWER.items() if not available(name)] if config.is_android() else []


def install_stubs() -> list[str]:
    """Android only: a stand-in for every package in FEATURES or SLOWER that is not installed. Returns their names."""
    if not config.is_android():
        return []
    placed = []
    for name in [*FEATURES, "numba", "onnxruntime"]:
        real = available(name)
        _REAL[name] = real
        if real or name in sys.modules:
            continue
        if name == "cv2":
            from app.core import cv2_lite
            sys.modules[name] = cv2_lite
        else:
            sys.modules[name] = (_PlainNumba if name == "numba" else _Missing)(name)
        placed.append(name)
    return placed


def refusal(exc: BaseException | None) -> str | None:
    """The plain sentence for an error that comes from a package Android does not carry, looking through its causes."""
    seen = 0
    while exc is not None and seen < 8:
        if isinstance(exc, ModuleNotFoundError) and (exc.name or "").split(".")[0] in (*FEATURES, *SLOWER) and config.is_android():
            return message((exc.name or "").split(".")[0])
        exc = exc.__cause__ or exc.__context__
        seen += 1
    return None
