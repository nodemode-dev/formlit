import asyncio
import importlib
import threading

from app.engine import catalog as catalog_mod
from app.engine import events

COMMAND_MODULES = [
    "app.engine.cmd_library",
    "app.engine.cmd_develop",
    "app.engine.presets",
    "app.engine.cmd_ai",
    "app.engine.cmd_search",
    "app.engine.cmd_style",
    "app.engine.cmd_retouch",
    "app.engine.cmd_sessions",
    "app.engine.cmd_output",
    "app.engine.agents",
    "app.engine.cmd_terminal",
    "app.engine.cmd_analyze",
    "app.engine.cmd_workflow",
    "app.engine.cmd_templates",
    "app.engine.cmd_captions",
    "app.engine.cmd_layers",
    "app.engine.cmd_color",
    "app.engine.cmd_chat",
    "app.engine.claude_code",
    "app.engine.agent_programs",
    "app.engine.cmd_extensions",
    "app.engine.cmd_demos",
    "app.engine.cmd_home",
    "app.engine.cmd_providers",
]


def load_commands() -> None:
    for name in COMMAND_MODULES:
        importlib.import_module(name)


def _warm() -> None:
    try:
        import logging

        import numba

        from app.develop import kernel
        kernel.warm()
        try:
            layer = numba.threading_layer()
        except ValueError:
            layer = "none yet"
        logging.getLogger("formlit").info("develop kernels ready, numba threading layer %s, %s threads", layer, numba.get_num_threads())
        events.publish("engine", state="kernel-ready")
    except Exception as exc:
        events.publish("engine", state="kernel-failed", error=str(exc))


def _restore_catalog() -> None:
    import os
    from pathlib import Path
    from app.core import prefs
    last = prefs.load().get("catalog")
    if not last or os.environ.get("FORMLIT_CATALOG"):
        return
    if Path(last).is_file():
        os.environ["FORMLIT_CATALOG"] = last
        return
    from app.services import drives
    v = drives.info(last)
    where = f"its drive {v['name']} is not connected" if not v["online"] else "it is not there any more"
    catalog_mod.notice = f"The last catalog, {last}, was not opened because {where}. formlit opened its own catalog; connect the drive and choose Open Catalog to go back."


def _open_catalog() -> None:
    """The engine always starts: a catalog that cannot be opened (a drive that went read-only, a damaged file)
    gives way to formlit's own catalog, and the window says so once."""
    import logging
    import os
    import sqlite3
    try:
        catalog_mod.get()
        return
    except (sqlite3.Error, OSError) as exc:
        failed = os.environ.pop("FORMLIT_CATALOG", "")
        logging.getLogger("formlit.boot").warning("catalog %s did not open: %s", failed, exc)
        from app.services import drives
        why = drives.explain(exc, failed) if isinstance(exc, OSError) else str(exc)
        catalog_mod.notice = f"The catalog {failed} could not be opened ({why}). formlit opened its own catalog instead."
    catalog_mod.get()


async def start() -> None:
    events.bind(asyncio.get_running_loop())
    load_commands()
    _restore_catalog()
    _open_catalog()
    from app.services import watch, xmpwrite
    watch.restart()
    xmpwrite.start()
    from app.core import config
    if not config.is_android():
        threading.Thread(target=_warm, name="formlit-kernel", daemon=True).start()


async def stop() -> None:
    from app.services import watch
    watch.stop()
    catalog_mod.get().close()
