import os
from pathlib import Path

from app.core import config, prefs

SETTING = "agentFolders"
AGENT_FOLDER = "Agent"
MAX_FOLDERS = 50
PATH_KEYS = frozenset({"path", "paths", "folder", "dir", "directory", "destination", "dest", "backup", "parent", "file", "files", "cmyk_profile"})
FOLDERS_REFUSED = f"{SETTING} is a list of at most {MAX_FOLDERS} absolute folder paths"


class RelativePath(ValueError):
    pass


def agent_dir() -> Path:
    folder = config.data_dir() / AGENT_FOLDER
    folder.mkdir(parents=True, exist_ok=True)
    if os.name != "nt":
        os.chmod(folder, 0o700)
    return folder


def valid_folders(value) -> bool:
    return isinstance(value, list) and len(value) <= MAX_FOLDERS and all(isinstance(f, str) and f.strip() and os.path.isabs(os.path.expanduser(f)) for f in value)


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


def absolute(value: str, key: str) -> Path:
    raw = os.path.expanduser(value.strip())
    if not os.path.isabs(raw):
        raise RelativePath(f"{key} must be an absolute path; {value!r} is relative")
    return Path(raw)


def named(args, top: bool = True) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    if isinstance(args, dict):
        for key, value in args.items():
            if key in PATH_KEYS and isinstance(value, str) and value.strip():
                found.append((key, value))
            elif key in PATH_KEYS and isinstance(value, list):
                found.extend((key, v) for v in value if isinstance(v, str) and v.strip())
            elif (key == "sameAsOriginal" and value is True) or (key == "subfolder" and isinstance(value, str) and ".." in value.replace("\\", "/").split("/")):
                found.append((key, str(value)))
            elif isinstance(value, (dict, list)):
                found.extend(named(value, False))
    elif isinstance(args, list):
        for value in args:
            found.extend(named(value, False))
    return found


def outside(args: dict) -> list[str]:
    folders = granted()
    away: list[str] = []
    for key, value in named(args):
        if key in ("sameAsOriginal", "subfolder"):
            away.append("the photos' own folders (sameAsOriginal)" if key == "sameAsOriginal" else f"a subfolder that leaves its folder ({value})")
            continue
        path = absolute(value, key)
        if not inside(path, folders):
            away.append(os.path.realpath(path))
    return away
