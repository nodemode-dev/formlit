"""On Windows an agent program installed as a .cmd shim is started as the node script or program the shim names, and
only a file that is not such a shim goes through the command interpreter, which never receives text it would read as
more than words."""
import pytest

from app.engine import agent_lookup

NPM_SHIM = (
    "@ECHO off\r\nGOTO start\r\n:find_dp0\r\nSET dp0=%~dp0\r\nEXIT /b\r\n:start\r\nSETLOCAL\r\nCALL :find_dp0\r\n\r\n"
    'IF EXIST "%dp0%\\node.exe" (\r\n  SET "_prog=%dp0%\\node.exe"\r\n) ELSE (\r\n  SET "_prog=node"\r\n'
    "  SET PATHEXT=%PATHEXT:;.JS;=;%\r\n)\r\n\r\n"
    'endLocal & goto #_undefined_# 2>NUL || title %COMSPEC% & "%_prog%"  "%dp0%\\node_modules\\agent\\cli.js" %*\r\n'
)


@pytest.fixture
def shim(tmp_path):
    folder = tmp_path / "npm"
    (folder / "node_modules" / "agent").mkdir(parents=True)
    (folder / "node_modules" / "agent" / "cli.js").write_text("", encoding="utf-8")
    (folder / "node.exe").write_bytes(b"")
    path = folder / "agent.cmd"
    path.write_text(NPM_SHIM, encoding="utf-8")
    return path


def test_an_npm_shim_starts_its_script_with_node_and_no_command_interpreter(shim):
    text = 'fix "this" & that | more 100% (now)\nnext line'
    argv = agent_lookup.start_argv([str(shim), "-p", "--", text], {"COMSPEC": "cmd.exe"}, "win32")
    folder = shim.parent
    assert argv == [str(folder / "node.exe"), str(folder / "node_modules" / "agent" / "cli.js"), "-p", "--", text]


def test_a_shim_that_names_a_program_starts_that_program(tmp_path):
    (tmp_path / "bin").mkdir()
    (tmp_path / "bin" / "agent.exe").write_bytes(b"")
    path = tmp_path / "agent.cmd"
    path.write_text('@"%~dp0\\bin\\agent.exe"   %*\r\n', encoding="utf-8")
    assert agent_lookup.start_argv([str(path), "--version"], {}, "win32") == [str(tmp_path / "bin" / "agent.exe"), "--version"]


def test_a_shim_whose_target_is_missing_is_not_followed(shim):
    (shim.parent / "node_modules" / "agent" / "cli.js").unlink()
    assert agent_lookup.shim_target(str(shim), {}) is None


@pytest.fixture
def plain(tmp_path):
    path = tmp_path / "agent.bat"
    path.write_text("@echo off\r\nrem a launcher that is not an npm shim\r\n", encoding="utf-8")
    return path


def test_plain_words_still_go_through_the_command_interpreter(plain):
    argv = agent_lookup.start_argv([str(plain), "--version"], {"COMSPEC": "cmd.exe"}, "win32")
    assert argv == ["cmd.exe", "/c", str(plain), "--version"]
    assert agent_lookup.start_argv([str(plain), "-p", "--", "tidy up, then sort all of it"], {}, "win32")[-1] == "tidy up, then sort all of it"


@pytest.mark.parametrize("word", ["two\nlines", "tab\there", "nul\x00", "bell\x07", "esc\x1b", "del\x7f", "50%", "%PATH%", 'say "hi"',
                                  "a&b", "a|b", "a>b", "a<b", "a^b", "(a)", "a!",
                                  "with space & more", "with space | more", "with space (more)", "with space !now", "with space ^ more"])
def test_the_command_interpreter_never_gets_special_characters_spaced_or_not(plain, word):
    with pytest.raises(agent_lookup.CommandLineRefused, match="standard input or a file"):
        agent_lookup.start_argv([str(plain), "--", word], {"COMSPEC": "cmd.exe"}, "win32")


def test_a_shim_with_no_node_falls_back_to_the_checked_command_interpreter(shim):
    (shim.parent / "node.exe").unlink()
    env = {"COMSPEC": "cmd.exe", "PATH": str(shim.parent / "no-node-here")}
    assert agent_lookup.start_argv([str(shim), "--version"], env, "win32") == ["cmd.exe", "/c", str(shim), "--version"]
    with pytest.raises(agent_lookup.CommandLineRefused):
        agent_lookup.start_argv([str(shim), "-p", "a & b"], env, "win32")


def test_a_program_path_that_needs_quotes_is_not_given_to_the_command_interpreter(tmp_path):
    folder = tmp_path / "with space"
    folder.mkdir()
    path = folder / "agent.cmd"
    path.write_text("@echo off\r\n", encoding="utf-8")
    short = agent_lookup.short_name(str(path))
    if short == str(path):
        with pytest.raises(agent_lookup.CommandLineRefused):
            agent_lookup.start_argv([str(path), "--", "hello there"], {}, "win32")
    else:
        assert agent_lookup.start_argv([str(path), "--", "hello there"], {}, "win32") == ["cmd.exe", "/c", short, "--", "hello there"]


def test_other_programs_start_directly_on_windows(tmp_path):
    assert agent_lookup.start_argv([str(tmp_path / "agent.exe"), "--", "a & b"], {}, "win32") == [str(tmp_path / "agent.exe"), "--", "a & b"]


PNPM_SHIM = (
    '@SETLOCAL\r\n@IF NOT DEFINED NODE_PATH (\r\n  @SET "NODE_PATH=C:\\pnpm\\global\\5\\node_modules"\r\n) ELSE (\r\n'
    '  @SET "NODE_PATH=%NODE_PATH%;C:\\pnpm\\global\\5\\node_modules"\r\n)\r\n@IF EXIST "%~dp0\\node.exe" (\r\n'
    '  "%~dp0\\node.exe"  "%~dp0\\global\\5\\node_modules\\agent\\cli.js" %*\r\n) ELSE (\r\n'
    '  @SET PATHEXT=%PATHEXT:;.JS;=;%\r\n  node  "%~dp0\\global\\5\\node_modules\\agent\\cli.js" %*\r\n)\r\n'
)


@pytest.mark.parametrize("name", ["agent.CMD", "agent.Cmd", "agent.cmd.", "agent.cmd ", "agent.cmd::$DATA"])
def test_a_shim_named_in_any_letter_case_or_with_trailing_dots_spaces_or_stream_is_followed(shim, name):
    folder = shim.parent
    assert agent_lookup.plain_name(str(folder / name)) == "agent.cmd"
    assert agent_lookup.batch_file(str(folder / name))
    text = 'fix "this" & that'
    assert agent_lookup.start_argv([str(shim), "-p", text], {"COMSPEC": "cmd.exe"}, "win32")[-1] == text


def test_a_pnpm_shim_starts_its_script_with_the_node_beside_it(tmp_path):
    shim = tmp_path / "agent.cmd"
    shim.write_text(PNPM_SHIM, encoding="utf-8")
    script = tmp_path / "global" / "5" / "node_modules" / "agent" / "cli.js"
    script.parent.mkdir(parents=True)
    script.write_text("", encoding="utf-8")
    (tmp_path / "node.exe").write_bytes(b"")
    text = 'Chat prompt with "quotes" and 100%'
    assert agent_lookup.start_argv([str(shim), "-p", "--", text], {"COMSPEC": "cmd.exe"}, "win32") == [str(tmp_path / "node.exe"), str(script), "-p", "--", text]


def test_a_spaced_program_path_with_an_empty_or_spaced_word_after_it_is_refused(tmp_path):
    folder = tmp_path / "with space"
    folder.mkdir()
    path = folder / "agent.bat"
    path.write_text("@echo off\r\n", encoding="utf-8")
    short = agent_lookup.short_name(str(path))
    for word in ("", "two words"):
        if short == str(path):
            with pytest.raises(agent_lookup.CommandLineRefused, match="standard input or a file"):
                agent_lookup.start_argv([str(path), word], {"COMSPEC": "cmd.exe"}, "win32")
        else:
            assert agent_lookup.start_argv([str(path), word], {"COMSPEC": "cmd.exe"}, "win32") == ["cmd.exe", "/c", short, word]
    with pytest.raises(agent_lookup.CommandLineRefused):
        agent_lookup.cmd_safe([str(tmp_path / "a&b" / "agent.bat"), "--version"])
