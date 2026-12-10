import asyncio
import itertools
import json
import hashlib
import re
import threading
import time
import unicodedata

from app.core import prefs
from app.engine import events
from app.engine.commands import CommandError, command

WAIT_SECONDS = 90
POLL_SECONDS = 0.25
MAX_SEEN = 40
MAX_WAITING = 4
DECLINE_SECONDS = 120
ARGS_CAP = 20_000
BLOCKED = "Outside agents are turned off in formlit's Preferences, AI agents, so this call was refused. Tell the person where to change it and stop; do not retry."
LATER = "The person declined this call in formlit's window. Do not retry in a loop; ask whether they want you to try again."
WAITING = "Nobody answered the question in formlit's window within 90 seconds. Ask the person to answer it there, then try once more; do not retry in a loop."
NO_WINDOW = "formlit's window is not open, so nobody can approve this call. Ask the person to open formlit, then retry."
COOLING = "The person declined {tool} in formlit's window a moment ago. Do not retry unless they ask you to."
TOO_LONG = ("The arguments to {tool} are {size:,} characters, more than the {cap:,} formlit shows the person in one question. "
            "Split the work into smaller calls, then retry.")
TOO_MANY = "formlit's window already has several questions from outside agents waiting; wait for the person to answer them, then retry."

GONE = "That request is no longer waiting for an answer"
ONCE_NEEDS = "agents.respond: once, always and deny need the request id from agents.consent"
NOT_OFFERED = "agents.respond: that question does not offer always"

INAPP_CLIENT = "Claude Code in formlit"
ANSWERS = ("deny", "once", "always")
ALWAYS_COVERS = "tool"
SECRET_WORDS = frozenset({"token", "secret", "password", "passwd", "passphrase", "apikey", "credential", "auth", "authorization", "bearer", "cookie"})
KEY_OPENERS = frozenset({"api", "access", "secret", "private", "signing"})
HIDDEN_CATEGORIES = frozenset({"Cc", "Cf", "Zl", "Zp", "Co", "Cs", "Cn"})
NAME_CAP = 60

_seen: dict[str, dict] = {}
_waiting: dict[int, dict] = {}
_answers: dict[int, str] = {}
_always: set[str] = set()
_declined: dict[str, float] = {}
_ids = itertools.count(1)
_later = 0
_lock = threading.Lock()


def setting() -> str:
    value = prefs.load().get("outsideAgents", "ask")
    return value if value in prefs.CHOICES["outsideAgents"] else "ask"


def note(client: str, channel: str) -> None:
    now = time.time()
    with _lock:
        if client not in _seen and len(_seen) >= MAX_SEEN:
            _seen.pop(min(_seen, key=lambda k: _seen[k]["last"]))
        entry = _seen.setdefault(client, {"name": client, "channel": channel, "first": now, "calls": 0})
        entry["last"] = now
        entry["channel"] = channel
        entry["calls"] += 1


def changed(choice: str | None = None, request: str | None = None) -> None:
    events.publish("agents.changed", outsideAgents=setting(), choice=choice, request=request)


def _singular(word: str) -> str:
    return word[:-1] if word.endswith("s") and len(word) > 3 else word


def secret_name(name: str) -> bool:
    parts = [p for p in re.split(r"[_\-\s]+", re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", str(name)).lower()) if p]
    words = [_singular(p) for p in parts]
    if words == ["key"] or any(w in SECRET_WORDS for w in words):
        return True
    return any(a in KEY_OPENERS and b == "key" for a, b in zip(parts, words[1:]))


def secret_value(value, name: str) -> bool:
    return bool(name) and secret_name(name) and value is not None and not isinstance(value, bool) and value not in ("", [], {})


def _fingerprint(value) -> str:
    text = value if isinstance(value, str) else json.dumps(value, sort_keys=True, ensure_ascii=False, default=str)
    return f"(secret supplied: {len(text)} characters, sha256 {hashlib.sha256(text.encode('utf-8')).hexdigest()[:8]})"


def masked(value, name: str = "", mask=_fingerprint):
    if secret_value(value, name):
        return mask(value)
    if isinstance(value, dict):
        return {k: masked(v, str(k), mask) for k, v in value.items()}
    if isinstance(value, list):
        return [masked(v, "", mask) for v in value]
    return value


def hidden(value, name: str = ""):
    return masked(value, name)


def carries_secret(value, name: str = "") -> bool:
    if secret_value(value, name):
        return True
    if isinstance(value, dict):
        return any(carries_secret(v, str(k)) for k, v in value.items())
    if isinstance(value, list):
        return any(carries_secret(v) for v in value)
    return False


def escaped(text: str) -> str:
    return "".join(f"\\u{ord(ch):04x}" if unicodedata.category(ch) in HIDDEN_CATEGORIES else ch for ch in text)


def shown_name(client: str) -> str:
    return escaped(unicodedata.normalize("NFKC", client or "").strip())[:NAME_CAP]


def describe_args(tool: str, args: dict | None) -> str:
    if not args:
        return "no arguments"
    text = escaped(json.dumps(hidden(args), ensure_ascii=False, default=str))
    if len(text) > ARGS_CAP:
        raise CommandError(TOO_LONG.format(tool=tool, size=len(text), cap=ARGS_CAP), 413)
    return text


def forget_always() -> None:
    with _lock:
        _always.clear()
        _declined.clear()


async def _ask(client: str, channel: str, item: dict, offers: list[str], tool: str, honour_allow: bool, gone) -> str:
    with _lock:
        if len(_waiting) >= MAX_WAITING:
            raise CommandError(TOO_MANY, 429)
        key = next(_ids)
        mark = _later
        now = time.time()
        item = {"client": client, "channel": channel, "agentSelfReported": True, "since": now, "request": f"r{key}", "agent": client,
                "label": "", **item, "tool": tool, "answers": offers, "alwaysCovers": ALWAYS_COVERS, "expiresIn": WAIT_SECONDS, "expiresAt": now + WAIT_SECONDS}
        _waiting[key] = item
    events.publish("agents.consent", **item)
    reason = "closed"
    try:
        deadline = time.monotonic() + WAIT_SECONDS
        while time.monotonic() < deadline:
            await asyncio.sleep(POLL_SECONDS)
            if gone is not None and await gone():
                raise CommandError(WAITING, 403)
            state = setting()
            if state == "blocked":
                reason = "answered"
                raise CommandError(BLOCKED, 403)
            if honour_allow and state == "allowed":
                reason = "answered"
                return "allowed"
            with _lock:
                answer = _answers.get(key) or ("deny" if _later != mark else "")
            if answer:
                reason = "answered"
                return answer
        reason = "expired"
    finally:
        with _lock:
            _waiting.pop(key, None)
            _answers.pop(key, None)
        events.publish("agents.withdrawn", request=f"r{key}", reason=reason)
    raise CommandError(WAITING, 403)


async def require(client: str, channel: str, asked: dict | None = None, gone=None, *, read_only: bool = False, outside: list[str] | None = None,
                  every_call: bool = False, never_always: bool = False, args: dict | None = None) -> None:
    client = shown_name(client) or "an outside agent"
    note(client, channel)
    state = setting()
    if state == "blocked":
        raise CommandError(BLOCKED, 403)
    if channel == "inapp":
        return
    asked = dict(asked or {})
    tool = str(asked.get("tool") or asked.get("command") or "formlit")
    forced = bool(outside) or every_call
    secret = carries_secret(args or {})
    never_always = never_always or secret
    if not forced:
        with _lock:
            granted = tool in _always and not secret
        if read_only or granted or state == "allowed":
            return
    with _lock:
        cooling = time.monotonic() < _declined.get(tool, 0.0)
    if cooling:
        raise CommandError(COOLING.format(tool=tool), 403)
    if events.watching() == 0:
        raise CommandError(NO_WINDOW, 403)
    shown = describe_args(tool, args if args is not None else {})
    head = asked.get("what") or f"use the tool {tool}"
    if outside:
        head = f"{head}, with files outside the folders agents may use ({', '.join(outside)})"
    asked["what"] = f"{head} (tool {tool}: {shown})"
    if len(asked["what"]) > ARGS_CAP:
        raise CommandError(TOO_LONG.format(tool=tool, size=len(asked["what"]), cap=ARGS_CAP), 413)
    offers = ["deny", "once"] if forced or never_always else list(ANSWERS)
    answer = await _ask(client, channel, asked, offers, tool, not forced, gone)
    if answer in ("once", "allowed"):
        return
    if answer == "always" and "always" in offers:
        with _lock:
            _always.add(tool)
        return
    with _lock:
        _declined[tool] = time.monotonic() + DECLINE_SECONDS
    raise CommandError(LATER, 403)


@command("agents.status", "Outside Agents", mutates=False,
         description="Whether outside agents such as Claude may use formlit (outsideAgents: ask, allowed or blocked), which ones have called since formlit started (names as each agent reported them), which calls are waiting for the person's answer, and which tools the person allowed always until formlit restarts.")
def status() -> dict:
    with _lock:
        clients = sorted((dict(v) for v in _seen.values()), key=lambda c: -c["last"])
        pending = sorted((dict(v) for v in _waiting.values()), key=lambda c: c["since"])
        always = sorted(_always)
    return {"outsideAgents": setting(), "clients": clients, "pending": pending, "alwaysAllowed": always}


@command("agents.respond", "Answer Outside Agents", {"choice": {"type": "string", "enum": ["allow", "once", "always", "deny", "later", "block"]},
                                                     "request": {"type": "string", "description": "the request id from agents.consent; once, always and deny answer that one call only"}},
         description="The person's answer to formlit asking whether an outside agent may make a call: once lets that call run, always lets that tool run for any outside agent until formlit restarts, deny (or later) refuses it; allow sets outsideAgents to allowed and block sets it to blocked. The formlit window sends this; agents cannot.")
def respond(choice: str, request: str | None = None) -> dict:
    global _later
    choice = "deny" if choice == "later" and request else choice
    if choice in ("once", "always", "deny") and not request:
        raise CommandError(ONCE_NEEDS, 400)
    if request and choice in ("once", "always", "deny"):
        with _lock:
            key = next((k for k, v in _waiting.items() if v["request"] == request), None)
            if key is not None and choice not in _waiting[key]["answers"]:
                raise CommandError(NOT_OFFERED, 400)
            if key is not None:
                _answers.setdefault(key, choice)
        if key is None:
            raise CommandError(GONE, 409)
    elif choice == "later":
        with _lock:
            _later += 1
    else:
        prefs.update({"outsideAgents": "allowed" if choice == "allow" else "blocked"})
    changed(choice, request)
    return {"outsideAgents": setting(), "choice": choice}
