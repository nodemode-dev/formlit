import hmac
import json
import os
import secrets
import sys
import threading
import time
from pathlib import Path

from app.core import config
from app.engine import agent_lookup, terminal
from app.engine.commands import CommandError, command

TOKENS: dict[str, Path | None] = {}
FILES: dict[str, list[Path]] = {}
BESIDE = ".formlit-tab"
PASTE = ("\x1b[200~", "\x1b[201~")
INAPP_HEADER = "x-formlit-inapp"
INAPP_VAR = "FORMLIT_INAPP_TOKEN"
INSTALL_LINE = "irm https://claude.ai/install.ps1 | iex" if os.name == "nt" else "curl -fsSL https://claude.ai/install.sh | bash"

KEEP_ENV = agent_lookup.KEEP_ENV
OVERRIDES = {"claude": ("FORMLIT_CLAUDE_BIN",), "codex": ("FORMLIT_CODEX_BIN",), "cursor": ("FORMLIT_CURSOR_BIN",), "antigravity": ("FORMLIT_ANTIGRAVITY_BIN",), "grok": ("FORMLIT_GROK_BIN",),
             "opencode": ("FORMLIT_OPENCODE_BIN",), "ollama": ("FORMLIT_OLLAMA_BIN",)}
agent_lookup.register("grok", "Grok Build", **{k: v for k, v in agent_lookup.PROGRAMS["grok"].items() if k != "title"})
agent_lookup.register("opencode", "OpenCode", ("opencode",), setting="opencodeBin", install="curl -fsSL https://opencode.ai/install | bash",
                      install_windows="npm install -g opencode-ai", home=(".opencode/bin",), windows=("home:.opencode/bin", "roaming:npm"))
agent_lookup.register("ollama", "Ollama", ("ollama",), setting="ollamaBin", install="curl -fsSL https://ollama.com/install.sh | sh",
                      install_windows="irm https://ollama.com/install.ps1 | iex", windows=("local:Programs/Ollama",),
                      mac_files=("Ollama.app/Contents/Resources/ollama",))
SHELL_WAIT = 10.0
CHECK_WAIT = 15.0
NOTE = ("You are Claude Code running in the terminal dock inside formlit, the photo library and raw developer open on this computer. "
        "Work on photos with the formlit MCP server's tools: start with get_catalog, then find_photos for ids, and look with get_preview before and after a change. "
        "They act on the catalog open in the window, the person sees every change happen, and each change is one undo step. "
        "Use the formlit-driving skill when it is available.")
_cache: dict = {"at": 0.0, "value": None}


def child_env(path: str | None = None) -> dict:
    front = [] if os.name == "nt" or getattr(sys, "frozen", False) else [config.REPO_DIR]
    return agent_lookup.child_env(path, base=terminal.base_env(), front=front, shell_timeout=SHELL_WAIT)


def _pref(key: str) -> str:
    from app.core import prefs
    value = prefs.load().get(key)
    return value.strip() if isinstance(value, str) else ""


def _runnable(path: str) -> bool:
    p = Path(path).expanduser()
    return p.is_file() and os.access(p, os.X_OK)


def setting(kind: str) -> str | None:
    key = agent_lookup.PROGRAMS.get(kind, {}).get("setting")
    return _pref(key) if key else None


def otherwise(kind: str) -> str:
    return "give its path in Preferences" if kind in agent_lookup.PROGRAMS else ""


def located(kind: str, fresh: bool = False) -> agent_lookup.Found:
    found = agent_lookup.find(kind, setting=setting(kind), override_vars=OVERRIDES.get(kind, ()), shell_timeout=SHELL_WAIT, fresh=fresh)
    return agent_lookup.check(found, child_env(found.path), CHECK_WAIT, fresh)


def usable(kind: str) -> agent_lookup.Found:
    found = located(kind)
    return found if found.state == "runs" else located(kind, fresh=True)


def said(found: agent_lookup.Found) -> str:
    return agent_lookup.sentence(found, agent_lookup.install(found.program), otherwise(found.program))


def cli() -> str | None:
    return located("claude").path


def info(fresh: bool = False) -> dict:
    if not fresh and _cache["value"] is not None and time.time() - _cache["at"] < 60:
        return _cache["value"]
    _cache["value"], _cache["at"] = agent_lookup.answer(located("claude", fresh), INSTALL_LINE, otherwise("claude")), time.time()
    return _cache["value"]


def issue() -> tuple[str, str]:
    token = secrets.token_urlsafe(32)
    folder = config.data_dir() / "AgentTokens"
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = folder / f"mcp-{secrets.token_hex(8)}.json"
    body = json.dumps({"mcpServers": {"formlit_tab": {"type": "http", "url": config.engine_url() + "/mcp", "headers": {"x-formlit-inapp": token}}}})
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(body)
    TOKENS[token] = path
    return token, str(path)


def issue_env() -> str:
    token = secrets.token_urlsafe(32)
    TOKENS[token] = None
    return token


def revoke(token: str) -> None:
    path = TOKENS.pop(token, None)
    for gone in ([path] if path is not None else []) + FILES.pop(token, []):
        try:
            gone.unlink()
            if gone.parent.name == BESIDE:
                gone.parent.rmdir()
        except OSError:
            pass


def _private_file(path: Path, text: str) -> Path:
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(text)
    return path


def note_file(token: str, text: str = NOTE) -> str:
    folder = config.data_dir() / "AgentTokens"
    folder.mkdir(mode=0o700, parents=True, exist_ok=True)
    path = _private_file(folder / f"note-{secrets.token_hex(8)}.txt", text)
    FILES.setdefault(token, []).append(path)
    return str(path)


def spaced(word: str) -> bool:
    return any(c in word for c in " \t")


def beside(folder: Path, token: str, *paths: str) -> list[str]:
    home = folder / BESIDE
    home.mkdir(mode=0o700, exist_ok=True)
    out = []
    for path in paths:
        source = Path(path) if Path(path).is_absolute() else folder / path
        copy = _private_file(home / f"{secrets.token_hex(8)}{source.suffix}", source.read_text(encoding="utf-8"))
        FILES.setdefault(token, []).append(copy)
        out.append(os.path.join(BESIDE, copy.name))
    return out


def windows_words(path: str, mcp_file: str, token: str, folder: Path, text: str = NOTE) -> tuple[str, str, str]:
    note = note_file(token, text)
    path, mcp_file, note = agent_lookup.short_name(path), agent_lookup.short_name(mcp_file), agent_lookup.short_name(note)
    if spaced(mcp_file) or spaced(note):
        mcp_file, note = beside(folder, token, mcp_file, note)
    return path, mcp_file, note


def type_when_ready(session: terminal.Session, text: str, limit: float = 45.0) -> None:
    def wait() -> None:
        started, seen, still = time.time(), "", 0.0
        while session.alive and time.time() - started < limit:
            time.sleep(0.3)
            now = session.scrollback()[-2000:]
            still = still + 0.3 if now and now == seen else 0.0
            seen = now
            if still >= 1.5:
                terminal.write(session.id, PASTE[0] + text + PASTE[1] + "\r")
                return
    threading.Thread(target=wait, name=f"first-message-{session.id}", daemon=True).start()


def is_inapp(value) -> bool:
    if not isinstance(value, str) or not value:
        return False
    return any(hmac.compare_digest(value.encode("utf-8"), t.encode("utf-8")) for t in list(TOKENS))


def workdir() -> Path:
    raw = _pref("claudeFolder") or os.environ.get("FORMLIT_AGENT_DIR", "").strip()
    folder = Path(raw).expanduser() if raw else config.data_dir() / "Agent"
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError as e:
        raise CommandError(f"Claude Code cannot start in {folder}: {e.strerror or e}; choose another folder in Preferences, AI agents", 400) from None
    return folder


def argv(path: str, prompt: str | None, resume: str | None, mcp_file: str, note: str | None = None) -> list[str]:
    cmd = [path, "--mcp-config", mcp_file, "--allowedTools", "mcp__formlit_tab"] + (["--append-system-prompt-file", note] if note else ["--append-system-prompt", NOTE])
    if resume:
        cmd += ["--resume", resume]
    if prompt:
        cmd += ["--", prompt]
    return agent_lookup.start_argv(cmd)


def launch(path: str, prompt: str | None, resume: str | None, mcp_file: str, token: str, folder: Path) -> tuple[list[str], str | None]:
    try:
        return argv(path, prompt, resume, mcp_file), None
    except agent_lookup.CommandLineRefused:
        if not agent_lookup.windows():
            raise
    path, mcp_file, note = windows_words(path, mcp_file, token, folder)
    try:
        return argv(path, prompt, resume, mcp_file, note), None
    except agent_lookup.CommandLineRefused:
        if not prompt:
            raise
    return argv(path, None, resume, mcp_file, note), prompt


@command("claudecode.status", "Claude Code", mutates=False,
         description="Whether the Claude Code CLI is installed (its path and version), the folder it starts in, and the terminal tab it runs in when open.")
def status() -> dict:
    tab = next((s.describe() for s in terminal.SESSIONS.values() if s.kind == "claude"), None)
    chosen = _pref("claudeBin")
    note = f"{chosen} is not a program formlit can run, so it uses the one found on this computer" if chosen and not _runnable(chosen) else ""
    return info(fresh=True) | {"folder": str(workdir()), "terminal": tab, "binNote": note, "firstMessage": _pref("claudeFirstMessage")}


@command("claudecode.open", "Open Claude Code", {"prompt": {"type": "string", "description": "a first message to start the session with"},
                                                  "cols": {"type": "integer"}, "rows": {"type": "integer"}, "fresh": {"type": "boolean"},
                                                  "resume": {"type": "string", "description": "a Claude Code session id to continue, such as the Chat tab's"}}, mutates=False,
         description="Starts the person's own Claude Code sign-in in a terminal tab of formlit's dock, connected to formlit's MCP tools without the outside-agent prompt. Reuses the running tab unless fresh is true or resume names a conversation to continue. The window only.")
def open_(prompt: str | None = None, cols: int | None = None, rows: int | None = None, fresh: bool | None = None, resume: str | None = None) -> dict:
    running = next((s for s in terminal.SESSIONS.values() if s.kind == "claude" and s.alive), None)
    if running is not None and not fresh and not resume:
        if prompt:
            terminal.write(running.id, PASTE[0] + prompt + PASTE[1] + "\r")
        return running.describe()
    found = info(fresh=True)
    if not found["installed"]:
        raise CommandError(found["said"], 400)
    prompt = prompt or _pref("claudeFirstMessage") or None
    token, mcp_file = issue()
    try:
        folder = workdir()
        cmd, later = launch(found["path"], prompt, resume, mcp_file, token, folder)
        session = terminal.open_session(str(folder), cols or 100, rows or 30, "Claude Code (from Chat)" if resume else "Claude Code", cmd, child_env(found["path"]), "claude")
    except BaseException:
        revoke(token)
        raise
    session.on_close.append(lambda: revoke(token))
    if later:
        type_when_ready(session, later)
    return session.describe()
