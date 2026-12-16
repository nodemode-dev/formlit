"""The engine inside the Android app (contract C5): Chaquopy imports this module and calls start(), which serves the
same FastAPI app as the desktop engine on 127.0.0.1 in a background thread and returns its address and the window key.
The Kotlin shell opens the window with that key, as the desktop shell does.

What Android cannot carry (OpenCV, numba, rawpy, pillow-heif, imagecodecs, pikepdf, ONNX Runtime) is held by
app/core/android_guard.py, which answers each feature that needs one with a plain "Not available on Android". FFmpeg
and ffprobe ship in the APK's native library folder (lib<name>.so) and are reached through a bin folder of links on PATH."""

import importlib
import logging
import os
import socket
import threading
import time
from pathlib import Path

START_LIMIT = 120.0
PROGRAMS = ("ffmpeg", "ffprobe")
_HELD: dict = {}


def _free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as probe:
        probe.bind(("127.0.0.1", 0))
        return probe.getsockname()[1]


def _programs(home: Path, native: str) -> None:
    """Links bin/ffmpeg and bin/ffprobe to the copies in the native library folder, the only place Android lets an app
    run a program from, and puts bin first on PATH so the engine's ffmpeg calls find them by name."""
    if not native:
        return
    folder = home / "bin"
    folder.mkdir(parents=True, exist_ok=True)
    for program in PROGRAMS:
        real = Path(native) / f"lib{program}.so"
        link = folder / program
        if link.is_symlink() or link.exists():
            link.unlink()
        if real.is_file():
            link.symlink_to(real)
    os.environ["PATH"] = os.pathsep.join([str(folder), *[p for p in os.environ.get("PATH", "").split(os.pathsep) if p]])
    os.environ["LD_LIBRARY_PATH"] = native


def _environment(home: str, native: str, port: int) -> Path:
    root = Path(home)
    data = root / "formlit"
    resources = Path(importlib.import_module("formlit_res").__file__).resolve().parent
    os.environ["HOME"] = home
    os.environ["FORMLIT_PLATFORM"] = "android"
    os.environ["FORMLIT_DATA_DIR"] = str(data)
    os.environ["FORMLIT_DIST"] = str(resources / "frontend_dist")
    os.environ["FORMLIT_NOTICES"] = str(resources / "THIRD-PARTY-NOTICES.txt")
    os.environ["FORMLIT_SHARED"] = str(resources / "shared")
    os.environ["FORMLIT_PORT"] = str(port)
    os.environ["FORMLIT_WINDOW_KEY_STDOUT"] = "1"
    os.environ["FORMLIT_WORKERS"] = os.environ.get("FORMLIT_WORKERS") or "2"
    os.environ.setdefault("TMPDIR", str(root / "tmp"))
    for folder in (data, Path(os.environ["TMPDIR"])):
        folder.mkdir(parents=True, exist_ok=True)
    _programs(root, native)
    return data


def start(home: str, native: str = "", secret_key=None) -> str:
    """secret_key: the data key FormSecretKey.load unwrapped with the Android Keystore. It stays in this process; it is
    never put in os.environ or handed to another program."""
    if _HELD.get("address"):
        return _HELD["address"]
    if secret_key is None:
        raise RuntimeError("the app gave the engine no data key from the Android Keystore, so saved keys cannot be opened")
    port = _free_port()
    data = _environment(home, native, port)

    from app.core import android_guard, keys

    stood_in = android_guard.install_stubs()
    keys.start(android_key=bytes(secret_key))

    import uvicorn

    from app.core import window_key
    from app.main import app

    log = logging.getLogger("formlit")
    if stood_in:
        log.info("android: not carried, so their features say they are not available: %s", ", ".join(stood_in))
    server = uvicorn.Server(uvicorn.Config(app, host="127.0.0.1", port=port, loop="asyncio", http="h11", ws="none",
                                           lifespan="on", log_level="info", access_log=False, timeout_graceful_shutdown=2))
    failure: list = []

    def serve() -> None:
        try:
            server.run()
        except BaseException as error:
            failure.append(error)
            log.exception("the engine stopped on an error")

    thread = threading.Thread(target=serve, name="formlit-engine", daemon=True)
    thread.start()
    deadline = time.monotonic() + START_LIMIT
    while not server.started:
        if failure or not thread.is_alive():
            raise RuntimeError(f"the engine stopped before it served: {failure[0] if failure else 'no reason given'}")
        if time.monotonic() > deadline:
            raise RuntimeError(f"the engine did not start within {int(START_LIMIT)} seconds")
        time.sleep(0.05)
    log.info("android engine serving on 127.0.0.1:%s with data in %s", port, data)
    _HELD.update(server=server, thread=thread, address=f"http://127.0.0.1:{port}\n{window_key.KEY}")
    return _HELD["address"]


def wait() -> None:
    thread = _HELD.get("thread")
    if thread is not None:
        thread.join()
    _HELD.pop("address", None)


def stop() -> None:
    server = _HELD.get("server")
    if server is not None:
        server.should_exit = True
