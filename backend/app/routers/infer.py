import json

from fastapi import APIRouter, Body, HTTPException, Request
from fastapi.responses import FileResponse, Response

from app.ai import models, window_infer
from app.core import config

router = APIRouter(prefix="/api", tags=["infer"])
MAX_OUTPUT = 512 * 1024 * 1024


def _android() -> None:
    if not config.is_android():
        raise HTTPException(status_code=404, detail="The window runs models only in formlit for Android.")


@router.get("/ai/file")
def model_file(file: str):
    _android()
    root = models.path("").resolve()
    target = models.path(file).resolve()
    if not target.is_relative_to(root) or not target.is_file() or target.suffix not in (".onnx", ".data", ".onnx_data"):
        raise HTTPException(status_code=404, detail="That model file is not installed; install the model in Preferences first.")
    return FileResponse(target, media_type="application/octet-stream", headers={"Cache-Control": "no-store"})


@router.post("/infer/{call_id}/claim")
def claim(call_id: str) -> dict:
    _android()
    made = window_infer.claim(call_id)
    if made is None:
        raise HTTPException(status_code=409, detail="This run is gone or another window has it.")
    return made


@router.get("/infer/{call_id}/input/{index}")
def feed(call_id: str, index: int):
    _android()
    call = window_infer.find(call_id)
    if call is None or not call.claimed.is_set() or not 0 <= index < len(call.feeds):
        raise HTTPException(status_code=404, detail="No such input.")
    return Response(call.feeds[index].tobytes(), media_type="application/octet-stream", headers={"Cache-Control": "no-store"})


@router.post("/infer/{call_id}/result")
async def result(call_id: str, request: Request) -> dict:
    _android()
    try:
        meta = json.loads(request.headers.get("x-formlit-outputs") or "[]")
    except ValueError:
        meta = None
    if not isinstance(meta, list) or not meta:
        raise HTTPException(status_code=422, detail="Name the outputs in X-Formlit-Outputs.")
    body = await request.body()
    if len(body) > MAX_OUTPUT:
        raise HTTPException(status_code=413, detail="The outputs are larger than formlit takes.")
    try:
        outputs = window_infer.decode(body, meta)
    except window_infer.InferError as exc:
        window_infer.fail(call_id, str(exc))
        raise HTTPException(status_code=422, detail=str(exc)) from None
    if not window_infer.answer(call_id, outputs, (request.headers.get("x-formlit-provider") or "wasm")[:20]):
        raise HTTPException(status_code=409, detail="This run is gone.")
    return {"ok": True}


@router.post("/infer/{call_id}/error")
def error(call_id: str, body: dict = Body(...)) -> dict:
    _android()
    window_infer.fail(call_id, str(body.get("message") or ""))
    return {"ok": True}
