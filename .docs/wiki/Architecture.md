# Architecture

formlit is one engine with several clients. The Python engine in `backend/` owns the catalog, the develop settings, the renders and every output; the window in `frontend/`, the command line, the MCP server, the Assistant and extensions all change it through the same command registry. The desktop shell in `src-tauri/` and the Android shell in `android/` each start the engine and show the same window around it.

## Top-level folders

| Path | What lives there |
| --- | --- |
| `backend/` | The FastAPI engine: `backend/app/engine/` (commands, catalog, events, tasks, agents), `backend/app/develop/` (the develop pipeline), `backend/app/ai/` (local models), `backend/app/output/` (export, print, book, slideshow, web, publish), `backend/app/services/` (decode, previews, import, metadata, drives, tethering), `backend/app/routers/` (HTTP, MCP, events, terminal socket), `backend/app/core/` (config, keys, preferences, the Android guard) |
| `frontend/` | The window: vanilla TypeScript and Vite. `frontend/src/app.ts` builds the commands and menus, `frontend/src/modules/` holds Library, Develop and the output modules, `frontend/src/ui/` the shell and widgets, `frontend/src/dock/` the agent dock, `frontend/src/i18n/` the 26 languages |
| `src-tauri/` | The Tauri 2 desktop shell: starts the frozen engine as a sidecar, draws the titlebar on Linux and Windows, the desktop entry, UI scale and reveal-in-folder |
| `android/` | The Kotlin shell: Chaquopy runs the engine in the app, a WebView shows the window, files in and out go through Android's own pickers ([[Android]]) |
| `shared/` | Data the engine reads at run time: `shared/controls.json` (every develop control), the Liberation fonts, the lensfun database |
| `setup/` | Install, boot, build, freeze, notices, i18n and agent scripts behind the `./formlit` dispatcher |
| `agents/` | `agents/manifest.json`, written by `./formlit agents sync`: the MCP tools, the skills and the dock |
| `.claude/skills/` | `formlit-driving` (using formlit through MCP) and `formlit-harness` (changing formlit's code); `.agents/skills/` mirrors the driving skill |
| `docs/` | `docs/PARITY.md`, `docs/EXTENSIONS.md`, the README images and the example publish plug-in |
| `demo/`, `demos/` | Offline browser demos that open without an install |
| `scripts/` | `scripts/demo-media.mjs`, which builds the demo media |

## How an action flows

1. A person chooses a menu item, presses a key or clicks a button. The window looks up the command in `frontend/src/ui/commands.ts` and runs it.
2. Most commands call the engine: `POST /api/commands/{id}` with the window's per-launch key in `X-Formlit-Window-Key`. Agents reach the same commands through MCP at `/mcp` with the agent key, and `./formlit cli` goes through MCP too.
3. The engine's `dispatch` checks the parameters against the command's declaration (`backend/app/engine/commands.py`). For an outside agent, `backend/app/engine/agents.py` first applies Agent access (Ask me, Allowed, Blocked) and may wait for the person to answer in the window.
4. The command changes the catalog inside `with catalog.change(label)`. The change records its operations for Undo and Redo and publishes events (`photos.changed`, `list.changed` and others) when it commits.
5. `/api/events` streams those events. The window's state stores (`frontend/src/state/`) patch only what changed; no list is cleared and refilled.
6. When a photo is shown, the window asks for a preview or a region. The engine renders it through `backend/app/develop/render.py`, the same pipeline exports use ([[Pipeline]]).
7. Long work (imports, exports, merges, publishing) runs as a task with progress events and can be cancelled.

## Where the engine runs

| Surface | How the engine starts | Window |
| --- | --- | --- |
| Development | `./formlit boot` starts uvicorn on 127.0.0.1:8390 and Vite on localhost:5390 | Browser |
| Local build | `./formlit serve` serves `frontend/dist` from the engine | Browser |
| Desktop | `src-tauri/src/main.rs` starts the frozen `formlit-engine` sidecar on 8390 (a free port if taken); `src-tauri/src/engine_start.rs` words a failed start and finds the engine log | Tauri web view |
| Android | `backend/formlit_android.py` starts the engine in a thread of the app on a free loopback port | Android WebView |

## The contract for new capabilities

1. Every new action is an engine command (`@command` in a `backend/app/engine/cmd_*.py` module), so the window, the CLI, MCP and the Assistant get it at once. The window does not keep a second copy of catalog state.
2. Every catalog change goes through `catalog.change(label)`, so it is one undo step and the window hears about it.
3. Rendering happens in the engine only. A change to the finish stage changes `kernel.py` and `finish.py` together.
4. A new OpenCV call needs a matching function in `backend/app/core/cv2_lite.py`, or the feature must be listed in `backend/app/core/android_guard.py` as not available on Android.
5. A new menu entry is a command id in `App.buildMenus` in `frontend/src/app.ts`; a label in the window is English in the source and translated by `frontend/src/i18n/`.

## Related

[[Engine]] · [[Pipeline]] · [[Interface]] · [[Desktop]] · [[Android]] · [[Agents-and-MCP]]
