"""THIRD-PARTY-NOTICES.txt holds the licence texts of what ships, the engine serves it for the About box, and
setup/notices.py --check fails when it no longer covers the shipped packages, crates, data or binaries."""
import importlib.util
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parents[2]


@pytest.fixture(scope="module")
def notices():
    setup = str(REPO / "setup")
    kept = sys.dont_write_bytecode
    sys.path.insert(0, setup)
    try:
        spec = importlib.util.spec_from_file_location("formlit_notices", REPO / "setup" / "notices.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        yield module
    finally:
        sys.path.remove(setup)
        sys.dont_write_bytecode = kept


def test_engine_serves_the_third_party_notices(client):
    res = client.get("/api/notices")
    assert res.status_code == 200 and res.headers["content-type"].startswith("text/plain")
    for line in ("python: fastapi 0.141.1", "npm: @xterm/xterm 6.0.0", "crate: tauri ", "bootloader: pyinstaller ",
                 "data: lensfun-database ", "binary: ffmpeg "):
        assert line in res.text


def test_missing_notices_are_reported_not_invented(client, tmp_path, monkeypatch):
    from app.core import config

    monkeypatch.setattr(config, "notices_path", lambda: tmp_path / "none.txt")
    assert client.get("/api/notices").status_code == 404


def test_the_notices_cover_everything_that_ships(notices):
    assert notices.check() == []


def test_the_check_names_a_component_without_a_notice(notices, tmp_path, monkeypatch):
    sections = [s for s in notices.parse((REPO / "THIRD-PARTY-NOTICES.txt").read_text(encoding="utf-8"))
                if not (s.kind == "npm" and s.name == "@xterm/xterm") and not (s.kind == "python" and s.name == "fastapi")]
    copy = tmp_path / "THIRD-PARTY-NOTICES.txt"
    copy.write_text(notices.render(sections), encoding="utf-8")
    monkeypatch.setattr(notices, "OUT", str(copy))
    problems = notices.check()
    assert "npm @xterm/xterm 6.0.0 ships but has no notice" in problems
    assert any(p.startswith("python fastapi 0.141.1 is pinned") for p in problems)


def test_the_check_names_shipped_data_whose_licence_file_changed(notices, tmp_path, monkeypatch):
    def older(s):
        if not (s.kind == "data" and s.name == "lensfun-database"):
            return s
        files = [(name, "an older text\n") if name.endswith("SOURCE.txt") else (name, body) for name, body in s.files]
        return notices.Section(s.kind, s.name, s.version, s.licence, s.source, files, s.note)

    sections = [older(s) for s in notices.parse((REPO / "THIRD-PARTY-NOTICES.txt").read_text(encoding="utf-8"))]
    copy = tmp_path / "THIRD-PARTY-NOTICES.txt"
    copy.write_text(notices.render(sections), encoding="utf-8")
    monkeypatch.setattr(notices, "OUT", str(copy))
    assert notices.check() == ["data lensfun-database: shared/lensfun/SOURCE.txt changed since the notices were written"]


def test_the_file_reads_back_as_it_was_written(notices):
    text = (REPO / "THIRD-PARTY-NOTICES.txt").read_text(encoding="utf-8")
    assert notices.render(notices.parse(text)) == text
