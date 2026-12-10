import hashlib
import hmac
import json
import os
import secrets
import stat
import sys
import time
from collections.abc import Callable
from pathlib import Path

from fastapi import HTTPException, Request

from app.core import signed_urls

HEADER = "x-formlit-window-key"
STDOUT_ENV = "FORMLIT_WINDOW_KEY_STDOUT"
CLAIM_ENV = "FORMLIT_WINDOW_CLAIM_CODE"
CLAIM_PRINT_ENV = "FORMLIT_WINDOW_CLAIM_PRINT"
LINE = "formlit-window-key: "
CLAIM_LINE = "formlit window: open "
REFUSED = "Only the formlit window can do this"
AGENT_REFUSED = ("formlit's MCP server needs its agent key. Connect through formlit's stdio bridge (./formlit mcp), which reads the key "
                 "formlit writes to its data folder at start, or run ./formlit agents install.")
NO_ORIGIN = "formlit refuses a change that does not say which page sent it (no Origin header)"
CLAIM_CLOSED ="This engine hands its window key only to the window it opened. Open formlit (the app, or the address ./formlit printed in its terminal)."
TICKET_LIFE = 30.0
READS = ("GET", "HEAD")
OPEN = ("/api/window/key", "/api/health", "/api/version")
EXTENSION_FILES = "/api/extensions/files/"
AGENT_PATHS = ("/mcp",)
AGENT_READS = ("/api/commands",)
GUARDED = ("/api/",)
CALLER = "formlit_caller"


def _digest(value: str) -> bytes:
    return hashlib.sha256(value.encode("utf-8")).digest()


KEY = secrets.token_urlsafe(32)
_CLAIM_GIVEN = os.environ.pop(CLAIM_ENV, "").strip()
CLAIM_CODE = _CLAIM_GIVEN or secrets.token_urlsafe(18)
_CLAIM_DIGEST = _digest(CLAIM_CODE)
STATE = {"claimed": False, "secondClaim": False}
_DIGESTS: dict[str, bytes] = {"key": _digest(KEY)}
SESSION_FILE = "window-session.json"
_SESSION: dict[str, Path | None] = {"path": None}
TICKETS: dict[str, float] = {}


def stdout_mode() -> bool:
    return os.environ.get(STDOUT_ENV) == "1"


def _same(given, digest: bytes) -> bool:
    return isinstance(given, str) and bool(given) and hmac.compare_digest(_digest(given), digest)


def valid(value) -> bool:
    return _same(value, _DIGESTS["key"])


def _save() -> None:
    target = _SESSION["path"]
    if target is None or not STATE["claimed"]:
        return
    if not _CLAIM_GIVEN:
        return
    key = _DIGESTS["key"].hex()
    record = {"key": key, "mac": _record_mac(key)}
    temp = target.with_name(f".{SESSION_FILE}.{secrets.token_hex(6)}")
    try:
        fd = os.open(temp, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(record, handle)
        os.replace(temp, target)
    except OSError:
        temp.unlink(missing_ok=True)


def _record_mac(key_hex: str) -> str:
    return hmac.new(_CLAIM_GIVEN.encode("utf-8"), f"formlit-window-session\n{key_hex}".encode("ascii"), hashlib.sha256).hexdigest()


def _read_record(target: Path) -> dict | None:
    st = os.lstat(target)
    if not stat.S_ISREG(st.st_mode) or st.st_uid != os.getuid() or stat.S_IMODE(st.st_mode) != 0o600 or st.st_nlink != 1:
        return None
    fd = os.open(target, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    with os.fdopen(fd, "r", encoding="utf-8") as handle:
        opened = os.fstat(handle.fileno())
        if (opened.st_dev, opened.st_ino) != (st.st_dev, st.st_ino):
            return None
        record = json.loads(handle.read(4096))
    return record if isinstance(record, dict) else None


def restore(data: Path) -> bool:
    if not _CLAIM_GIVEN or stdout_mode():
        return False
    target = Path(data) / SESSION_FILE
    _SESSION["path"] = target
    try:
        record = _read_record(target)
        if record is None:
            return False
        key, mac = str(record["key"]), str(record["mac"])
        if not (mac.isascii() and hmac.compare_digest(mac.encode("ascii"), _record_mac(key).encode("ascii"))):
            target.unlink(missing_ok=True)
            return False
        _DIGESTS.update(key=bytes.fromhex(key))
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return False
    STATE["claimed"] = True
    return True


def require(request: Request) -> None:
    if not valid(request.headers.get(HEADER)):
        raise HTTPException(403, REFUSED)


def claim_printable() -> bool:
    if stdout_mode():
        return False
    if os.environ.get(CLAIM_PRINT_ENV) == "1" or _CLAIM_GIVEN:
        return True
    try:
        return sys.stderr.isatty()
    except (AttributeError, ValueError):
        return False


def claim_line(base: str) -> str:
    return f"{CLAIM_LINE}{base}/#claim={CLAIM_CODE}"


def announce(base: str) -> bool:
    if _CLAIM_GIVEN or not claim_printable():
        return False
    print(claim_line(base), file=sys.stderr, flush=True)
    return True


def code_ok(code) -> bool:
    return isinstance(code, str) and bool(code) and hmac.compare_digest(_digest(code), _CLAIM_DIGEST)


def claim(code=None) -> str | None:
    if not code_ok(code):
        return None
    if STATE["claimed"]:
        STATE["secondClaim"] = True
        return None
    STATE["claimed"] = True
    _save()
    return KEY


def ticket() -> str:
    now = time.monotonic()
    for old in [t for t, at in TICKETS.items() if now - at > TICKET_LIFE]:
        TICKETS.pop(old, None)
    value = secrets.token_urlsafe(24)
    TICKETS[value] = now
    return value


def spend(value) -> bool:
    if not isinstance(value, str) or not value:
        return False
    at = TICKETS.pop(value, None)
    return at is not None and time.monotonic() - at <= TICKET_LIFE


def _headers(scope) -> dict[str, str]:
    return {k.decode("latin-1").lower(): v.decode("latin-1") for k, v in scope.get("headers", [])}


def bearer(headers: dict[str, str]) -> str | None:
    scheme, _, value = headers.get("authorization", "").partition(" ")
    return value.strip() if scheme.lower() == "bearer" and value.strip() else None


def _under(path: str, prefixes: tuple[str, ...]) -> bool:
    return any(path == p or path.startswith(p + "/") for p in prefixes)


def normalised(path: str) -> str | None:
    parts = path.split("/")
    if ".." in parts:
        return None
    kept = [p for p in parts if p not in ("", ".")]
    return "/" + "/".join(kept) + ("/" if path.endswith("/") and kept else "")


def is_agent_path(path: str) -> bool:
    return _under(path, AGENT_PATHS)


class WindowKeyGuard:
    def __init__(self, app, tab_token: Callable[[dict[str, str]], bool] | None = None) -> None:
        self.app = app
        self.tab_token = tab_token

    def caller(self, scope, path: str) -> str | None:
        from app.core import agent_key

        headers = _headers(scope)
        method = scope.get("method")
        if valid(headers.get(HEADER)):
            return "window"
        if is_agent_path(path):
            if agent_key.valid(bearer(headers)):
                return "agent"
            if self.tab_token is not None and self.tab_token(headers):
                return "tab"
            return None
        if method in READS and signed_urls.valid(str(scope.get("path", "")), scope.get("query_string", b"")):
            return "window"
        if method in READS and _under(path, AGENT_READS) and agent_key.valid(bearer(headers)):
            return "agent"
        return None

    async def __call__(self, scope, receive, send) -> None:
        if scope["type"] != "http":
            await self.app(scope, receive, send)
            return
        method = scope.get("method")
        path = normalised(str(scope.get("path", "")))
        if path is None:
            await self._refuse(send, REFUSED)
            return
        if method not in READS and method != "OPTIONS" and path.startswith(GUARDED) and path not in OPEN and not _headers(scope).get("origin"):
            await self._refuse(send, NO_ORIGIN)
            return
        if method == "OPTIONS" or path in OPEN or (method in READS and path.startswith(EXTENSION_FILES)):
            await self.app(scope, receive, send)
            return
        if not is_agent_path(path) and not path.startswith(GUARDED):
            await self.app(scope, receive, send)
            return
        who = self.caller(scope, path)
        if who is not None:
            await self.app({**scope, CALLER: who}, receive, send)
            return
        await self._refuse(send, AGENT_REFUSED if is_agent_path(path) else REFUSED)

    async def _refuse(self, send, detail: str) -> None:
        body = json.dumps({"detail": detail}).encode("utf-8")
        await send({"type": "http.response.start", "status": 403, "headers": [(b"content-type", b"application/json"), (b"content-length", str(len(body)).encode())]})
        await send({"type": "http.response.body", "body": body})
