# Troubleshooting

Real failures recorded in `CHANGELOG.md`, `backend/HASHOUT_LOG.md` and `android/HASHOUT_LOG.md`, each with its fix or workaround.

## The engine stopped

**What you see:** a dialog says the engine stopped and the last change may not be saved, with Restart FormLit. (Before v0.60.1 the only sign was "Engine offline · reconnecting" in the status bar.)

**Fix:** choose Restart FormLit. Changes saved before the stop are in the catalog. To report it, send `formlit-engine.log` and, when the engine ended on an error, `formlit-engine-crash.log`, both in the Logs folder of the Formlit folder in your home folder.

## The engine stopped on a Mac when a photo was cropped

Before v0.60.1, cropping, straightening or turning on lens correction could abort the engine on macOS, and then every time that photo opened in Develop. Two previews rendered at once through numba's parallel kernels, which numba's default thread pool on macOS does not survive. **Fix:** update to v0.60.1 or later. For developers: parallel kernels run only while holding the lock in `backend/app/develop/pool.py`; CI runs the tests with `NUMBA_THREADING_LAYER=workqueue` to match a Mac.

## formlit started with an empty catalog named "formlit 2"

formlit's own catalog, `Catalog/formlit.fldb` in the Formlit folder, could not be opened. The notice at the start says why. The file and its previews and masks are left as they were, and the new catalog is in `Catalog 2` beside them. When the file is damaged, put a backup copy in its place, or repair it with SQLite's `.recover`, then choose File > Open Catalog... Before v0.64.2 formlit did not start at all.

## External drives

| Symptom | Cause and fix |
| --- | --- |
| A drive is read-only on a Mac | It is NTFS (Windows-formatted). Use APFS, or exFAT for a drive shared with Windows. |
| macOS refuses the drive | Access was refused. System Settings, Privacy and Security, Files and Folders: turn on Removable Volumes or Network Volumes for FormLit (or give Full Disk Access). From source, the terminal app is the one asked. |
| Disk I/O errors with a catalog on exFAT, FAT or a network drive | Fixed in v0.60.0: those catalogs use SQLite's rollback journal. Keep one catalog open by one computer at a time. |
| The drive came back as "T7 1" or a new letter | The Folders panel shows "Found as [name]"; choose Reconnect Drive... in the drive's context menu. |
| formlit opened its own catalog at start | The last catalog's drive was not connected. Connect it, then File > Open Catalog... |
| `./formlit install` stops on an external drive | npm cannot make symbolic links on exFAT or FAT. Keep the formlit folder on the main drive; catalogs and photos can stay external. |

## Agents

| Symptom | Cause and fix |
| --- | --- |
| A tool call or `./formlit cli` command waits | Agent access is Ask me: answer the prompt in the formlit window. Claude waits up to 90 seconds. |
| A call is refused with 403 | The call has no agent key. `./formlit mcp` and `./formlit cli` read `mcp-agent.key` from the data folder; it changes at each engine start. |
| A call is refused although the app is running | Agent access is Blocked, or no formlit window is open. Preferences, AI agents. |
| The plugin cannot find the desktop app | Something else holds port 8390, so the app took a free port the plugin cannot follow. Free 8390 and restart formlit. |
| Claude Code is not found in the dock | Install it and run `claude` once to sign in, or set its path in Preferences, Claude Code in formlit (or `FORMLIT_CLAUDE_BIN`). |

## Video, slideshows and exports

- **No video export, no video thumbnails.** ffmpeg is missing. formlit downloads it on macOS, Windows and Linux; from source, put `ffmpeg` on the PATH. An Android APK built with `FORMAI_ANDROID_ALLOW_MISSING_BINARIES=1` has no FFmpeg (fixed for release builds in v0.61.1).
- **A PDF, slideshow or web gallery tool from an agent did not write.** It does not replace an existing file or fill a folder that already holds files unless the call says `overwrite: true`.

## Android

- **"Not available on Android".** The feature needs a library with no Android build (camera raw, HEIC, the merges, faces, Remove, PDF/X and others). See [[Android]].
- **The app will not start and shows a key message.** The data key in the Android Keystore could not be unwrapped, and the engine refuses to start without it. formlit replaces nothing on its own; report the message as shown.
- **No agents in the dock.** Install Termux, allow its Run commands permission, and install the agents inside Termux.

## Building

- **The Rust compile fails in `./build_app`.** It retries once after a clean; `--clean` forces that. Everything is logged to `build_app.log`.
- **The frozen engine fails `--selfcheck`.** A command module or publish service the engine imports by name is missing from the `--hidden-import` list in `setup/freeze_backend` and `setup/freeze_backend.bat`.
- **`./formlit counts --check` exits 1.** Expected: it compares with a sentence the README no longer carries.

## Related

[[Getting-Started]] · [[Desktop]] · [[Android]] · [[Agents-and-MCP]]
