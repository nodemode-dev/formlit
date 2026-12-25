import base64
import hashlib
import hmac
import json
import logging
import re
import secrets
import time
from urllib.parse import parse_qs, parse_qsl, quote

EXPIRES = "flx"
SIGNATURE = "fls"
STEP_SECONDS = 900
LONGEST = 1860
SIGNED_READS = (
    re.compile(r"/api/photos/\d+/(thumb|preview|full|original|source)"),
    re.compile(r"/api/photos/\d+/masks/[^/]+\.png"),
    re.compile(r"/api/files/thumb"),
    re.compile(r"/api/faces/\d+\.jpg"),
    re.compile(r"/api/events"),
    re.compile(r"/api/output/(fs/.+|audio|file)"),
)
SIGNING_KEY = secrets.token_bytes(32)


def canonical_query(query: str) -> str:
    pairs = sorted([k, v] for k, v in parse_qsl(query, keep_blank_values=True) if k not in (EXPIRES, SIGNATURE))
    return json.dumps(pairs, ensure_ascii=False, separators=(",", ":"))


def sign(path: str, expires: int, query: str = "") -> str:
    message = f"{int(expires)}\n{path}\n{canonical_query(query)}".encode("utf-8")
    digest = hmac.new(SIGNING_KEY, message, hashlib.sha256).digest()
    return base64.urlsafe_b64encode(digest).decode("ascii").rstrip("=")


def signing_key() -> str:
    return base64.urlsafe_b64encode(SIGNING_KEY).decode("ascii").rstrip("=")


def renew() -> None:
    global SIGNING_KEY
    SIGNING_KEY = secrets.token_bytes(32)


def signed(path: str, query: str = "") -> str:
    expires = (int(time.time()) // STEP_SECONDS + 2) * STEP_SECONDS
    joined = f"{query}&" if query else ""
    return f"{quote(path)}?{joined}{EXPIRES}={expires}&{SIGNATURE}={sign(path, expires, query)}"


def valid(path: str, raw_query: bytes) -> bool:
    if not any(rule.fullmatch(path) for rule in SIGNED_READS):
        return False
    raw = raw_query.decode("latin-1")
    query = parse_qs(raw)
    try:
        expires = int((query.get(EXPIRES) or [""])[-1])
    except ValueError:
        return False
    given = (query.get(SIGNATURE) or [""])[-1]
    now = time.time()
    if not (now <= expires <= now + LONGEST) or not given or not given.isascii():
        return False
    return hmac.compare_digest(sign(path, expires, raw).encode("ascii"), given.encode("ascii"))


class HideSignatures(logging.Filter):
    PATTERN = re.compile(rf"([?&]{SIGNATURE}=)[^&\s]*")

    def filter(self, record: logging.LogRecord) -> bool:
        if isinstance(record.args, tuple):
            record.args = tuple(self.PATTERN.sub(r"\1-", a) if isinstance(a, str) else a for a in record.args)
        return True


logging.getLogger("uvicorn.access").addFilter(HideSignatures())
