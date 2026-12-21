"""Passwords of publish services and web gallery uploads: in the key store (app/core/keys.py), never in the catalog or a settings file."""
import hashlib
import json
import logging
import sqlite3
import uuid
from typing import Any

from app.core import keys, prefs
from app.engine.commands import FROM_WINDOW, CommandError
from app.engine.records import loads
from app.output import publish_sdk

REF = publish_sdk.REF
MISSING = "This service's password is not on this computer. Edit the service and type the password again."
_log = logging.getLogger("formlit")


def _service_name(ref: str) -> str:
    return f"publish:{ref}"


def _web_name(up: dict) -> str:
    return "web:" + hashlib.sha256(f"{up.get('host') or ''}\n{up.get('user') or ''}".encode()).hexdigest()[:24]


def _put(name: str, value: str) -> None:
    try:
        keys.put(name, value)
    except keys.SecretsError as exc:
        raise CommandError(str(exc)) from None


def _drop(name: str) -> None:
    try:
        keys.put(name, "")
    except keys.SecretsError as exc:
        _log.warning("a password was not removed from the key store: %s", exc)


def open_service(settings: dict) -> dict:
    out = {k: v for k, v in settings.items() if k != REF}
    ref = settings.get(REF)
    if not ref:
        return out
    try:
        kept = keys.get(_service_name(ref))
    except keys.SecretsError as exc:
        raise RuntimeError(str(exc)) from None
    if kept is None:
        raise RuntimeError(MISSING)
    return {**json.loads(kept), **out}


def keep_service(settings: dict, old: dict | None = None) -> dict:
    old = old or {}
    given = {k: v for k, v in settings.items() if k != REF}
    out = {k: v for k, v in given.items() if k not in publish_sdk.SECRET}
    typed = {k: str(given[k]) for k in publish_sdk.SECRET if k in given and given[k] is not None}
    same = publish_sdk.same_address(given, old)
    if same and not typed and old.get(REF):
        return {**out, REF: old[REF]}
    secret = typed
    if same:
        try:
            secret = {**{k: v for k, v in open_service(old).items() if k in publish_sdk.SECRET}, **typed}
        except RuntimeError:
            secret = typed
    secret = {k: v for k, v in secret.items() if v}
    if not secret:
        return out
    ref = uuid.uuid4().hex
    _put(_service_name(ref), json.dumps(secret))
    return {**out, REF: ref}


def forget_service(old: dict, new: dict | None = None) -> None:
    ref = old.get(REF)
    if ref and ref != (new or {}).get(REF):
        _drop(_service_name(ref))


def keep_web(settings: dict | None) -> dict | None:
    up = settings.get("upload") if isinstance(settings, dict) else None
    if not isinstance(up, dict) or not up.get("password"):
        return settings
    _put(_web_name(up), str(up["password"]))
    return {**settings, "upload": {**up, "password": ""}}


def open_web(up: dict) -> dict:
    if up.get("password"):
        _put(_web_name(up), str(up["password"]))
        return up
    if not up.get("host") or not FROM_WINDOW.get():
        return up
    try:
        return {**up, "password": keys.get(_web_name(up)) or ""}
    except keys.SecretsError as exc:
        raise CommandError(str(exc)) from None


def keep_templates(templates: Any) -> Any:
    if not isinstance(templates, dict) or not isinstance(templates.get("web"), list):
        return templates
    return {**templates, "web": [{**t, "settings": keep_web(t.get("settings"))} if isinstance(t, dict) else t for t in templates["web"]]}


def seal_plain(cat: Any) -> None:
    """Passwords an earlier version left in this catalog or in the preferences move to the key store, then the plain copies go."""
    try:
        rows: list[tuple[str, int, dict]] = []
        for r in cat.rows("SELECT id, settings FROM publish_services"):
            st = loads(r["settings"], {})
            if isinstance(st, dict) and any(st.get(k) for k in publish_sdk.SECRET):
                rows.append(("publish_services", int(r["id"]), keep_service(st)))
        for r in cat.rows("SELECT id, settings FROM collections WHERE settings LIKE '%\"password\"%'"):
            st = loads(r["settings"], {})
            kept = keep_web(st)
            if kept is not st:
                rows.append(("collections", int(r["id"]), kept))
        if rows:
            cat.db.execute("PRAGMA secure_delete=ON")
            with cat.change("Move Passwords to the Key Store", undoable=False) as ch:
                for table, rid, settings in rows:
                    ch.update(table, rid, settings=settings)
            cat.db.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        templates = prefs.load().get("templates")
        kept = keep_templates(templates)
        if kept != templates:
            prefs.update({"templates": kept})
    except (CommandError, sqlite3.Error, OSError) as exc:
        _log.warning("saved passwords stay where they are for now: %s", exc)
