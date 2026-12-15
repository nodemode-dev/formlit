"""What the Android engine cannot carry (contract C5, group B).

Chaquopy publishes numpy, Pillow, cryptography, bcrypt and PyNaCl for Python 3.13 on arm64-v8a, the pure Python
packages install as they are, and setup/android_wheels.py builds pydantic-core. OpenCV, numba, rawpy, pillow-heif,
imagecodecs, pikepdf and ONNX Runtime have no Android build for this Python, so the app does not carry them.

formlit imports several of them at the top of its modules, so on Android each missing one is put in sys.modules as a
stand-in that lets the import finish and answers any use with ModuleNotFoundError naming the package; numba's
decorators wrap a function in one that does the same when it is called. The engine turns that error into a plain
"Not available on Android" sentence (501) through refusal(). available() answers from what is really installed,
never from a stand-in.
"""

import importlib.util
import sys
from types import ModuleType

from app.core import config

FEATURES: dict[str, str] = {
    "cv2": "developing photos, previews from raw development, masks, retouching, merges and exports that resize or convert",
    "numba": "the compiled develop pipeline",
    "rawpy": "camera raw files",
    "pillow_heif": "HEIC and HEIF photos",
    "imagecodecs": "JPEG XL, AVIF and compressed TIFF files",
    "pikepdf": "PDF/X output",
    "onnxruntime": "the AI models (masks, Remove, Super Resolution, depth, faces, culling)",
    "ptyprocess": "the terminal and the agent tabs (agents run in Termux on Android)",
}
NAMES = {"cv2": "OpenCV", "pillow_heif": "pillow-heif", "onnxruntime": "ONNX Runtime"}
MESSAGE = "Not available on Android: {what} need {package}, which has no Android build."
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


class _NoNumba(_Missing):
    prange = range

    @staticmethod
    def _wrap(fn):
        def refused(*_args, **_kwargs):
            raise ModuleNotFoundError(message("numba"), name="numba")
        refused.__name__ = getattr(fn, "__name__", "refused")
        refused.__wrapped__ = fn
        return refused

    def njit(self, *args, **kwargs):
        if len(args) == 1 and callable(args[0]) and not kwargs:
            return self._wrap(args[0])
        return self._wrap

    jit = njit


def install_stubs() -> list[str]:
    """Android only: a stand-in for every package in FEATURES that is not installed. Returns their names."""
    if not config.is_android():
        return []
    placed = []
    for name in FEATURES:
        real = available(name)
        _REAL[name] = real
        if real or name in sys.modules:
            continue
        sys.modules[name] = (_NoNumba if name == "numba" else _Missing)(name)
        placed.append(name)
    return placed


def refusal(exc: BaseException | None) -> str | None:
    """The plain sentence for an error that comes from a package Android does not carry, looking through its causes."""
    seen = 0
    while exc is not None and seen < 8:
        if isinstance(exc, ModuleNotFoundError) and (exc.name or "").split(".")[0] in FEATURES and config.is_android():
            return message((exc.name or "").split(".")[0])
        exc = exc.__cause__ or exc.__context__
        seen += 1
    return None
