import os
import re
from pathlib import Path

from app.core import config, prefs

SETTING = "agentFolders"
AGENT_FOLDER = "Agent"
MAX_FOLDERS = 50
PATH_KEYS = frozenset({"path", "paths", "folder", "dir", "directory", "destination", "dest", "backup", "parent", "file", "files", "cmyk_profile"})
FREE_TEXT = frozenset({"message", "title", "text", "query", "keywords", "caption", "description", "name", "label", "note", "notes", "comment", "headline",
                       "copyright", "credit", "instructions", "prompt", "custom", "fields"})
PROTOCOL = re.compile(r"^(file|concat|concatf|pipe|fd|data|subfile|tee|cache|async|crypto|https?|httpproxy|ftps?|sftp|tcp|udp|tls|rtmp[a-z]*|rtsp|rtp|"
                      r"srtp?|hls|gopher[a-z]*|icecast|mmsh|mmst|smb|unix|zmq|bluray|android_content|ipfs|ipns|librist|libssh|prompeg|sctp)\s*:", re.IGNORECASE)
FOLDERS_REFUSED = f"{SETTING} is a list of at most {MAX_FOLDERS} absolute folder paths, each exactly as written, with no .. parts"
BESIDE_ORIGINALS = "the photos' own folders (sameAsOriginal)"


class RelativePath(ValueError):
    pass


def agent_dir() -> Path:
    folder = config.data_dir() / AGENT_FOLDER
    folder.mkdir(parents=True, exist_ok=True)
    if os.name != "nt":
        os.chmod(folder, 0o700)
    return folder


def has_parent_part(value: str) -> bool:
    return ".." in re.split(r"[\\/]", value)


def exact_path(value) -> bool:
    return (isinstance(value, str) and bool(value) and value == value.strip() and not has_parent_part(value)
            and not PROTOCOL.match(value) and os.path.isabs(os.path.expanduser(value)))


def valid_folders(value) -> bool:
    return isinstance(value, list) and len(value) <= MAX_FOLDERS and all(exact_path(f) for f in value)


def granted() -> list[Path]:
    named = prefs.load().get(SETTING)
    extra = [Path(os.path.expanduser(f)) for f in named] if valid_folders(named) else []
    return [agent_dir(), config.exports_dir(), config.library_dir(), *extra]


def _real(path: Path) -> Path:
    return Path(os.path.realpath(path))


def inside(path: Path, folders: list[Path] | None = None) -> bool:
    target = _real(path)
    for folder in folders if folders is not None else granted():
        try:
            target.relative_to(_real(folder))
            return True
        except ValueError:
            continue
    return False


def absolute(value, key: str) -> Path:
    if not isinstance(value, str) or not value:
        raise RelativePath(f"{key} must be a full path; leave it out instead of sending it empty")
    if value != value.strip():
        raise RelativePath(f"{key} must not start or end with white space: {value!r}")
    if PROTOCOL.match(value):
        raise RelativePath(f"{key} must be a file path, not a URL or protocol: {value!r}")
    if has_parent_part(value):
        raise RelativePath(f"{key} must not contain .. parts: {value!r}")
    raw = os.path.expanduser(value)
    if not os.path.isabs(raw):
        raise RelativePath(f"{key} must be an absolute path; {value!r} is relative")
    return Path(raw)


def _plain(key: str, value) -> None:
    if key == "sameAsOriginal" and not isinstance(value, bool):
        raise RelativePath("sameAsOriginal must be true or false")
    if key == "useSubfolder" and not isinstance(value, bool):
        raise RelativePath("useSubfolder must be true or false")
    if key == "subfolder" and not (isinstance(value, str) and value == value.strip() and "/" not in value and "\\" not in value and value not in (".", "..")):
        raise RelativePath(f"subfolder must be a plain folder name with no separators or .. parts: {value!r}")
    if isinstance(value, str) and PROTOCOL.match(value):
        raise RelativePath(f"{key} must not be a URL or protocol ({value!r}); formlit takes local files only")
    if isinstance(value, str) and has_parent_part(value):
        raise RelativePath(f"{key} must not contain .. parts: {value!r}")


def named(args, key: str = "") -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    if isinstance(args, dict):
        for name, value in args.items():
            name = str(name)
            if name in FREE_TEXT:
                continue
            if name in PATH_KEYS and isinstance(value, list) and all(isinstance(v, str) for v in value):
                found.extend((name, str(absolute(v, name))) for v in value)
            elif name in PATH_KEYS and isinstance(value, str):
                found.append((name, str(absolute(value, name))))
            elif name == "sameAsOriginal" and value is True:
                found.append((name, BESIDE_ORIGINALS))
            elif isinstance(value, (dict, list)):
                found.extend(named(value, name))
            else:
                _plain(name, value)
    elif isinstance(args, list):
        for value in args:
            if isinstance(value, (dict, list)):
                found.extend(named(value, key))
            else:
                _plain(key, value)
    return found


def outside(args: dict) -> list[str]:
    folders = granted()
    away: list[str] = []
    for key, value in named(args):
        if key == "sameAsOriginal":
            away.append(value)
        elif not inside(Path(value), folders):
            away.append(os.path.realpath(value))
    return away
