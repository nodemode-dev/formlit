# Getting Started

## Download the app

Most people do not need the source. The desktop app for macOS, Windows and Linux is linked from the README's Download table (https://formlit.formai.tools/ and the formai.tools download links); formcompiler builds every release ([[Releasing]]).

The Android app is the APK attached to the same release when formcompiler's experimental Android extra built it: `formlit-<version>-android-arm64.apk`. It needs Android 14 or later on 64-bit Arm (arm64). Install it by opening the APK on the device and allowing installs from that source. The Android build has not been run on a real device yet; see [[Android]] and [[Manual-Android]].

## Requirements

Node 20.19 or newer (22 recommended), Python 3.12 or newer, git. ffmpeg on the PATH for video export, slideshows and graded video. For the desktop app, Rust stable and the Tauri 2 system packages for your OS. For tethering, gphoto2 (macOS, Linux) or digiCamControl (Windows).

## Install and boot

```bash
./formlit install        # engine with ONNX Runtime, then the frontend; --lite skips the AI extra
./formlit boot           # engine on 127.0.0.1:8390 and the frontend on localhost:5390
```

On Windows use `formlit.bat` with the same commands (`formlit.bat install`, `formlit.bat boot`). The dispatcher hands each command to a script in `setup/`: `install` runs `setup/install_all`, `boot` runs `setup/boot_all`, and each has a twin for Windows (`setup/install_all.bat`, `setup/boot_all.bat`).

## Build the desktop app

| System | Command | Result |
| --- | --- | --- |
| macOS | `./build_app` | `formlit.app` copied to Applications and a disk image |
| Linux | `./build_app` (`--install` installs the .deb with apt) | a .deb |
| Windows | `build_app.bat` | an .msi and a setup .exe |

`./formlit desktop build` runs `./build_app`. [[Desktop]] has the options. To build the Android APK, see [[Android]].

## Dispatcher commands

| Command | What it does |
| --- | --- |
| `./formlit` or `boot` | Boot the engine and the frontend together |
| `install [--lite]` | Install the engine, the AI extra and the frontend |
| `install-ml` | Install the optional AI runtime extras |
| `install-desktop` | Install PyInstaller and check the Rust and Tauri toolchain |
| `backend`, `frontend` | Boot one side only |
| `build` | Production build of the frontend into `frontend/dist` |
| `serve` | Serve the built frontend from the engine on 127.0.0.1:8390 |
| `freeze` | Freeze the engine into the Tauri sidecar binary |
| `desktop dev`, `desktop build` | Run or bundle the desktop app |
| `mcp` | The MCP server over stdio (starts the engine if needed) |
| `claude [args]` | Claude Code in this terminal with formlit's MCP tools attached; it is an outside agent and goes through the access prompt |
| `agents install` | Register formlit with Claude Code, Codex, Cursor, Antigravity and Grok Build (`agents install grok` does only Grok Build, in `~/.grok/config.toml`) |
| `agents sync [--check]` | Regenerate the driving skill's tool, preset and template references, write `agents/manifest.json` (the tools, which are read-only, the skills and the dock) and mirror the skill into `.agents/skills`; `--check` exits 1 when any of them has drifted |
| `cli <command> key=value ...` | Run any engine command from the terminal; `./formlit cli list` lists them. Running one goes through MCP as an outside agent, so it follows Agent access in Preferences (with Ask me it waits for Allow in the window) |
| `doctor` | Check the toolchain, the installs and the ports |
| `counts [--check]` | Print the product code sizes (tests excluded); `--check` compares them with a sentence in the README, which the README does not carry now, so it exits 1 |
| `preflight FILE.pdf ...` | Check book PDFs against PDF/X-1a with the open-source `preflight` Ruby gem, installed on first use into backend/build, which git ignores (needs Ruby) |
| `i18n export LANG FILE.csv`, `i18n import LANG FILE.csv` | Hand a language's strings to a native reviewer as CSV (english, current, corrected, note) and load their corrections; they go to `keys9.json` and `locales9`, which load last |
| `clean [--all]` | Remove build output (`--all` also the venv and node_modules) |

## Ports

| Service | Address |
| --- | --- |
| Frontend (dev) | http://localhost:5390, bound to localhost only, strict port |
| Engine | http://127.0.0.1:8390 (`FORMLIT_PORT`; `0` picks a free port, and the desktop sidecar uses one only when 8390 is already taken) |
| Preview | http://localhost:5391 |

## The data folder

`~/Formlit` by default (`FORMLIT_DATA_DIR`). It holds Catalog/formlit.fldb (SQLite) with its Previews and Masks folders beside it, Presets, Profiles (imported .cube and Adobe .xmp looks and .dcp camera profiles, each with a small JSON file for its name), Plugins (publish plug-ins), Models (local AI models, each pinned to its SHA-256) and Exports. These folders are made at run time and are not in the repository. File > New Catalog and Open Catalog switch catalogs; each keeps its previews and masks in its own folder.

## If the engine stops

FormLit's window talks to its engine, which reads, edits and saves your photos. If the engine stops, a dialog says so; Restart FormLit starts a new one and opens the catalog where it was. Changes saved before the stop are safe in the catalog. To report it, send the two files in the `Logs` folder of the `Formlit` folder in your home folder: `formlit-engine.log` and, when the engine ended on an error, `formlit-engine-crash.log`.

## External drives

Catalogs, imported copies, exports and the AI models can all live on an external or network drive, on macOS (/Volumes/[drive]), Windows (D:\, a share) and Linux (/media/[you]/[drive], /run/media/[you]/[drive], /mnt). Every folder field has Browse..., the picker lists the plugged-in drives with their names and marks read-only, network, exFAT and FAT ones, and New Folder makes a folder there. Preferences, AI Models, Folder moves the installed models to another folder.

- macOS asks once for access to an external or network drive, in FormLit's name. If it was refused, open System Settings, Privacy and Security, Files and Folders, and turn on Removable Volumes (or Network Volumes) for FormLit; Full Disk Access also works. Run from source, the terminal app is the one asked.
- An NTFS (Windows-formatted) drive is read-only on a Mac. formlit says so; use APFS or exFAT for a drive that moves between Mac and Windows.
- A catalog on exFAT, FAT or a network drive uses SQLite's rollback journal instead of the write-ahead log, which those drives do not support reliably. Keep one catalog open by one computer at a time.
- When a drive comes back under another name or letter (macOS's "T7 1", a new Windows letter), its folders show "Found as [name]" in the Folders panel; Reconnect Drive in the drive's context menu points them at it. If the last catalog's drive is not connected at start, formlit opens its own catalog and says so; connect the drive and use Open Catalog.
- A source install (`./formlit install`) stops on an exFAT or FAT drive on macOS and Linux, where npm cannot make the symbolic links it needs: keep the formlit folder on the main drive and point catalogs and imports at the external one.
