"""The stdio MCP bridge reaches the engine on the port the engine chose, also when 8390 was taken and it moved."""
import importlib.util
import json
import os

from conftest import REPO


def bridge():
    spec = importlib.util.spec_from_file_location("formlit_mcp_stdio", REPO / "setup" / "mcp_stdio.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_the_engine_records_its_port_in_its_lock(tmp_path):
    from app.core import runtime, startup

    (tmp_path / startup.LOCK_NAME).write_text(json.dumps({"pid": os.getpid(), "started": 1}), encoding="utf-8")
    runtime.note_port(tmp_path, 53122)
    record = json.loads((tmp_path / startup.LOCK_NAME).read_text(encoding="utf-8"))
    assert record == {"pid": os.getpid(), "started": 1, "port": 53122}


def test_the_engine_leaves_another_engines_lock_alone(tmp_path):
    from app.core import runtime, startup

    (tmp_path / startup.LOCK_NAME).write_text(json.dumps({"pid": os.getpid() + 1}), encoding="utf-8")
    runtime.note_port(tmp_path, 53122)
    assert "port" not in json.loads((tmp_path / startup.LOCK_NAME).read_text(encoding="utf-8"))


def test_the_bridge_follows_the_port_in_the_lock(tmp_path, monkeypatch):
    monkeypatch.delenv("FORMLIT_MCP_URL", raising=False)
    monkeypatch.setenv("FORMLIT_DATA_DIR", str(tmp_path))
    mod = bridge()
    assert mod.engine_url() == "http://127.0.0.1:8390/mcp"
    (tmp_path / "engine.lock").write_text(json.dumps({"pid": 1, "port": 53122}), encoding="utf-8")
    assert mod.engine_url() == "http://127.0.0.1:53122/mcp"
    (tmp_path / "engine.lock").write_text(json.dumps({"pid": 1, "port": 99999}), encoding="utf-8")
    assert mod.engine_url() == "http://127.0.0.1:8390/mcp"
    monkeypatch.setenv("FORMLIT_MCP_URL", "http://127.0.0.1:1234/mcp")
    assert mod.engine_url() == "http://127.0.0.1:1234/mcp"
