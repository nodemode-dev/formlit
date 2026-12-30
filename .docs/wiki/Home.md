# formlit

formlit is the form family's photo library and raw developer, an alternative to Adobe Lightroom Classic. It keeps a catalog of your photos, develops raw files non-destructively, and has the Library, Develop, Map, Book, Slideshow, Print and Web modules. A Python engine owns the catalog and renders every preview and export; a vanilla TypeScript window shows and changes it. It runs in a browser against its local engine, as a Tauri desktop app for macOS, Windows and Linux, and as an Android app, and agents drive it through its MCP server and the terminal dock.

**Current version:** v0.64.2 · **Stack:** Python 3.12 and FastAPI with SQLite and numba (engine), vanilla TypeScript and Vite (window), Rust and Tauri 2 (desktop shell), Kotlin and Chaquopy (Android shell) · **Platforms:** macOS, Windows, Linux, Android, web (local browser)

## Status at a glance

| Area | State |
| --- | --- |
| Library, Develop, Export, the catalog and undo | Stable, in the released desktop builds |
| Map, Book, Slideshow, Print, Web, publish services | Stable |
| Comparison with Lightroom Classic | Check by check on https://formai.tools/benchmarks/formlit/; `docs/PARITY.md` holds this project's own, shorter audit of v0.3.0 (57.5 of 58 rows) |
| Local AI (masks, denoise, culling, faces, search by description) | Working; models download on first use and are pinned by SHA-256 |
| External drives | Working on Linux; macOS and Windows runs **not verified** (v0.60.0 notes) |
| Own titlebar on Linux and Windows, macOS system menu bar | **In testing** · not checked on a real desktop (v0.61.0 notes) |
| Providers and the Assistant | **In testing** · live provider calls and model turns not verified |
| Android app | **In testing** · the APK is built by formcompiler's experimental Android extra; no run on a real device is recorded, and camera raw, HEIC, the merges, faces, Remove and PDF/X are not available there ([[Android]]) |
| Agents in Termux on Android | **Not verified** |
| Engine tests | `backend/tests/` run in CI; see [[Development-Workflow]] |

## Where to go

- Using the app: [[User-Manual]], then [[Manual-Library]], [[Manual-Develop]], [[Manual-Output-Modules]], [[Manual-Export-and-Publish]], [[Manual-Settings]], [[Manual-AI-and-Agents]], [[Manual-Android]] and [[Keyboard-Shortcuts]]
- New machine or new contributor: [[Getting-Started]]
- How the parts fit together: [[Architecture]]
- Subsystems: [[Engine]] · [[Pipeline]] · [[Interface]] · [[Agents-and-MCP]] · [[Extensions]] · [[Publish-Plug-ins]] · [[Desktop]] · [[Android]]
- Conventions, CI and branches: [[Development-Workflow]] and `.docs/BRANCHING.md`
- Checking interface changes: [[Verification]]
- Cutting a release: [[Releasing]]
- Something broke: [[Troubleshooting]]

The README's Status section and `CHANGELOG.md` list, release by release, what was checked and what is not verified yet.

## Editing this wiki

The source of truth is `.docs/wiki/` in this repository. Edit pages there on a `docs/*` branch and merge them through a pull request. The `wiki` workflow (`.github/workflows/wiki.yml`) publishes the folder to the GitHub wiki on every push to main that touches it. Direct edits in the GitHub wiki interface are overwritten by the next publish, so keep changes in the repository. The GitHub wiki must have one page created by hand once, in the GitHub interface, before the first publish can push to it.

Changing a subsystem's contract means updating its page in the same pull request.

Formatting rules for every page: no emoji anywhere, no em dash (use an interpunct `·`, a comma, a colon or parentheses), versions written vX.Y.Z with dots, times in US Eastern, real paths rather than abstract descriptions.
