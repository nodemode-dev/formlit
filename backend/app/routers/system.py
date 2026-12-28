import importlib.util
import os
import platform
import shutil

from fastapi import APIRouter, HTTPException, Request
from fastapi.responses import PlainTextResponse

from app.core import android_guard, config, prefs, signed_urls, window_key
from app.engine import events

router = APIRouter(prefix="/api", tags=["system"])


def _another_catalog(kind: str, _: dict) -> None:
    if kind == "catalog.changed":
        signed_urls.renew()


events.listen(_another_catalog)


def _has(module: str) -> bool:
    try:
        return importlib.util.find_spec(module) is not None
    except (ImportError, ValueError):
        return False


@router.get("/health")
def health() -> dict:
    return {"ok": True, "app": config.APP_NAME, "version": config.VERSION}


@router.get("/version")
def version() -> dict:
    return {"app": config.APP_NAME, "version": config.VERSION, "desktop": config.is_desktop()}


@router.get("/capabilities")
def capabilities() -> dict:
    return {
        "version": config.VERSION,
        "platform": platform.system().lower(),
        "desktop": config.is_desktop(),
        "raw": _has("rawpy"),
        "heic": _has("pillow_heif"),
        "onnx": _has("onnxruntime") or config.is_android(),
        "pdf": _has("reportlab"),
        "ffmpeg": shutil.which("ffmpeg") is not None,
        "workers": config.workers(),
        "dataDir": str(config.data_dir()),
        "catalog": str(config.catalog_path()),
        "modelsDir": str(config.models_dir()),
        "modelsChosen": str(prefs.load().get("modelsFolder") or ""),
        "home": os.path.expanduser("~"),
        "android": [*android_guard.slower(), *android_guard.missing()] if config.is_android() else [],
    }


NOTICES_CAP = 16 * 1024 * 1024


@router.get("/notices", response_class=PlainTextResponse)
def notices() -> str:
    try:
        with open(config.notices_path(), encoding="utf-8") as handle:
            text = handle.read(NOTICES_CAP + 1)
    except OSError:
        raise HTTPException(404, "The third-party notices are not in this build")
    if len(text) > NOTICES_CAP:
        raise HTTPException(500, "The third-party notices file is larger than expected")
    return text


@router.post("/window/key")
async def claim_window_key(request: Request) -> dict:
    if window_key.stdout_mode():
        raise HTTPException(404, "Not Found")
    if not window_key.STATE["claimed"] and not window_key.claim_printable():
        raise HTTPException(404, window_key.CLAIM_CLOSED)
    try:
        body = await request.json()
    except ValueError:
        body = {}
    code = body.get("code") if isinstance(body, dict) else None
    key = window_key.claim(code)
    if key is None:
        if window_key.STATE["claimed"] and window_key.code_ok(code):
            raise HTTPException(409, "Another window already holds this engine's window key; use that window, or restart formlit")
        raise HTTPException(403, window_key.CLAIM_CLOSED)
    return {"key": key}


@router.post("/window/signing-key")
def window_signing_key(request: Request) -> dict:
    window_key.require(request)
    return {"key": signed_urls.signing_key()}


@router.post("/window/ticket")
def window_ticket(request: Request) -> dict:
    window_key.require(request)
    return {"ticket": window_key.ticket()}


@router.get("/window/state")
def window_state() -> dict:
    return {"secondClaim": window_key.STATE["secondClaim"]}
