import logging
import mimetypes
import os
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.staticfiles import StaticFiles
from starlette.middleware.gzip import DEFAULT_EXCLUDED_CONTENT_TYPES

from app import ffmpeg_fetch
from app.core import agent_key, android_guard, config, keys, window_key
from app.core.frame_guard import FrameGuard
from app.core.local_guard import LocalGuard
from app.core.window_key import WindowKeyGuard
from app.engine import claude_code
from app.routers import ROUTERS, startup, shutdown

mimetypes.add_type("text/javascript", ".js")
mimetypes.add_type("text/javascript", ".mjs")
mimetypes.add_type("text/css", ".css")
ffmpeg_fetch.start()


@asynccontextmanager
async def lifespan(_: FastAPI):
    if not config.is_android():
        keys.start()
    agent_key.issue(config.data_dir())
    window_key.restore(config.data_dir())
    window_key.announce(os.environ.get("FORMLIT_WINDOW_URL") or config.engine_url())
    await startup()
    yield
    await shutdown()
    agent_key.withdraw()


app = FastAPI(title=config.APP_NAME, version=config.VERSION, lifespan=lifespan)
app.add_middleware(WindowKeyGuard, tab_token=lambda headers: claude_code.is_inapp(headers.get("x-formlit-inapp", "")))
app.add_middleware(CORSMiddleware, allow_origins=config.cors_origins(), allow_methods=["*"], allow_headers=["*"])
app.add_middleware(LocalGuard, origins=config.cors_origins())
app.add_middleware(GZipMiddleware, minimum_size=4096, compresslevel=3,
                   exclude_content_types=DEFAULT_EXCLUDED_CONTENT_TYPES + ("application/octet-stream", "image/tiff", "application/pdf"))
_middleware_stack = app.build_middleware_stack
app.build_middleware_stack = lambda: FrameGuard(_middleware_stack())
for router in ROUTERS:
    app.include_router(router)


@app.exception_handler(Exception)
async def _unhandled(request: Request, exc: Exception) -> JSONResponse:
    refused = android_guard.refusal(exc)
    if refused:
        return JSONResponse({"ok": False, "error": refused}, status_code=501)
    logging.getLogger("formlit").exception("unhandled error on %s %s", request.method, request.url.path, exc_info=exc)
    return JSONResponse({"ok": False, "error": f"{type(exc).__name__}: {exc}"}, status_code=500)


_dist = config.dist_dir()
if _dist is not None:
    app.mount("/", StaticFiles(directory=str(_dist), html=True), name="frontend")
