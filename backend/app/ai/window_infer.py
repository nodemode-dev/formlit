"""ONNX sessions run by the window, for formlit for Android, where ONNX Runtime has no Python build (FormDepth's design).

Session has the part of onnxruntime.InferenceSession the AI code uses (get_inputs, get_providers, run). A run is a call:
the engine announces it as an `infer` event, the window claims it, reads each input from the engine, runs the model
file the engine keeps (downloaded and checked the same way as on a computer) with onnxruntime-web, and posts the
outputs back in the model's output order. The pictures, the pre- and post-processing and the catalog stay in the engine.
"""
import secrets
import threading
from dataclasses import dataclass, field

from app.engine import events

CLAIM_WAIT = 20.0
RUN_WAIT = 1800.0
DTYPES = {"float32": "float32", "int64": "int64", "int32": "int32", "uint8": "uint8", "bool": "bool"}
NO_WINDOW = ("Not available without the window: on Android formlit runs its AI models in its window, and no formlit window "
             "answered. Open formlit on this device, keep it in front, and try again.")
LATE = "The window did not finish the model in {0} minutes."
FAILED = "The window could not run {0}: {1}"
NO_REASON = "no reason given"
NOT_DTYPE = "The window runs float32, int64, int32, uint8 and bool inputs, not {0}."
BAD_OUTPUT = "The outputs the window sent do not match their types and shapes."
_lock = threading.Lock()
_calls: dict = {}


class InferError(RuntimeError):
    pass


@dataclass
class Call:
    id: str
    file: str
    names: list
    feeds: list
    data: list
    claimed: threading.Event = field(default_factory=threading.Event)
    done: threading.Event = field(default_factory=threading.Event)
    outputs: list = field(default_factory=list)
    provider: str = ""
    error: str = ""


@dataclass
class _Input:
    name: str


def find(call_id: str) -> Call | None:
    with _lock:
        return _calls.get(call_id)


def claim(call_id: str) -> dict | None:
    call = find(call_id)
    if call is None or call.claimed.is_set():
        return None
    call.claimed.set()
    return {"id": call.id, "file": call.file, "data": call.data,
            "inputs": [{"name": n, "dtype": str(f.dtype), "dims": list(f.shape)} for n, f in zip(call.names, call.feeds)]}


def answer(call_id: str, outputs: list, provider: str) -> bool:
    call = find(call_id)
    if call is None or call.done.is_set():
        return False
    call.outputs, call.provider = outputs, provider
    call.done.set()
    return True


def fail(call_id: str, message: str) -> bool:
    call = find(call_id)
    if call is None or call.done.is_set():
        return False
    call.error = message[:600] or NO_REASON
    call.done.set()
    return True


class Session:
    def __init__(self, file: str) -> None:
        from app.ai import models

        self.file = file
        self.data = [f for f in (file + "_data", file + ".data") if models.path(f).is_file()]
        self.provider = "onnxruntime-web"

    def get_inputs(self) -> list:
        return [_Input("")]

    def get_providers(self) -> list:
        return [self.provider]

    def run(self, _names, feeds: dict) -> list:
        import numpy as np

        names = list(feeds)
        arrays = [np.ascontiguousarray(feeds[n]) for n in names]
        for a in arrays:
            if str(a.dtype) not in DTYPES:
                raise InferError(NOT_DTYPE.format(a.dtype))
        call = Call("i" + secrets.token_hex(8), self.file, names, arrays, self.data)
        with _lock:
            _calls[call.id] = call
        try:
            events.publish("infer", id=call.id, file=call.file)
            if not call.claimed.wait(CLAIM_WAIT):
                raise InferError(NO_WINDOW)
            if not call.done.wait(RUN_WAIT):
                raise InferError(LATE.format(int(RUN_WAIT / 60)))
            if call.error:
                raise InferError(FAILED.format(self.file, call.error))
            self.provider = f"onnxruntime-web, {call.provider or 'wasm'}"
            return call.outputs
        finally:
            with _lock:
                _calls.pop(call.id, None)


def decode(body: bytes, meta: list) -> list:
    import numpy as np

    outputs, at = [], 0
    for m in meta:
        kind = DTYPES.get(str(m.get("dtype")))
        dims = [int(d) for d in m.get("dims") or []]
        if kind is None or any(d < 0 for d in dims):
            raise InferError(BAD_OUTPUT)
        count = int(np.prod(dims)) if dims else 1
        size = count * np.dtype(kind).itemsize
        if at + size > len(body):
            raise InferError(BAD_OUTPUT)
        outputs.append(np.frombuffer(body, dtype=kind, count=count, offset=at).reshape(dims).copy())
        at += size
    if at != len(body):
        raise InferError(BAD_OUTPUT)
    return outputs
