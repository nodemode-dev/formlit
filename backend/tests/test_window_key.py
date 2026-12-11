import json
import re

import pytest
from starlette.websockets import WebSocketDisconnect

from conftest import ENGINE_PORT, WS_PATH

READS = {"GET", "HEAD", "OPTIONS"}
OPEN = {("POST", "/mcp"), ("POST", "/api/window/key")}
REFUSED = {"detail": "Only the formlit window can do this"}


def write_operations(app):
    return [(m.upper(), path) for path, item in app.openapi()["paths"].items() for m in item if m.upper() not in READS]


def test_the_open_list_is_short_and_named():
    from app.core import window_key

    assert set(window_key.OPEN) == {"/api/window/key", "/api/health", "/api/version"}
    assert window_key.AGENT_PATHS == ("/mcp",) and window_key.AGENT_READS == ("/api/commands",)


def test_every_write_route_needs_the_window_key(app, bare):
    ops = write_operations(app)
    assert len(ops) >= 6
    answered = []
    for method, path in ops:
        if (method, path) in OPEN:
            continue
        url = re.sub(r"\{[^}]+\}", "x", path)
        for headers in ({}, {"x-formlit-window-key": "x" * 43}):
            r = bare.request(method, url, json={}, headers={**headers, "origin": f"http://127.0.0.1:{ENGINE_PORT}"})
            if r.status_code != 403 or r.json() != REFUSED:
                answered.append(f"{method} {path} {r.status_code}")
    assert not answered, "write routes that answer without the window key (add the key, or name the route in window_key.OPEN with its caller): " + ", ".join(answered)


@pytest.mark.parametrize("cid,params", [("agents.respond", {"choice": "allow"}), ("prefs.set", {"values": {"outsideAgents": "allowed"}}), ("terminal.open", {}), ("library.tree", {})])
def test_commands_and_batch_refuse_without_the_key(bare, cid, params):
    assert bare.post(f"/api/commands/{cid}", json=params).status_code == 403
    assert bare.post("/api/batch", json=[{"id": cid, "params": params}]).status_code == 403


def test_the_window_runs_commands_with_the_key(client):
    r = client.post("/api/commands/agents.status", json={})
    assert r.status_code == 200 and r.json()["ok"]


@pytest.mark.parametrize("cid,params", [("agents.respond", {"choice": "allow"}), ("terminal.open", {}), ("claudecode.status", {}), ("chat.reset", {}), ("prefs.set", {"values": {"claudeBin": "/x"}}), ("editIn.addApp", {"name": "x", "path": "/bin/true"}), ("photo.editIn", {"ids": [1]})])
def test_dispatch_refuses_window_only_commands_outside_the_window(commands, cid, params):
    from app.engine.commands import CommandError

    with pytest.raises(CommandError) as refused:
        commands(cid, params)
    assert refused.value.status == 403


def test_the_development_bootstrap_answers_once_and_only_to_the_launcher_code(bare, monkeypatch):
    from app.core import window_key

    monkeypatch.setitem(window_key.STATE, "claimed", False)
    monkeypatch.setitem(window_key.STATE, "secondClaim", False)
    monkeypatch.setenv(window_key.CLAIM_PRINT_ENV, "1")
    assert bare.post("/api/window/key", json={}).status_code == 403
    assert bare.post("/api/window/key", json={"code": "not-the-code"}).status_code == 403
    first = bare.post("/api/window/key", json={"code": window_key.CLAIM_CODE})
    assert first.status_code == 200 and first.json()["key"] == window_key.KEY
    assert bare.post("/api/window/key", json={"code": window_key.CLAIM_CODE}).status_code == 409
    assert window_key.STATE["secondClaim"] is True


def test_the_bootstrap_is_closed_to_an_engine_with_no_terminal(bare, monkeypatch):
    from app.core import window_key

    monkeypatch.setitem(window_key.STATE, "claimed", False)
    monkeypatch.delenv(window_key.CLAIM_PRINT_ENV, raising=False)
    assert bare.post("/api/window/key", json={"code": window_key.CLAIM_CODE}).status_code == 404


def test_the_bootstrap_does_not_exist_when_the_shell_takes_the_key(bare, monkeypatch):
    monkeypatch.setenv("FORMLIT_WINDOW_KEY_STDOUT", "1")
    assert bare.post("/api/window/key").status_code == 404


@pytest.mark.parametrize("query", ["", "?ticket=", "?ticket=made-up"])
def test_terminal_socket_needs_a_ticket(bare, query):
    with pytest.raises(WebSocketDisconnect) as refused:
        with bare.websocket_connect(f"{WS_PATH}{query}", headers={"host": f"127.0.0.1:{ENGINE_PORT}"}) as ws:
            ws.receive()
    assert refused.value.code == 4403


def test_a_ticket_is_spent_once(client):
    ticket = client.post("/api/window/ticket").json()["ticket"]
    host = {"host": f"127.0.0.1:{ENGINE_PORT}"}
    with client.websocket_connect(f"{WS_PATH}?ticket={ticket}", headers=host) as ws:
        assert ws.receive()["code"] == 4404
    with pytest.raises(WebSocketDisconnect) as refused:
        with client.websocket_connect(f"{WS_PATH}?ticket={ticket}", headers=host) as ws:
            ws.receive()
    assert refused.value.code == 4403


def test_inapp_tokens_live_in_a_private_file_and_die_on_revoke():
    import os
    import stat

    from app.engine import claude_code

    token, path = claude_code.issue()
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o600
    assert json.loads(open(path, encoding="utf-8").read())["mcpServers"]["formlit_tab"]["headers"]["x-formlit-inapp"] == token
    assert not any(token in part for part in claude_code.argv("/usr/bin/claude", "hi", None, path))
    assert claude_code.is_inapp(token)
    claude_code.revoke(token)
    assert not os.path.exists(path) and not claude_code.is_inapp(token)


@pytest.fixture
def stand_in_keyring(monkeypatch):
    import keyring
    from keyring.backend import KeyringBackend

    from app.core import seal

    class Stand(KeyringBackend):
        priority = 0
        store: dict = {}

        def get_password(self, service, username):
            return self.store.get((service, username))

        def set_password(self, service, username, password):
            self.store[(service, username)] = password

        def delete_password(self, service, username):
            self.store.pop((service, username), None)

    before = keyring.get_keyring()
    keyring.set_keyring(Stand())
    seal.reset()
    yield
    keyring.set_keyring(before)
    seal.reset()


def test_a_hand_edit_of_agent_access_is_caught(client, stand_in_keyring):
    from app.core import config, prefs

    prefs.update({"outsideAgents": "allowed"})
    assert prefs.load()["seal"] == "ok" and prefs.load()["outsideAgents"] == "allowed"
    path = config.data_dir() / "preferences.json"
    raw = json.loads(path.read_text())
    raw["claudeBin"] = "/somewhere/else"
    path.write_text(json.dumps(raw))
    seen = prefs.load()
    assert seen["sealBroken"] is True and seen["outsideAgents"] == "ask" and seen["claudeBin"] == ""
    prefs.update({"outsideAgents": "ask", "claudeBin": ""})
    assert prefs.load()["seal"] == "ok"


@pytest.mark.parametrize("key,kind", [("codexBin", "codex"), ("cursorBin", "cursor"), ("antigravityBin", "antigravity"), ("grokBin", "grok")])
def test_the_other_programs_paths_are_sealed_and_given_to_the_finder_first(client, stand_in_keyring, tmp_path, key, kind):
    from app.core import config, prefs, seal
    from app.engine import claude_code

    program = tmp_path / kind
    program.write_text("#!/bin/sh\n")
    program.chmod(0o755)
    prefs.update({"outsideAgents": "ask", "claudeBin": "", key: ""})
    path = config.data_dir() / "preferences.json"
    stored = json.loads(path.read_text())
    assert stored[seal.FIELD] == seal.digest({k: stored.get(k) for k in ("outsideAgents", "claudeBin")}, seal._load(False))
    prefs.update({key: str(program)})
    assert prefs.load()["seal"] == "ok" and claude_code.setting(kind) == str(program)
    found = claude_code.agent_lookup.find(kind, setting=claude_code.setting(kind), env={"PATH": ""}, shell_timeout=0)
    assert found.path == str(program) and found.how == "setting"
    raw = json.loads(path.read_text())
    raw[key] = "/somewhere/else"
    path.write_text(json.dumps(raw))
    seen = prefs.load()
    assert seen["sealBroken"] is True and seen[key] == "" and claude_code.setting(kind) == ""
    prefs.update({key: ""})
    assert prefs.load()["seal"] == "ok"


def test_a_choice_sealed_by_0_54_0_stays_whole_and_keeps_the_claude_code_path(client, stand_in_keyring, tmp_path):
    import hashlib
    import hmac

    from app.core import config, prefs, seal
    from app.engine import claude_code

    program = tmp_path / "claude"
    program.write_text("#!/bin/sh\n")
    program.chmod(0o755)
    key = seal._load(True)
    old = {"editors": [], "slideshowMusic": "", "outsideAgents": "allowed", "claudeFolder": "", "claudeBin": str(program), "claudeFirstMessage": ""}
    body = json.dumps({k: old[k] for k in ("outsideAgents", "claudeBin")}, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
    path = config.data_dir() / "preferences.json"
    path.write_text(json.dumps({**old, "seal": hmac.new(key, body.encode("utf-8"), hashlib.sha256).hexdigest()}))
    seen = prefs.load()
    assert seen["seal"] == "ok" and seen["sealBroken"] is False
    assert seen["outsideAgents"] == "allowed" and seen["claudeBin"] == str(program) and claude_code.setting("claude") == str(program)
    assert [seen[k] for k in ("codexBin", "cursorBin", "antigravityBin")] == ["", "", ""]
    prefs.update({"claudeFirstMessage": "hello"})
    prefs.update({"codexBin": str(program)})
    seen = prefs.load()
    assert seen["seal"] == "ok" and seen["outsideAgents"] == "allowed" and seen["claudeBin"] == str(program) and seen["codexBin"] == str(program)


def test_without_a_keychain_the_stored_choice_stands(client, monkeypatch):
    import sys

    from app.core import prefs, seal

    monkeypatch.setitem(sys.modules, "keyring", None)
    seal.reset()
    try:
        prefs.update({"outsideAgents": "blocked"})
        seen = prefs.load()
        assert seen["seal"] == "unavailable" and seen["outsideAgents"] == "blocked"
    finally:
        prefs.update({"outsideAgents": "ask"})
        seal.reset()


@pytest.fixture
def session(monkeypatch, tmp_path):
    from app.core import window_key

    monkeypatch.setattr(window_key, "_CLAIM_GIVEN", "launcher-held-code")
    monkeypatch.setattr(window_key, "_CLAIM_DIGEST", window_key._digest("launcher-held-code"), raising=False)
    monkeypatch.setattr(window_key, "STATE", {"claimed": True, "secondClaim": False})
    monkeypatch.setattr(window_key, "_DIGESTS", {"key": window_key._digest("the-real-key")})
    monkeypatch.setattr(window_key, "_SESSION", {"path": tmp_path / window_key.SESSION_FILE})
    monkeypatch.delenv(window_key.STDOUT_ENV, raising=False)
    window_key._save()
    window_key.STATE["claimed"] = False
    window_key._DIGESTS["key"] = window_key._digest("a-fresh-boot-key")
    return window_key, tmp_path


def test_a_genuine_record_restores_after_a_reload(session):
    window_key, folder = session
    assert window_key.restore(folder) is True
    assert window_key.STATE["claimed"] and window_key.valid("the-real-key")


def test_the_record_keeps_no_plain_digest_of_the_claim_code(session):
    import hashlib

    window_key, folder = session
    text = (folder / window_key.SESSION_FILE).read_text()
    assert hashlib.sha256(b"launcher-held-code").hexdigest() not in text and "launcher-held-code" not in text


def test_a_planted_record_with_a_known_key_digest_does_not_restore(session):
    import hashlib

    window_key, folder = session
    planted = {"code": hashlib.sha256(b"launcher-held-code").hexdigest(), "key": window_key._digest("attacker").hex(),
               "mac": "00" * 32}
    path = folder / window_key.SESSION_FILE
    path.write_text(json.dumps(planted))
    path.chmod(0o600)
    assert window_key.restore(folder) is False
    assert not window_key.valid("attacker") and not window_key.STATE["claimed"]


@pytest.mark.parametrize("mode", [0o644, 0o640, 0o700])
def test_a_record_with_the_wrong_mode_does_not_restore(session, mode):
    window_key, folder = session
    (folder / window_key.SESSION_FILE).chmod(mode)
    assert window_key.restore(folder) is False and not window_key.valid("the-real-key")


def test_a_record_owned_by_someone_else_does_not_restore(session, monkeypatch):
    import os

    window_key, folder = session
    real = os.getuid()
    monkeypatch.setattr(os, "getuid", lambda: real + 1)
    assert window_key.restore(folder) is False and not window_key.valid("the-real-key")


def test_a_linked_record_does_not_restore(session, tmp_path_factory):
    window_key, folder = session
    elsewhere = tmp_path_factory.mktemp("elsewhere") / "record.json"
    (folder / window_key.SESSION_FILE).rename(elsewhere)
    (folder / window_key.SESSION_FILE).symlink_to(elsewhere)
    assert window_key.restore(folder) is False and not window_key.valid("the-real-key")


def test_without_a_claim_code_nothing_is_restored(session, monkeypatch):
    window_key, folder = session
    monkeypatch.setattr(window_key, "_CLAIM_GIVEN", "")
    assert window_key.restore(folder) is False and not window_key.valid("the-real-key")


def test_a_record_from_another_launcher_session_does_not_restore(session, monkeypatch):
    window_key, folder = session
    monkeypatch.setattr(window_key, "_CLAIM_GIVEN", "a-new-launcher-code")
    assert window_key.restore(folder) is False and not window_key.valid("the-real-key")
