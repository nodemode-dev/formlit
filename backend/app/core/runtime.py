import json
import logging
import os
from logging.handlers import RotatingFileHandler
from pathlib import Path

from app.core import startup

LOG_NAME = "formlit-engine.log"
LOG_FOLDER = "Logs"
LOG_BYTES = 1_048_576
LOG_KEEP = 3
HANDLER = "formlit-file"
LOGGERS = ("formlit", "uvicorn", "uvicorn.error", "uvicorn.access")
FORMAT = "%(asctime)s %(levelname)s %(name)s %(message)s"

AlreadyRunning = startup.Busy


def start_logging(data: Path) -> Path:
    folder = data / LOG_FOLDER
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / LOG_NAME
    for held in logging.getLogger("formlit").handlers:
        if held.get_name() == HANDLER and getattr(held, "baseFilename", "") == os.path.abspath(path):
            for name in LOGGERS:
                if held not in logging.getLogger(name).handlers:
                    logging.getLogger(name).addHandler(held)
            return path
    stop_logging()
    handler = RotatingFileHandler(path, maxBytes=LOG_BYTES, backupCount=LOG_KEEP, encoding="utf-8")
    handler.setFormatter(logging.Formatter(FORMAT))
    handler.set_name(HANDLER)
    for name in LOGGERS:
        logger = logging.getLogger(name)
        logger.addHandler(handler)
        if name == "formlit":
            logger.setLevel(logging.INFO)
    logging.getLogger("formlit").info("engine started, pid %s, data folder %s", os.getpid(), data)
    return path


CRASH_NAME = "formlit-engine-crash.log"
CRASH_BYTES = 1_048_576
_crash_file: list = []


def keep_crashes(folder: Path) -> Path | None:
    """A native crash (an abort in a compiled library, a segmentation fault) ends the engine before Python can log
    anything, so the engine log just stops. faulthandler writes every thread's Python stack to this file when that
    happens, which says what the engine was doing."""
    import faulthandler
    import time

    path = folder / CRASH_NAME
    try:
        mode = "w" if path.is_file() and path.stat().st_size > CRASH_BYTES else "a"
        handle = open(path, mode, encoding="utf-8", buffering=1)
        handle.write(f"\n== engine pid {os.getpid()} started {time.strftime('%Y-%m-%d %H:%M:%S')}; a stack below this line is a crash\n")
        faulthandler.enable(file=handle, all_threads=True)
    except (OSError, RuntimeError, ValueError):
        return None
    _crash_file.append(handle)
    return path


def stop_logging() -> None:
    for name in LOGGERS:
        logger = logging.getLogger(name)
        for handler in list(logger.handlers):
            if handler.get_name() == HANDLER:
                logger.removeHandler(handler)
                handler.close()


def claim(data: Path) -> Path:
    lock, replaced = startup.claim(data, startup.shell_pid())
    if replaced:
        logging.getLogger("formlit").warning("an engine left running without its app was stopped (process %s)", replaced)
    return lock


def note_port(data: Path, port: int) -> None:
    path = data / startup.LOCK_NAME
    try:
        record = json.loads(path.read_text(encoding="utf-8"))
        if int(record.get("pid", 0)) != os.getpid():
            return
        fresh = path.with_name(f"{startup.LOCK_NAME}.{os.getpid()}")
        fresh.write_text(json.dumps({**record, "port": int(port)}), encoding="utf-8")
        os.replace(fresh, path)
    except (OSError, ValueError, AttributeError, TypeError):
        return


def release(data: Path) -> None:
    path = data / startup.LOCK_NAME
    try:
        if int(json.loads(path.read_text(encoding="utf-8")).get("pid", 0)) == os.getpid():
            path.unlink()
    except (OSError, ValueError, AttributeError, TypeError):
        pass
