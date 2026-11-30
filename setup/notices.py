import argparse
import hashlib
import importlib.metadata as md
import json
import os
import platform
import re
import sys
import sysconfig
from typing import Dict, List, Optional, Set, Tuple

sys.dont_write_bytecode = True

import notices_crates  # noqa: E402
import notices_vendored  # noqa: E402
from notices_text import Section, parse, render  # noqa: E402

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(REPO, "THIRD-PARTY-NOTICES.txt")
REQUIREMENTS = ("backend/requirements.txt", "backend/requirements_macos.txt")
BUILD_REQUIREMENTS = "backend/requirements_desktop.txt"
NOT_FROZEN = frozenset({"pillow-heif"})
TARGETS = (
    {"sys_platform": "darwin", "platform_system": "Darwin", "os_name": "posix", "python_version": "3.12"},
    {"sys_platform": "linux", "platform_system": "Linux", "os_name": "posix", "python_version": "3.12"},
    {"sys_platform": "win32", "platform_system": "Windows", "os_name": "nt", "python_version": "3.12"},
)
LICENCE_NAME = re.compile(r"^(licen[cs]e|copying|notice|authors|copyright)", re.IGNORECASE)
LICENCE_DIR = re.compile(r"(^|/)licen[cs]es?/", re.IGNORECASE)
CODE_SUFFIXES = (".py", ".pyc", ".pyi", ".so", ".dylib", ".pyd", ".dll")
FFMPEG_RELEASES = "https://github.com/nodemode-dev/formai-binaries/releases/tag/ffmpeg-{release}"
LGPL_URL = "https://www.gnu.org/licenses/old-licenses/lgpl-2.1.txt"
DATA = (
    ("liberation-fonts", "2.1", "OFL-1.1", "https://github.com/liberationfonts", ("shared/fonts/liberation/LICENSE",),
     "Embedded in PDF/X book files; shipped in the frozen engine with shared/."),
    ("lensfun-database", "52cf1a7b", "CC-BY-SA-3.0", "https://github.com/lensfun/lensfun",
     ("shared/lensfun/COPYING.CC_BY-SA_3.0", "shared/lensfun/SOURCE.txt"), "Unmodified copies of data/db/*.xml, shipped in the frozen engine with shared/."),
    ("demo-media", "current", "Pexels License; CC0-1.0", "https://www.pexels.com/license/",
     ("demo/CREDITS.md", "demos/develop/CREDITS.md", "demos/share/CREDITS.md"),
     "The in-app demos' photographs, selection bitmaps and music excerpt, built into the window from frontend/public/demos. "
     "The share demo's NASA basemap is not shipped."),
)
CRATE_NOTES = {
    "no-files": "The published crate carries no licence file; its SPDX licence and repository are given above.",
    "missing": ("Its source was not available in the local cargo registry where this file was generated, so its "
                "licence files are not included; the SPDX licence and repository above are from crates.io."),
}


def norm(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def _requirement_lines(rel: str):
    with open(os.path.join(REPO, rel), encoding="utf-8") as handle:
        for line in handle:
            body = line.split("#", 1)[0]
            match = re.match(r"\s*([A-Za-z0-9._-]+)(?:\[[^\]]*\])?\s*(==\s*([^\s;#]+))?", body)
            if match:
                yield norm(match.group(1)), match.group(3), ";" in body


def root_extras() -> Dict[str, Set[str]]:
    extras: Dict[str, Set[str]] = {}
    for rel in REQUIREMENTS:
        with open(os.path.join(REPO, rel), encoding="utf-8") as handle:
            for line in handle:
                match = re.match(r"\s*([A-Za-z0-9._-]+)\[([^\]]+)\]", line.split("#", 1)[0])
                if match:
                    extras.setdefault(norm(match.group(1)), set()).update(e.strip() for e in match.group(2).split(","))
    return extras


def requirement_roots() -> Dict[str, Optional[str]]:
    roots: Dict[str, Optional[str]] = {}
    for rel in REQUIREMENTS:
        for name, pin, marked in _requirement_lines(rel):
            if name in NOT_FROZEN:
                continue
            if pin and not marked:
                roots[name] = pin
            else:
                roots.setdefault(name, None)
    return roots


def bootloader_pin() -> Optional[str]:
    return next((pin for name, pin, _marked in _requirement_lines(BUILD_REQUIREMENTS) if name == "pyinstaller"), None)


def _wanted(requirement: str, extras: Set[str] = frozenset()) -> Optional[str]:
    spec, _, marker = requirement.partition(";")
    if "extra" in marker and not extras:
        return None
    if marker.strip():
        try:
            from packaging.markers import Marker

            parsed = Marker(marker.strip())
            targets = [{**target, "extra": extra} for target in TARGETS for extra in (extras or {""})]
            if not any(parsed.evaluate(target) for target in targets):
                return None
        except Exception:
            if "extra" in marker:
                return None
    match = re.match(r"\s*([A-Za-z0-9._-]+)", spec)
    name = norm(match.group(1)) if match else None
    return None if name in NOT_FROZEN else name


def python_closure(roots: Dict[str, Optional[str]], missing: Optional[Set[str]] = None) -> Dict[str, md.Distribution]:
    found: Dict[str, md.Distribution] = {}
    queue = list(roots)
    extras = root_extras()
    while queue:
        name = queue.pop()
        if name in found:
            continue
        try:
            dist = md.distribution(name)
        except md.PackageNotFoundError:
            if missing is not None:
                missing.add(name)
            continue
        found[name] = dist
        wanted = (_wanted(req, extras.get(name, set()) if name in roots else set()) for req in dist.requires or [])
        queue.extend(dep for dep in wanted if dep and dep not in found)
    return found


def _python_files(dist: md.Distribution) -> List[Tuple[str, str]]:
    picked, seen = [], set()
    for path in sorted(dist.files or [], key=str):
        text = str(path).replace("\\", "/")
        base = text.rsplit("/", 1)[-1]
        if text.endswith(CODE_SUFFIXES) or not (LICENCE_NAME.match(base) or LICENCE_DIR.search(text)):
            continue
        try:
            body = dist.locate_file(path).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        digest = hashlib.sha256(body.encode()).hexdigest()
        if digest not in seen:
            seen.add(digest)
            picked.append((text, body))
    return picked


def _python_licence(dist: md.Distribution) -> str:
    meta = dist.metadata
    for value in (meta.get("License-Expression"), meta.get("License")):
        if value and len(value) < 120 and "\n" not in value.strip():
            return value.strip()
    classifiers = [c.rsplit("::", 1)[-1].strip() for c in meta.get_all("Classifier") or [] if c.startswith("License ::")]
    return ", ".join(classifiers) or "see the licence text"


def _python_source(dist: md.Distribution) -> str:
    meta = dist.metadata
    urls = [u.split(",", 1)[-1].strip() for u in meta.get_all("Project-URL") or []]
    return meta.get("Home-page") or (urls[0] if urls else f"https://pypi.org/project/{dist.metadata['Name']}/")


def python_section(name: str, dist: md.Distribution, kind: str = "python", note: str = "") -> Section:
    files = _python_files(dist)
    vendored = None if files else notices_vendored.section_files(kind, name, dist.version)
    if vendored:
        files, note = vendored[0], note or vendored[1]
    note = note or ("" if files else "The distribution carries no licence file; its licence is given above.")
    return Section(kind, name, dist.version, _python_licence(dist), _python_source(dist), files, note)


def runtime_section() -> Section:
    path = os.path.join(sysconfig.get_paths()["stdlib"], "LICENSE.txt")
    files = [("LICENSE.txt", open(path, encoding="utf-8").read())] if os.path.isfile(path) else []
    note = "" if files else "The interpreter's LICENSE.txt was not available where this file was generated."
    return Section("runtime", "python", platform.python_version(), "PSF-2.0", "https://www.python.org/", files, note)


BOOTLOADER_NOTE = ("PyInstaller is the build tool that freezes the engine; only its bootloader and runtime support code "
                   "ship inside the engine binary, under the bootloader exception in the licence text below.")


def bootloader_section(previous: List[Section]) -> Optional[Section]:
    pin = bootloader_pin()
    try:
        dist = md.distribution("pyinstaller")
        if pin is None or dist.version == pin:
            return python_section("pyinstaller", dist, "bootloader", BOOTLOADER_NOTE)
    except md.PackageNotFoundError:
        pass
    kept = next((s for s in previous if s.kind == "bootloader" and s.version == pin), None)
    if kept:
        print(f"kept from the previous file (not installed here): pyinstaller {pin}", file=sys.stderr)
    else:
        print(f"pyinstaller {pin} is not installed here and has no previous section", file=sys.stderr)
    return kept


def npm_production(lock_path: str) -> List[Tuple[str, dict]]:
    with open(lock_path, encoding="utf-8") as handle:
        packages = json.load(handle)["packages"]
    return sorted((path.split("node_modules/")[-1], meta) for path, meta in packages.items()
                  if path.startswith("node_modules/") and not meta.get("dev") and not meta.get("devOptional"))


def npm_sections() -> List[Section]:
    sections = []
    for name, meta in npm_production(os.path.join(REPO, "frontend", "package-lock.json")):
        folder = os.path.join(REPO, "frontend", "node_modules", name)
        files = []
        if os.path.isdir(folder):
            for base in sorted(os.listdir(folder)):
                if LICENCE_NAME.match(base) and os.path.isfile(os.path.join(folder, base)):
                    files.append((base, open(os.path.join(folder, base), encoding="utf-8", errors="replace").read()))
        note = "" if files else "Its licence file was not available where this file was generated (run npm ci first)."
        sections.append(Section("npm", name, meta["version"], meta.get("license", "unknown here"),
                                meta.get("resolved", f"https://www.npmjs.com/package/{name}"), files, note))
    return sections


def crate_sections(offline: bool) -> List[Section]:
    tauri = os.path.join(REPO, "src-tauri")
    metadata = notices_crates.cargo_metadata(tauri, offline)
    sections = []
    for crate in notices_crates.locked_crates(tauri):
        info = notices_crates.describe(crate, metadata)
        files, note = info["files"], CRATE_NOTES.get(info["state"], "")
        vendored = notices_vendored.section_files("crate", *crate) if info["state"] == "no-files" else None
        if vendored:
            files, note = vendored
        sections.append(Section("crate", crate[0], crate[1], info["licence"], info["source"], files, note))
    return sections


def data_sections() -> List[Section]:
    sections = []
    for name, version, licence, source, paths, note in DATA:
        files = [(rel, open(os.path.join(REPO, rel), encoding="utf-8").read()) for rel in paths]
        sections.append(Section("data", name, version, licence, source, files, note))
    return sections


def ffmpeg_release() -> str:
    with open(os.path.join(REPO, "backend", "app", "ffmpeg_record.py"), encoding="utf-8") as handle:
        return re.search(r'^RELEASE = "([^"]+)"', handle.read(), re.M).group(1)


def ffmpeg_section() -> Section:
    release = ffmpeg_release()
    url = FFMPEG_RELEASES.format(release=release)
    note = (f"Not bundled. When no ffmpeg is found the engine downloads this LGPL build (--disable-gpl --disable-nonfree; "
            f"libopus and libvpx BSD-3-Clause) from {url}. That release carries its own THIRD-PARTY-NOTICES.txt, the "
            f"LGPL-2.1 licence text and the source code; the LGPL-2.1 text is also at {LGPL_URL}. An ffmpeg already "
            "installed is used instead and keeps its own licence.")
    return Section("binary", "ffmpeg", release, "LGPL-2.1-or-later", url, [], note)


def _previous() -> List[Section]:
    if not os.path.isfile(OUT):
        return []
    with open(OUT, encoding="utf-8") as handle:
        return parse(handle.read())


def generate(offline: bool) -> List[Section]:
    missing: Set[str] = set()
    previous = _previous()
    closure = python_closure(requirement_roots(), missing)
    for name in sorted(missing):
        print(f"required on some platform but not installed here: {name}", file=sys.stderr)
    current = [python_section(name, dist) for name, dist in sorted(closure.items())]
    kept = [s for s in previous if s.kind == "python" and s.name not in closure and s.name in missing]
    for section in kept:
        print(f"kept from the previous file (not installed here): {section.name} {section.version}", file=sys.stderr)
    bootloader = bootloader_section(previous)
    return [runtime_section(), *current, *kept, *([bootloader] if bootloader else []), *npm_sections(),
            *crate_sections(offline), *data_sections(), ffmpeg_section()]


def check() -> List[str]:
    if not os.path.isfile(OUT):
        return [f"{os.path.relpath(OUT, REPO)} is missing"]
    sections = _previous()
    listed = {(s.kind, s.name, s.version) for s in sections}
    python = {name: version for kind, name, version in listed if kind == "python"}
    problems: List[str] = []
    roots = requirement_roots()
    for name, pin in roots.items():
        if pin and python.get(name) != pin:
            problems.append(f"python {name} {pin} is pinned but the notices list {python.get(name)}")
    for name, dist in python_closure(roots).items():
        if name not in python:
            problems.append(f"python {name} {dist.version} ships but has no notice")
    problems += _compare("npm", {(n, m["version"]) for n, m in npm_production(os.path.join(REPO, "frontend", "package-lock.json"))}, listed)
    problems += _compare("crate", set(notices_crates.locked_crates(os.path.join(REPO, "src-tauri"))), listed)
    problems += _compare("bootloader", {("pyinstaller", bootloader_pin())}, listed)
    problems += _compare("data", {(name, version) for name, version, *_rest in DATA}, listed)
    problems += _compare("binary", {("ffmpeg", ffmpeg_release())}, listed)
    problems += _stale_data(sections)
    problems += _stale_vendored(sections)
    if not any(kind == "runtime" for kind, _name, _version in listed):
        problems.append("the Python runtime has no notice")
    return problems


def _compare(kind: str, expected: Set[Tuple[str, str]], listed: Set[Tuple[str, str, str]]) -> List[str]:
    have = {(name, version) for k, name, version in listed if k == kind}
    return ([f"{kind} {n} {v} ships but has no notice" for n, v in sorted(expected - have)]
            + [f"{kind} {n} {v} has a notice but no longer ships" for n, v in sorted(have - expected)])


def _stale_data(sections: List[Section]) -> List[str]:
    written = {(s.name, name): body for s in sections if s.kind == "data" for name, body in s.files}
    return [f"data {current.name}: {name} changed since the notices were written"
            for current in data_sections() for name, body in current.files
            if written.get((current.name, name), body).rstrip("\n") != body.rstrip("\n")]


def _stale_vendored(sections: List[Section]) -> List[str]:
    problems = []
    for section in sections:
        expected = notices_vendored.texts(section.kind, section.name, section.version)
        written = {name: body.rstrip("\n") for name, body in section.files}
        if expected and any(written.get(name) != body.rstrip("\n") for name, body in expected):
            problems.append(f"{section.kind} {section.name} {section.version}: setup/licence_texts changed since the notices were written")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser(description="Write or check THIRD-PARTY-NOTICES.txt")
    parser.add_argument("--check", action="store_true", help="fail when the file does not cover what ships")
    parser.add_argument("--offline", action="store_true", help="pass --offline to cargo metadata")
    parser.add_argument("--extra-site", action="append", default=[], metavar="DIR",
                        help="also read installed metadata from DIR (unpacked wheels for another platform), after this environment")
    args = parser.parse_args()
    sys.path.extend(os.path.abspath(path) for path in args.extra_site)
    if args.check:
        problems = check()
        print("\n".join(problems) or "third-party notices cover everything that ships")
        return 1 if problems else 0
    text = render(generate(args.offline))
    with open(OUT, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    print(f"wrote {os.path.relpath(OUT, REPO)} ({len(text) // 1024} KiB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
