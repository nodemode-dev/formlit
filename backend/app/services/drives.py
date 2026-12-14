"""Where a path lives: its drive or volume, the file system on it, whether formlit can write there, and a plain sentence
when the system refuses. One module for macOS (/Volumes), Windows (drive letters and network shares) and Linux
(/media, /run/media, /mnt and any other mount point)."""
import errno
import os
import platform
import re
import subprocess
import threading
import time
import uuid
from pathlib import Path, PureWindowsPath

SYSTEM = platform.system()
NETWORK = {"smbfs", "afpfs", "nfs", "nfs4", "cifs", "smb3", "smb2", "webdav", "davfs", "fuse.sshfs", "sshfs", "9p", "fuse.rclone", "ftp", "fuse.s3fs"}
WAL_SAFE = {"apfs", "hfs", "ext2", "ext3", "ext4", "xfs", "btrfs", "zfs", "f2fs", "tmpfs", "overlay", "bcachefs", "jfs", "ntfs", "refs"}
FAT = {"exfat", "msdos", "vfat", "fat", "fat32", "fat16"}
NTFS_ON_UNIX = {"ntfs", "fuseblk", "ntfs3", "ufsd_ntfs", "tuxera_ntfs", "fusefs"}
DRIVE_REMOVABLE, DRIVE_FIXED, DRIVE_REMOTE, DRIVE_CDROM = 2, 3, 4, 5
FILE_READ_ONLY_VOLUME = 0x00080000
MOUNT_TTL = 2.0
_mounts: tuple[float, list[dict]] = (0.0, [])
_mounts_lock = threading.Lock()
_quiet = False


def _windows_quiet() -> None:
    """A card reader slot with no card, or a disconnected network drive, otherwise opens a "There is no disk in the
    drive" box on the engine's behalf; the engine has no window, so the box would wait unseen."""
    global _quiet
    if _quiet or os.name != "nt":
        return
    try:
        import ctypes
        ctypes.windll.kernel32.SetErrorMode(0x0001 | 0x8000)
    except (AttributeError, OSError):
        pass
    _quiet = True


def windows_letters() -> list[str]:
    _windows_quiet()
    try:
        import ctypes
        mask = int(ctypes.windll.kernel32.GetLogicalDrives())
    except (AttributeError, OSError):
        return []
    return [chr(65 + i) for i in range(26) if mask >> i & 1]


def _windows_volume(root: str) -> dict:
    _windows_quiet()
    out = {"label": "", "filesystem": "", "readOnly": False, "kind": 0, "serial": ""}
    try:
        import ctypes
        from ctypes import wintypes
        k32 = ctypes.windll.kernel32
        out["kind"] = int(k32.GetDriveTypeW(ctypes.c_wchar_p(root)))
        label, fs = ctypes.create_unicode_buffer(261), ctypes.create_unicode_buffer(261)
        serial, longest, flags = wintypes.DWORD(), wintypes.DWORD(), wintypes.DWORD()
        if k32.GetVolumeInformationW(ctypes.c_wchar_p(root), label, 261, ctypes.byref(serial), ctypes.byref(longest), ctypes.byref(flags), fs, 261):
            out.update(label=label.value, filesystem=fs.value.lower(), readOnly=bool(flags.value & FILE_READ_ONLY_VOLUME), serial=f"{serial.value:08X}")
    except (AttributeError, OSError):
        pass
    return out


def _windows_root(path: str) -> str:
    """The drive or share a Windows path is on: E:\\ for E:\\Photos, \\\\server\\share\\ for a share, and the folder
    a volume is mounted at when it is mounted into a folder."""
    try:
        import ctypes
        buf = ctypes.create_unicode_buffer(1024)
        if ctypes.windll.kernel32.GetVolumePathNameW(ctypes.c_wchar_p(path), buf, 1024):
            return buf.value
    except (AttributeError, OSError):
        pass
    anchor = PureWindowsPath(path).anchor
    return anchor if anchor.endswith("\\") else anchor + "\\"


def _unescape(field: str) -> str:
    return re.sub(r"\\([0-7]{3})", lambda m: chr(int(m.group(1), 8)), field)


def _read_mounts() -> list[dict]:
    rows: list[dict] = []
    if SYSTEM == "Linux":
        try:
            text = Path("/proc/self/mounts").read_text(encoding="utf-8", errors="replace")
        except OSError:
            return rows
        for line in text.splitlines():
            parts = line.split()
            if len(parts) < 4:
                continue
            opts = parts[3].split(",")
            rows.append({"device": _unescape(parts[0]), "mount": _unescape(parts[1]), "filesystem": parts[2].lower(), "readOnly": "ro" in opts,
                         "network": parts[2].lower() in NETWORK or parts[0].startswith("//")})
    elif SYSTEM == "Darwin":
        try:
            text = subprocess.run(["/sbin/mount"], capture_output=True, text=True, timeout=3).stdout
        except (OSError, subprocess.SubprocessError):
            return rows
        for line in text.splitlines():
            m = re.match(r"^(.+?) on (.+) \(([^()]*)\)$", line)
            if not m:
                continue
            flags = [f.strip() for f in m.group(3).split(",")]
            fs = flags[0].lower() if flags else ""
            rows.append({"device": m.group(1), "mount": m.group(2), "filesystem": fs, "readOnly": "read-only" in flags,
                         "network": fs in NETWORK or "local" not in flags})
    rows.sort(key=lambda r: len(r["mount"]), reverse=True)
    return rows


def mounts() -> list[dict]:
    global _mounts
    with _mounts_lock:
        at, rows = _mounts
        if time.monotonic() - at > MOUNT_TTL:
            rows = _read_mounts()
            _mounts = (time.monotonic(), rows)
        return rows


def _parked(p: Path) -> tuple[str, str] | None:
    """A path on a volume that is not mounted now: (the mount point it would have, the volume's name)."""
    parts = p.parts
    if SYSTEM == "Darwin" and len(parts) > 2 and parts[1] == "Volumes":
        return str(Path(*parts[:3])), parts[2]
    if SYSTEM == "Linux":
        if len(parts) > 3 and parts[1] == "media":
            return str(Path(*parts[:4])), parts[3]
        if len(parts) > 4 and parts[1] == "run" and parts[2] == "media":
            return str(Path(*parts[:5])), parts[4]
    return None


def nearest(p: Path) -> Path | None:
    """The deepest folder of p that exists, or None when even its drive is gone."""
    q = p
    while True:
        try:
            if q.exists():
                return q
        except OSError:
            pass
        if q.parent == q:
            return None
        q = q.parent


def _name(mount: str) -> str:
    if mount in ("/", ""):
        return "Macintosh HD" if SYSTEM == "Darwin" else "File System"
    return Path(mount).name or mount


def info(path: str | Path) -> dict:
    """The volume a path is on, whether or not the path exists yet."""
    raw = str(path)
    if os.name == "nt":
        p = Path(raw)
        if not p.anchor:
            p = Path.cwd() / p
        root = _windows_root(str(p)) if nearest(p) else (p.anchor if p.anchor.endswith("\\") else p.anchor + "\\")
        online = os.path.exists(root)
        v = _windows_volume(root) if online else {"label": "", "filesystem": "", "readOnly": False, "kind": 0, "serial": ""}
        letter = root.rstrip("\\")
        name = f"{v['label']} ({letter})" if v["label"] and len(letter) == 2 else (v["label"] or ("Local Disk (" + letter + ")" if len(letter) == 2 else letter))
        return {"mount": root, "name": name, "filesystem": v["filesystem"], "readOnly": v["readOnly"], "network": v["kind"] == DRIVE_REMOTE or root.startswith("\\\\"),
                "removable": v["kind"] == DRIVE_REMOVABLE, "online": online, "serial": v["serial"]}
    p = Path(raw).expanduser()
    if not p.is_absolute():
        p = Path.cwd() / p
    parked = _parked(p)
    if parked and not os.path.ismount(parked[0]):
        return {"mount": parked[0], "name": parked[1], "filesystem": "", "readOnly": False, "network": False, "removable": True, "online": False, "serial": ""}
    text = str(p)
    rows = mounts()
    for row in rows:
        m = row["mount"]
        if text == m or text.startswith(m.rstrip("/") + "/"):
            if m == "/" and SYSTEM == "Darwin":
                row = next((r for r in rows if r["mount"] == "/System/Volumes/Data"), row)
            return {"mount": m, "name": _name(m), "filesystem": row["filesystem"], "readOnly": row["readOnly"], "network": row["network"],
                    "removable": m != "/" and (m.startswith(("/Volumes/", "/media/", "/run/media/", "/mnt/"))), "online": True, "serial": ""}
    return {"mount": "/", "name": _name("/"), "filesystem": "", "readOnly": False, "network": False, "removable": False, "online": True, "serial": ""}


def journal_mode(path: str | Path) -> str:
    """SQLite's write-ahead log needs shared memory that network shares and FAT-family drives do not give reliably,
    so a catalog there keeps the older rollback journal. Everything else gets the faster write-ahead log."""
    v = info(path)
    if v["network"] or v["filesystem"] in FAT:
        return "delete"
    return "wal" if not v["filesystem"] or v["filesystem"] in WAL_SAFE else "delete"


def _platform_ntfs(v: dict) -> bool:
    return SYSTEM != "Windows" and v["filesystem"] in NTFS_ON_UNIX


def explain(exc: BaseException, path: str | Path | None = None) -> str:
    """One sentence a person can act on, for a file system error on any of the three systems."""
    where = str(path or getattr(exc, "filename", "") or "")
    code = getattr(exc, "errno", None)
    win = getattr(exc, "winerror", None)
    try:
        v = info(where) if where else None
    except OSError:
        v = None
    drive = v["name"] if v else "the drive"
    if v and not v["online"]:
        return f"The drive {drive} is not connected, so formlit cannot reach {where}. Connect it and try again."
    if win in (21, 1005):
        return f"{drive} is not ready: a card reader with no card in it, or a drive still starting up. Insert the card or wait a moment, then try again."
    if win in (53, 64, 67, 1222):
        return f"The network location {where} cannot be reached. Check that the share is connected, then try again."
    if code == errno.EROFS or win == 19 or (v and v["readOnly"] and code in (errno.EPERM, errno.EACCES, errno.EROFS, None)):
        if v and _platform_ntfs(v) and SYSTEM == "Darwin":
            return (f"{drive} is formatted as NTFS (a Windows format), which macOS can read but not write, so formlit cannot save to {where}. "
                    "Use a drive formatted as APFS or exFAT (exFAT also works with Windows). Disk Utility can reformat a drive, which erases it.")
        if v and _platform_ntfs(v) and SYSTEM == "Linux":
            return (f"{drive} is an NTFS drive that Linux mounted read-only, usually because Windows did not shut down fully (Fast Startup). "
                    "Shut Windows down fully, or run ntfsfix on the drive, then connect it again.")
        if win == 19 or SYSTEM == "Windows":
            return f"{drive} is write-protected, so formlit cannot save to {where}. On an SD card, slide the lock switch up; otherwise choose another drive."
        return f"{drive} is read-only, so formlit cannot save to {where}. On an SD card, slide the lock switch up; otherwise choose a drive or folder you can write to."
    if code in (errno.EPERM, errno.EACCES) or win == 5:
        if SYSTEM == "Darwin":
            network = bool(v and v["network"])
            setting = "Network Volumes" if network else "Removable Volumes" if where.startswith("/Volumes/") else "the folder it is in"
            return (f"macOS has not given FormLit access to {where}. Open System Settings, Privacy and Security, Files and Folders, "
                    f"find FormLit and turn on {setting} (Full Disk Access also works), then try again. Running from source, allow the terminal app instead.")
        if SYSTEM == "Windows":
            return (f"Windows refused access to {where}. Choose a folder you can write to, such as one at the top of the drive or in your user folder. "
                    "If Controlled folder access is on in Windows Security, allow FormLit there.")
        return (f"You do not have permission to write to {where}. A drive mounted by the system under /mnt often belongs to root: "
                "mount it from your file manager (it then appears under /media or /run/media) or change the folder's owner.")
    if code == errno.ENOSPC or win in (39, 112):
        return f"{drive} is full, so formlit cannot save to {where}. Free some space or choose another drive."
    if code == errno.ENAMETOOLONG or win == 206:
        return f"The path {where} is too long for this system. Choose a folder nearer the top of the drive or use a shorter name."
    if win == 123 or (code == errno.EINVAL and v and v["filesystem"] in FAT):
        return f"The name in {where} has characters {drive} does not allow. exFAT and FAT drives refuse \\ / : * ? \" < > |; rename it without them."
    if code == errno.ENOENT or win in (2, 3):
        return f"There is no folder at {where}."
    if code == errno.EIO or win in (23, 1117):
        return f"{drive} reported a read or write error at {where}. Check its cable or eject and reconnect it, then try again."
    detail = getattr(exc, "strerror", None) or str(exc)
    return f"{where}: {detail}" if where else str(detail)


def check(path: str | Path, write: bool = True) -> dict:
    """Whether formlit can use path as a place to save: the folder, or the deepest folder of it that exists, takes a
    small file that is removed at once. The answer names the volume and, when it cannot, says why in a sentence."""
    raw = str(path or "").strip()
    out: dict = {"path": raw, "exists": False, "folder": False, "writable": None, "problem": None, "volume": None}
    if not raw:
        out["problem"] = "Choose a folder first."
        return out
    if os.name == "nt" and re.fullmatch(r"[A-Za-z]:", raw):
        raw = raw + "\\"
    p = Path(raw).expanduser()
    out["path"] = str(p)
    try:
        v = info(p)
    except OSError as exc:
        out["problem"] = explain(exc, p)
        return out
    out["volume"] = v
    if not v["online"]:
        out["problem"] = f"The drive {v['name']} is not connected. Connect it and try again."
        return out
    try:
        out["exists"] = p.exists()
        out["folder"] = p.is_dir()
    except OSError as exc:
        out["problem"] = explain(exc, p)
        return out
    if out["exists"] and not out["folder"]:
        out["problem"] = f"{p} is a file, not a folder."
        return out
    base = p if out["folder"] else nearest(p)
    if base is None:
        out["problem"] = f"There is no folder at {p}."
        return out
    if not write:
        return out
    probe = base / f".formlit-check-{uuid.uuid4().hex[:8]}"
    try:
        with open(probe, "xb") as f:
            f.write(b"formlit")
        probe.unlink()
        out["writable"] = True
    except OSError as exc:
        out["writable"] = False
        out["problem"] = explain(exc, p)
        try:
            probe.unlink()
        except OSError:
            pass
    return out


def _user() -> str:
    try:
        import getpass
        return os.environ.get("USER") or getpass.getuser()
    except (ImportError, KeyError, OSError):
        return ""


def plugged() -> list[str]:
    """Every drive a person plugged in or mounted. Windows: each drive letter's root. macOS: each entry of /Volumes.
    Linux: the mount points under /media, /media/[user], /run/media/[user] and /mnt; a folder there that is not a
    mount point (/media/[user] itself, an empty /mnt/usb) is not a drive."""
    if os.name == "nt":
        return [f"{letter}:\\" for letter in windows_letters()]
    found: list[str] = []
    user = _user()
    bases = ["/Volumes"] if SYSTEM == "Darwin" else ["/media", f"/media/{user}", f"/run/media/{user}", "/mnt"]
    for base in bases:
        b = Path(base)
        try:
            children = sorted(b.iterdir(), key=lambda c: c.name.lower()) if b.is_dir() else []
        except OSError:
            continue
        for child in children:
            if child.name.startswith(".") or child.name.startswith("com.apple."):
                continue
            try:
                if not child.is_dir():
                    continue
            except OSError:
                continue
            if SYSTEM != "Darwin" and not os.path.ismount(child):
                continue
            if str(child) not in found:
                found.append(str(child))
    return found


def moved_to(mount: str, folders: list[str]) -> list[str]:
    """Where an offline drive's folders are now: the plugged-in drives on which every one of them is found at the same
    place. macOS names a second drive of the same name "T7 1", Windows hands out another letter, Linux mounts under
    the person's name; the folders keep their places inside the drive."""
    old = Path(mount)
    rel = []
    for f in folders:
        try:
            rel.append(Path(f).relative_to(old))
        except ValueError:
            return []
    if not rel:
        return []
    out = []
    for root in plugged():
        if Path(root) == old:
            continue
        try:
            if all((Path(root) / r).is_dir() for r in rel):
                out.append(root)
        except OSError:
            continue
    return out


def hidden_name(name: str) -> bool:
    """Names a person never means: AppleDouble companions (._photo.CR3) that macOS writes on exFAT and FAT drives,
    and other dot files."""
    return name.startswith(".")
