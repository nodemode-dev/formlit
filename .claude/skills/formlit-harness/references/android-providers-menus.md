# Android, providers, the agent dock and the menus (0.61.0)

## Android

- Shell: `android/` (Kotlin, Chaquopy 17.2.0, AGP 8.13.2, Kotlin 2.2.21, minSdk 34, arm64-v8a, application id `ai.nodemode.formlit`). Built by `setup/build_android [version]` to `release-dist/formlit-[version]-android-arm64.apk`. `android/README.md` and `android/HASHOUT_LOG.md` explain each part.
- Engine: `backend/formlit_android.py` starts the same FastAPI app on 127.0.0.1 inside the app. Packages: `backend/requirements_android.txt`; pydantic-core comes from `setup/android_wheels.py`.
- What Android lacks: `backend/app/core/android_guard.py`. Developing photos is ported, not turned off: `cv2` is `backend/app/core/cv2_lite.py` (numpy and Pillow versions of the OpenCV calls the pipeline makes) and numba's decorators leave functions as Python, so the finish runs on its numpy reference. Raw files (rawpy), HEIC (pillow-heif), JPEG XL and AVIF (imagecodecs), PDF/X (pikepdf), the dock's terminal (ptyprocess), healing-source search, brush edge snapping, the merges and the AI tools that need OpenCV's own routines (faces, Remove) answer 501 with a plain "Not available on Android" sentence. A new OpenCV call in the pipeline needs a matching function in `cv2_lite.py`, checked against real OpenCV on the desktop.
- AI models on Android run in the window: `models.session()` returns `backend/app/ai/window_infer.py`'s Session when `models.in_window()` (Android without ONNX Runtime). Its run() publishes an `infer` event; `frontend/src/io/infer.ts` (imported only when `onAndroid()`) claims it at `/api/infer/{id}/claim`, fetches the model through `/api/ai/file` and the inputs, runs onnxruntime-web 1.31.1 (WebGPU, else WebAssembly) and posts the outputs back (`backend/app/routers/infer.py`, every route refused off Android). Pre- and post-processing stay in the engine, so a model change needs no window change; check one model end to end in headless Chrome with `window.__FORM_PLATFORM__ = {os: 'android'}`.
- Window: the boot script in `frontend/index.html` sets `data-chrome="android"` and `data-form` (desktop, tablet, phone) from `window.__FORM_PLATFORM__` before the first paint; `frontend/src/styles/lit-android.css` holds the layouts. `frontend/src/io/android.ts` is the bridge: files shared in (`__formlitOpen`), Termux, and `saveExports`, which hands every file an export task wrote to the shell's save sheet.
- Shared files: `SecretKey.kt`, `Termux.kt`, `EngineProvider.kt` and `backend/app/core/form_secrets.py` are copied unchanged except the Kotlin package line. Never edit them here.

## Providers and the Assistant (C2)

- `backend/app/services/providers.py`: the nine presets and your own, stored in preferences as `providers` and `assistant`; keys through `backend/app/core/keys.py` (the shared key store). Commands in `backend/app/engine/cmd_providers.py` (`providers.*`, `assistant.*`) are window only: they are in `WINDOW_GROUPS` and the MCP server's `WINDOW_ONLY`.
- Window: Preferences, Providers (`frontend/src/ui/providers.ts`) and Window, Assistant (`frontend/src/ui/assistant.ts`, one `run_command` tool over the window's command list). Off by default.

## Agent dock (C3)

- The shared dock module (`frontend/src/dock/`) is hash-locked. OpenCode and Ollama are registered with the family finder at run time in `backend/app/engine/claude_code.py`; Grok is re-registered as Grok Build. `frontend/src/dock-adapter.ts` names the kinds and adds the Providers tab, and on Android the Termux Agents tab instead of the desktop programs.

## Menus and titlebar (C4)

- One command list: `Commands` in `frontend/src/ui/commands.ts`, the menus in `App.buildMenus`.
- Linux and Windows: the window is built undecorated (`src-tauri/src/titlebar.rs`); `frontend/src/ui/caption-buttons.ts` draws Minimise, Maximise or Restore and Close, the drag and the resize edges. Linux's "Use the desktop's titlebar" is kept in `titlebar.json` and read before the window is built.
- macOS: `frontend/src/ui/native-menu.ts` sets the menus in the system menu bar from the same definitions; `has-native-menus` hides the in-window menu bar before the first paint. Never draw a menu bar in a macOS window.
