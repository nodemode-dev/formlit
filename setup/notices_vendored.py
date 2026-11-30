import os
import re
from typing import List, Optional, Tuple

HERE = os.path.dirname(os.path.abspath(__file__))
FOLDER = os.path.join(HERE, "licence_texts")
FILE_URL = re.compile(r"^\s+\S+: (https?://\S+)$")
WHAT = {"crate": "The published crate", "python": "The distribution"}


def folder(kind: str, name: str, version: str) -> str:
    return os.path.join(FOLDER, kind, f"{name}-{version}")


def _read(path: str) -> str:
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def texts(kind: str, name: str, version: str) -> List[Tuple[str, str]]:
    root = folder(kind, name, version)
    if not os.path.isdir(root):
        return []
    names = sorted(n for n in os.listdir(root) if n != "SOURCE.txt" and os.path.isfile(os.path.join(root, n)))
    rel = os.path.relpath(root, os.path.dirname(HERE)).replace(os.sep, "/")
    return [(f"{rel}/{n}", _read(os.path.join(root, n))) for n in [*names, "SOURCE.txt"]
            if os.path.isfile(os.path.join(root, n))]


def note(kind: str, source: str) -> str:
    lines = source.splitlines()
    head = f"{WHAT.get(kind, 'The package')} carries no licence file"
    if lines and lines[0].startswith("reconstructed"):
        declared = next((l.split(": ", 1)[1] for l in lines if l.startswith("Declared licence: ")), "its SPDX licence")
        standard = next((l.split(": ", 1)[1] for l in lines if l.startswith("Standard text: ")), "the SPDX list")
        return (f"{head} and none exists upstream; the text below is reconstructed from the SPDX {declared} text "
                f"({standard}), with the holders named in the package metadata.")
    urls = [m.group(1) for m in map(FILE_URL.match, lines) if m]
    what = "texts below are the upstream licence files" if len(urls) > 1 else "text below is the upstream licence file"
    return f"{head}; the {what} at {', '.join(urls) or 'its repository'}."


def section_files(kind: str, name: str, version: str) -> Optional[Tuple[List[Tuple[str, str]], str]]:
    files = texts(kind, name, version)
    source = next((body for path, body in files if path.endswith("/SOURCE.txt")), None)
    if not files or source is None:
        return None
    return files, note(kind, source)
