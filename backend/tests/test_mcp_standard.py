import os
import stat
import threading
import time

import pytest

from conftest import MCP_PATH, agent_headers, set_policy


def agents():
    from app.engine import agents as mod

    return mod


def tools():
    from app.routers import mcp

    return {t[0]["name"]: t[0] for t in mcp.TOOLS}


def call(client, name, args, headers=None):
    body = {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": name, "arguments": args, "_meta": {"io.modelcontextprotocol/clientInfo": {"name": "standard-test-agent"}}}}
    r = client.post(MCP_PATH, json=body, headers=headers or {})
    assert r.status_code == 200, r.text
    return r.json()["result"]


def text_of(result):
    return " ".join(c.get("text", "") for c in result.get("content", []) if isinstance(c, dict))


def asking(client, name, args, count=1):
    out = {}
    t = threading.Thread(target=lambda: out.update(result=call(client, name, args)))
    t.start()
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline and len(agents().status()["pending"]) < count:
        time.sleep(0.05)
    pending = agents().status()["pending"]
    assert len(pending) == count
    return t, out, pending[-1]


def answer(client, request, choice):
    r = client.post("/api/commands/agents.respond", json={"choice": choice, "request": request})
    assert r.status_code == 200, r.text


@pytest.fixture(autouse=True)
def fresh(monkeypatch, window_open):
    a = agents()
    monkeypatch.setattr(a, "WAIT_SECONDS", 20)
    monkeypatch.setattr(a, "POLL_SECONDS", 0.05)
    monkeypatch.setattr(a, "DECLINE_SECONDS", 0.0)
    a.forget_always()
    set_policy("ask")
    yield
    a.forget_always()
    set_policy("ask")


def test_every_tool_has_a_title_four_hints_and_a_closed_schema():
    for name, tool in tools().items():
        hints = tool["annotations"]
        assert tool["title"] and tool["title"] != name and hints["title"] == tool["title"]
        assert {k: type(hints[k]) for k in ("readOnlyHint", "destructiveHint", "idempotentHint", "openWorldHint")} == dict.fromkeys(("readOnlyHint", "destructiveHint", "idempotentHint", "openWorldHint"), bool), name
        assert not (hints["readOnlyHint"] and hints["destructiveHint"]), name
        assert tool["inputSchema"]["additionalProperties"] is False, name


def test_the_hint_helper_refuses_a_missing_or_loose_hint():
    from app.routers import mcp

    with pytest.raises(TypeError):
        mcp._hints(readOnlyHint=True, destructiveHint=False, idempotentHint=True)
    with pytest.raises(TypeError):
        mcp._hints(readOnlyHint=1, destructiveHint=False, idempotentHint=True, openWorldHint=False)
    with pytest.raises(ValueError):
        mcp._hints(readOnlyHint=True, destructiveHint=True, idempotentHint=True, openWorldHint=False)


@pytest.mark.parametrize("name,flag,value", [("reset_develop", "destructiveHint", False), ("export_photos", "destructiveHint", True), ("import_photos", "destructiveHint", True),
                                             ("denoise", "destructiveHint", True), ("session_move", "destructiveHint", True), ("publish", "openWorldHint", True),
                                             ("run_command", "openWorldHint", True), ("undo", "idempotentHint", False), ("get_catalog", "readOnlyHint", True)])
def test_the_hints_say_what_the_tool_does(name, flag, value):
    assert tools()[name]["annotations"][flag] is value


def test_an_unknown_argument_is_a_tool_error_naming_what_the_tool_takes(client):
    result = call(client, "get_photo", {"id": 1, "colour": "red"})
    assert result["isError"] and "unknown argument colour" in text_of(result) and "id (integer, required)" in text_of(result)
    assert result["structuredContent"]["error"] == text_of(result)


def test_a_wrong_type_is_a_tool_error(client):
    result = call(client, "set_rating", {"ids": [1], "rating": True})
    assert result["isError"] and "rating must be integer" in text_of(result)
    assert agents().status()["pending"] == []


def test_mcp_refuses_a_caller_with_no_key_with_403(bare):
    r = bare.post(MCP_PATH, json={"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}})
    assert r.status_code == 403


def test_the_agent_key_reaches_mcp_and_the_command_list_and_nothing_else(bare):
    from app.core import agent_key, config

    held = agent_key.path_in(config.data_dir())
    if os.name != "nt":
        assert stat.S_IMODE(os.stat(held).st_mode) == 0o600
    r = bare.post(MCP_PATH, json={"jsonrpc": "2.0", "id": 1, "method": "tools/list", "params": {}}, headers=agent_headers())
    assert r.status_code == 200 and r.json()["result"]["tools"]
    assert bare.get("/api/commands", headers=agent_headers()).status_code == 200
    assert bare.get("/api/capabilities", headers=agent_headers()).status_code == 403
    assert bare.post("/api/commands/agents.status", json={}, headers=agent_headers()).status_code == 403


def _signing_key(client):
    import base64

    r = client.post("/api/window/signing-key")
    assert r.status_code == 200, r.text
    text = r.json()["key"]
    return base64.urlsafe_b64decode(text + "=" * (-len(text) % 4))


def _signed(key, path, query="", expires=None, signature=None):
    import base64
    import hashlib
    import hmac
    import json as jsonlib
    from urllib.parse import parse_qsl, quote

    expires = int(time.time()) + 600 if expires is None else expires
    pairs = sorted([k, v] for k, v in parse_qsl(query, keep_blank_values=True))
    message = f"{expires}\n{path}\n{jsonlib.dumps(pairs, ensure_ascii=False, separators=(',', ':'))}".encode()
    sig = signature or base64.urlsafe_b64encode(hmac.new(key, message, hashlib.sha256).digest()).decode().rstrip("=")
    return f"{quote(path)}?{query + '&' if query else ''}flx={expires}&fls={sig}"


def test_the_window_cookie_is_gone(client, bare):
    made = client.post("/api/window/cookie")
    assert made.status_code in (404, 405) and "set-cookie" not in made.headers
    assert bare.get("/api/capabilities", cookies={"formlit-window": "anything"}).status_code == 403
    assert bare.get("/api/events").status_code == 403


def test_only_the_window_gets_the_signing_key(client, bare):
    assert bare.post("/api/window/signing-key", headers={"origin": "http://127.0.0.1"}).status_code == 403
    assert len(_signing_key(client)) == 32


def test_a_signed_url_loads_its_own_path_and_query_only(client, bare, photo):
    key = _signing_key(client)
    path = f"/api/photos/{photo['id']}/thumb"
    assert bare.get(_signed(key, path, "rev=1")).status_code == 200
    good = _signed(key, path, "rev=1")
    assert bare.get(good + "&n=2").status_code == 403
    assert bare.get(good.replace("/thumb", "/full")).status_code == 403
    assert bare.get(_signed(key, path, "rev=1", expires=int(time.time()) - 5)).status_code == 403
    assert bare.get(_signed(key, path, "rev=1", expires=int(time.time()) + 7200)).status_code == 403
    assert bare.get(_signed(key, path, "rev=1", signature="é" * 43)).status_code == 403
    assert bare.get(_signed(b"x" * 32, path, "rev=1")).status_code == 403
    assert bare.get(_signed(key, "/api/capabilities")).status_code == 403


def test_signatures_are_hidden_in_the_access_log():
    import logging

    from app.core import signed_urls

    record = logging.LogRecord("uvicorn.access", logging.INFO, "", 0, '%s - "%s %s HTTP/%s" %d', ("127.0.0.1", "GET", "/api/photos/1/thumb?flx=1&fls=secret-sig", "1.1", 200), None)
    assert any(isinstance(f, signed_urls.HideSignatures) for f in logging.getLogger("uvicorn.access").filters)
    signed_urls.HideSignatures().filter(record)
    assert "secret-sig" not in record.getMessage()


def test_the_web_preview_embeds_signed_picture_urls(client, photo):
    r = client.post("/api/commands/web.preview", json={"ids": [photo["id"]], "settings": {}, "base": ""})
    assert r.status_code == 200, r.text
    assert "fls=" in r.json()["result"]["html"]


def test_the_claim_code_is_popped_from_the_environment():
    from app.core import window_key

    assert window_key.CLAIM_ENV not in os.environ


def test_no_window_refuses_instead_of_waiting(client, window_open):
    from app.engine import events

    events.unsubscribe(window_open)
    result = call(client, "show_in_window", {"message": "hello"})
    assert result["isError"] and agents().NO_WINDOW in text_of(result)


def test_read_only_tools_pass_under_ask(client):
    assert not call(client, "get_catalog", {}).get("isError")


def test_always_covers_one_tool_until_restart_and_never_a_command_runner(client):
    t, out, item = asking(client, "show_in_window", {"message": "first"})
    assert item["answers"] == ["deny", "once", "always"] and item["alwaysCovers"] == "tool"
    answer(client, item["request"], "always")
    t.join(15)
    assert not out["result"].get("isError")
    assert not call(client, "show_in_window", {"message": "second"}).get("isError")
    assert agents().status()["alwaysAllowed"] == ["show_in_window"] and agents().setting() == "ask"
    t, out, item = asking(client, "run_command", {"command": "library.tree"})
    assert item["answers"] == ["deny", "once"]
    r = client.post("/api/commands/agents.respond", json={"choice": "always", "request": item["request"]})
    assert r.status_code == 400
    answer(client, item["request"], "deny")
    t.join(15)
    assert out["result"]["isError"]


def test_the_question_shows_the_arguments_and_hides_secrets_by_name():
    shown = agents().describe_args("extension_command", {"id": "x", "args": {"apiKey": "s3cret-value", "password": "hunter-two", "note": "visible"}})
    assert "s3cret-value" not in shown and "hunter-two" not in shown and "visible" in shown


def test_a_question_too_long_to_show_is_refused(client):
    result = call(client, "add_keywords", {"ids": [1], "keywords": ["k" * 30_000]})
    assert result["isError"] and "20,000" in text_of(result)
    assert agents().status()["pending"] == []


def test_the_delete_switch_still_asks_on_every_call(client, monkeypatch):
    from app.routers import mcp

    monkeypatch.setattr(mcp, "ALLOW_DELETE", True)
    set_policy("allowed")
    t, out, item = asking(client, "run_command", {"command": "photo.delete", "params": {"ids": [999999]}})
    assert item["answers"] == ["deny", "once"]
    answer(client, item["request"], "deny")
    t.join(15)
    assert out["result"]["isError"]


def test_a_path_outside_the_granted_folders_asks_every_call(client, tmp_path):
    set_policy("allowed")
    t, out, item = asking(client, "export_web_gallery", {"ids": [1], "folder": str(tmp_path / "gallery")})
    assert item["answers"] == ["deny", "once"] and "outside the folders agents may use" in item["what"]
    answer(client, item["request"], "deny")
    t.join(15)
    assert out["result"]["isError"]


def test_a_relative_path_is_refused(client):
    set_policy("allowed")
    result = call(client, "print_pdf", {"ids": [1], "path": "out/print.pdf"})
    assert result["isError"] and "absolute path" in text_of(result)


def test_granted_folders_cover_exports_library_and_the_agent_folder():
    from app.core import agent_paths, config

    assert agent_paths.outside({"path": str(config.exports_dir() / "a.pdf"), "settings": {"destination": {"folder": str(config.library_dir())}}}) == []
    assert agent_paths.outside({"settings": {"destination": {"sameAsOriginal": True}}})
    with pytest.raises(agent_paths.RelativePath):
        agent_paths.outside({"settings": {"subfolder": "../../elsewhere"}})
    assert stat.S_IMODE(os.stat(agent_paths.agent_dir()).st_mode) == 0o700 or os.name == "nt"


def test_an_existing_file_is_not_replaced_without_overwrite(client):
    from app.core import config

    target = config.exports_dir() / "kept.pdf"
    target.write_bytes(b"%PDF-1.4 kept")
    set_policy("allowed")
    result = call(client, "print_pdf", {"ids": [1], "path": str(target)})
    assert result["isError"] and "overwrite true" in text_of(result)
    assert target.read_bytes() == b"%PDF-1.4 kept"


@pytest.mark.parametrize("flag", [1, "true", "yes", [1]])
def test_export_destination_flags_must_be_real_booleans(client, photo, flag):
    set_policy("allowed")
    result = call(client, "export_photos", {"ids": [photo["id"]], "settings": {"destination": {"sameAsOriginal": flag}}})
    assert result["isError"] and "sameAsOriginal must be true or false" in text_of(result)
    assert agents().status()["pending"] == []


@pytest.mark.parametrize("sub", ["a/b", "a\\b", "..", " spaced", "x/../y"])
def test_an_export_subfolder_is_a_plain_name(client, photo, sub):
    set_policy("allowed")
    result = call(client, "export_photos", {"ids": [photo["id"]], "settings": {"destination": {"useSubfolder": True, "subfolder": sub}}})
    assert result["isError"] and "subfolder" in text_of(result)


def test_an_export_preset_that_writes_beside_the_originals_is_asked_about(client, photo):
    import json as jsonlib

    from app.output import export

    (export.presets_dir() / "beside.json").write_text(jsonlib.dumps({"name": "Beside", "settings": {"destination": {"sameAsOriginal": True}}}))
    set_policy("allowed")
    t, out, item = asking(client, "export_photos", {"ids": [photo["id"]], "preset": "user.beside"})
    assert item["answers"] == ["deny", "once"] and str(photo["path"].parent.resolve()) in item["what"]
    answer(client, item["request"], "deny")
    t.join(15)
    assert out["result"]["isError"]


def _service(client, settings):
    r = client.post("/api/commands/publish.createService", json={"kind": "webdav", "name": "Cloud", "settings": settings})
    assert r.status_code == 200, r.text
    return r.json()["result"]["id"]


def _stored(sid):
    import json as jsonlib

    from app.engine import catalog

    return jsonlib.loads(catalog.get().scalar("SELECT settings FROM publish_services WHERE id=?", (sid,)))


@pytest.mark.parametrize("value", ["http://127.0.0.1/dav", "http://localhost:8080/dav", "http://10.0.0.5/", "http://169.254.169.254/latest", "http://[::1]/",
                                   "https://user:pw@example.com/dav", "https://me@example.com/dav", "http://2130706433/", "http://0x7f.1/", "http://printer.local/",
                                   "http://[::ffff:127.0.0.1]/", "http://192.168.1.2:9000/"])
@pytest.mark.parametrize("key", ["url", "endpoint"])
def test_an_agent_cannot_point_a_service_at_this_computer_a_private_network_or_a_user_name(client, key, value):
    set_policy("allowed")
    result = call(client, "run_command", {"command": "publish.updateService", "params": {"id": 1, "settings": {key: value}}})
    assert result["isError"] and agents().status()["pending"] == []


def test_a_name_that_resolves_to_a_private_address_is_refused(client, monkeypatch):
    import socket

    monkeypatch.setattr(socket, "getaddrinfo", lambda *a, **k: [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("10.1.2.3", 443))])
    set_policy("allowed")
    result = call(client, "run_command", {"command": "publish.updateService", "params": {"id": 1, "settings": {"url": "https://inside.example.com/dav"}}})
    assert result["isError"] and "private" in text_of(result)


def _public_dns(monkeypatch):
    import socket

    monkeypatch.setattr(socket, "getaddrinfo", lambda *a, **k: [(socket.AF_INET, socket.SOCK_STREAM, 6, "", ("93.184.216.34", 443))])


def test_moving_a_service_to_another_host_asks_every_time_and_drops_its_secrets(client, monkeypatch):
    _public_dns(monkeypatch)
    sid = _service(client, {"url": "https://cloud.example.com/dav", "user": "me", "password": "stored-pw"})
    set_policy("allowed")
    t, out, item = asking(client, "run_command", {"command": "publish.updateService", "params": {"id": sid, "settings": {"url": "https://other.example.net/dav", "user": "me"}}})
    assert item["answers"] == ["deny", "once"] and "cloud.example.com" in item["what"] and "other.example.net" in item["what"]
    answer(client, item["request"], "once")
    t.join(15)
    assert not out["result"].get("isError"), out["result"]
    assert "password" not in _stored(sid) and _stored(sid)["url"] == "https://other.example.net/dav"


def test_the_same_host_keeps_the_stored_secrets_without_a_new_question(client, monkeypatch):
    _public_dns(monkeypatch)
    sid = _service(client, {"url": "https://cloud.example.com/dav", "user": "me", "password": "stored-pw"})
    set_policy("allowed")
    result = call(client, "run_command", {"command": "publish.updateService", "params": {"id": sid, "settings": {"url": "https://cloud.example.com/other", "user": "me"}}})
    assert not result.get("isError"), result
    assert _stored(sid)["password"] == "stored-pw" and agents().status()["pending"] == []


def test_the_window_moving_a_service_also_drops_its_secrets(client):
    sid = _service(client, {"url": "https://cloud.example.com/dav", "password": "stored-pw"})
    r = client.post("/api/commands/publish.updateService", json={"id": sid, "settings": {"url": "https://other.example.net/dav"}})
    assert r.status_code == 200 and "password" not in _stored(sid)


def test_export_with_previous_settings_is_checked_where_it_writes(client, photo):
    from app.engine import catalog

    with catalog.get().change("Export", undoable=False) as ch:
        ch.set_meta("lastExport", {"destination": {"sameAsOriginal": True}})
    set_policy("allowed")
    t, out, item = asking(client, "run_command", {"command": "export.previous", "params": {"ids": [photo["id"]]}})
    assert item["answers"] == ["deny", "once"] and str(photo["path"].parent.resolve()) in item["what"]
    answer(client, item["request"], "deny")
    t.join(15)
    assert out["result"]["isError"]


@pytest.mark.parametrize("value", ["file:///etc/hosts", "concat:/a.mp3|/b.mp3", "pipe:0", "https://example.com/a.mp3", "subfile,,start,0,end,0,,:/etc/hosts",
                                   "data:audio/mp3;base64,AAAA", "fd:3", "x:/etc/hosts", "f,/etc/hosts", "C:/etc/hosts"])
def test_url_and_protocol_values_are_refused_under_any_key(client, value):
    set_policy("allowed")
    result = call(client, "export_slideshow", {"ids": [1], "settings": {"music": {"source": value}}})
    assert result["isError"] and "protocol" in text_of(result)


@pytest.mark.parametrize("value", ["a/../b", "..\\up", ".."])
def test_parent_segments_are_refused_under_any_key(client, value):
    set_policy("allowed")
    result = call(client, "export_slideshow", {"ids": [1], "settings": {"music": {"track": value}}})
    assert result["isError"] and ".." in text_of(result)


def test_free_text_keeps_its_dots_and_colons(client):
    set_policy("allowed")
    result = call(client, "show_in_window", {"message": "Note: see ../earlier and https://example.com"})
    assert not result.get("isError"), text_of(result)


@pytest.mark.parametrize("path", [" /tmp/x.pdf", "/tmp/x.pdf ", "", "/tmp/../tmp/x.pdf"])
def test_a_path_is_checked_exactly_as_given(client, path):
    set_policy("allowed")
    result = call(client, "print_pdf", {"ids": [1], "path": path})
    assert result["isError"] and agents().status()["pending"] == []


def test_the_question_shows_a_secret_is_supplied_without_its_value():
    import hashlib

    shown = agents().describe_args("show_in_window", {"source": {"apiKey": "s3cret-value", "style": "rating", "token": {"note": "nested words"}}})
    assert "s3cret-value" not in shown
    assert hashlib.sha256(b"s3cret-value").hexdigest()[:8] in shown and "12 characters" in shown
    assert "rating" in shown and "nested words" not in shown and shown.count("secret supplied") == 2


@pytest.mark.parametrize("name,secret", [("api_token", True), ("github_password", True), ("stripe-secret", True), ("access_key", True), ("apiKey", True),
                                         ("private_key", True), ("authToken", True), ("cookies", True), ("bearer", True), ("x_credentials", True),
                                         ("token_expiry_raw", True), ("password_hint", True), ("tokenCount", True), ("api_key_id", True), ("key", True),
                                         ("signingKey", True), ("access_keys", True),
                                         ("keyword", False), ("monkey", False), ("rating", False), ("fields", False), ("keyCount", False), ("process", False)])
def test_secret_names_fail_closed(name, secret):
    from app.routers import mcp

    assert agents().secret_name(name) is secret
    assert agents().carries_secret({name: "value-123"}) is secret
    assert ("value-123" in agents().describe_args("show_in_window", {name: "value-123"})) is not secret
    assert (mcp._result({name: "value-123"})["structuredContent"][name] == "(hidden)") is secret


def test_a_secret_list_or_object_is_replaced_whole_by_one_fingerprint():
    import hashlib
    import json as jsonlib

    tokens, auth = ["first-secret", "second"], {"user": "plain-name", "password": "pw-value"}
    shown = agents().describe_args("show_in_window", {"source": {"api_tokens": tokens, "auth": auth, "title": "visible"}})
    for value in (tokens, auth):
        text = jsonlib.dumps(value, sort_keys=True, ensure_ascii=False)
        assert hashlib.sha256(text.encode()).hexdigest()[:8] in shown
    assert shown.count("secret supplied") == 2 and "visible" in shown
    assert not any(word in shown for word in ("first-secret", "second", "plain-name", "pw-value", "\"user\""))
    assert agents().carries_secret({"x": [{"auth": {"user": "u"}}]})


def test_a_call_carrying_a_secret_is_never_offered_always(client):
    t, out, item = asking(client, "show_in_window", {"message": "x", "source": {"password": "hunter-two"}})
    assert item["answers"] == ["deny", "once"] and "hunter-two" not in item["what"]
    answer(client, item["request"], "deny")
    t.join(15)


def test_overwrite_is_never_offered_always(client, tmp_path):
    from app.core import config

    target = config.exports_dir() / "again.pdf"
    target.write_bytes(b"%PDF-1.4")
    t, out, item = asking(client, "print_pdf", {"ids": [1], "path": str(target), "overwrite": True})
    assert item["answers"] == ["deny", "once"]
    answer(client, item["request"], "deny")
    t.join(15)


def test_the_agent_name_is_normalised_escaped_and_short(client):
    body = {"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "show_in_window", "arguments": {"message": "x"},
                                                                         "_meta": {"io.modelcontextprotocol/clientInfo": {"name": "Ｃｌａｕｄｅ‮" + "z" * 100}}}}
    out = {}
    t = threading.Thread(target=lambda: out.update(r=client.post(MCP_PATH, json=body)))
    t.start()
    deadline = time.monotonic() + 10
    while time.monotonic() < deadline and not agents().status()["pending"]:
        time.sleep(0.05)
    item = agents().status()["pending"][0]
    answer(client, item["request"], "deny")
    t.join(15)
    assert item["agent"].startswith("Claude\\u202e") and len(item["agent"]) <= 60


@pytest.mark.parametrize("path", ["/api//capabilities", "/api/./capabilities", "/api/x/../capabilities"])
def test_the_guard_reads_the_path_the_way_routing_does(bare, path):
    assert bare.get(path).status_code == 403


def test_a_change_with_no_origin_is_refused_even_with_the_key(bare):
    from conftest import window_headers

    r = bare.post("/api/commands/agents.status", json={}, headers=window_headers())
    assert r.status_code == 403


def test_what_an_agent_reads_back_has_secrets_redacted():
    from app.routers import mcp

    out = mcp._result({"service": {"name": "site", "api_token": "abc", "settings": {"password": "pw", "user": "me"}, "auth": {"user": "inner"}, "keys": ["k1"]}})
    seen = out["structuredContent"]["service"]
    assert "abc" not in str(out) and "pw" not in str(seen) and seen["settings"]["user"] == "me"
    assert seen["auth"] == "(hidden)" and seen["keys"] == "(hidden)" and "inner" not in str(out)


def test_at_most_four_questions_wait():
    assert agents().MAX_WAITING == 4


def test_agent_folders_are_absolute_and_only_the_window_sets_them(client):
    from app.core import prefs

    for bad in (["relative/folder"], [" /tmp"], ["/tmp/"+"../etc"], [""]):
        with pytest.raises(ValueError):
            prefs.update({"agentFolders": bad})
    set_policy("allowed")
    result = call(client, "run_command", {"command": "prefs.set", "params": {"values": {"agentFolders": ["/"]}}})
    assert result["isError"] and not prefs.load().get("agentFolders")
