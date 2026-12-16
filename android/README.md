# formlit for Android

formlit on Android tablets, Samsung DeX, Chromebooks and other large-screen Android devices, and on phones. It is the same window and the same engine as the desktop app, inside a Kotlin shell: the catalog, folders, collections, keywords, metadata, the Library grid and Loupe, developing photos, exports, Map, publishing and the Assistant work as on a computer. OpenCV and numba have no Android build, so developing runs on formlit's own numpy and Pillow versions of the OpenCV steps it uses (`backend/app/core/cv2_lite.py`) and on the numpy reference of the develop finish: the result matches the desktop's, more slowly.

## How it works

| Part | What it is |
| --- | --- |
| Engine | `backend/` unchanged, run inside the app by Chaquopy (Python 3.13). `backend/formlit_android.py` starts it on `127.0.0.1` at a free port, in a thread of the app's own process, with its data folder (catalog, previews, preferences) in `files/formlit`. |
| FFmpeg | From the formai-binaries release the engine's record names, triple `aarch64-linux-android`, checked against the record's SHA-256 by `setup/android_binaries.py` when the APK is built. `ffmpeg` and `ffprobe` are carried as `lib/arm64-v8a/libffmpeg.so` and `libffprobe.so` with every FFmpeg library beside them under its own name; the engine finds them through links in `files/bin` and starts them as their own processes. Nothing is downloaded at run time on Android. |
| Window | `frontend/dist`, served by the engine and shown in an Android WebView. |
| Window key | The engine makes a fresh key for each start; the app gives it to the window before its first script runs, as the desktop shell does. |
| Keys | Language model provider keys are kept AES-GCM encrypted in `files/formlit/secrets.sealed` by the family's shared store (`backend/app/core/form_secrets.py`). The data key is made on first start, wrapped by a key in the Android Keystore (the shared `SecretKey.kt`) and handed to the engine in the process, never through an environment variable. If it cannot be unwrapped, the engine does not start and the app says why; nothing is replaced. |
| Shell | `app/src/main/java/ai/nodemode/formlit/`: `MainActivity` (the WebView, files in, downloads out, the Termux bridge), `Engine` (starts Python once per process), `Files`, and the family's shared `SecretKey`, `Termux` and `EngineProvider`. |
| Packages | `backend/requirements_android.txt`. Pillow, numpy, cryptography, bcrypt and PyNaCl come from Chaquopy's repository, pydantic-core is built by `setup/android_wheels.py`, the rest are pure Python. |

## What Android adds

- Open a photo or video from Files, Drive, a mail attachment or any app, or share one or several to formlit. Only `content:` addresses are taken, each copied into `files/formlit/Inbox` up to 4 GB, then added to the catalog.
- Every export, book, slideshow, web gallery, print file, proof and catalog export leaves through Android's own save sheet: one file to a place you pick, several to a folder you pick. A download the window offers goes the same way.
- The window knows its form factor: before its first script runs, the app sets `window.__FORM_PLATFORM__ = {os: "android", form, keyboard}`, where form is `desktop` (at least 1024 dp wide with a mouse or touchpad), `tablet` (at least 600 dp) or `phone`, and fires `form-platform` when that changes. The whole menu row (File, Edit, Library, Photo, Metadata, Develop, View, Window, Extensions, Help) shows on every form factor, touch-sized on tablets and phones and scrolling sideways when it does not fit. On a phone the side panels and the module tabs give way to the grid; the modules are in the Window menu.
- The dock lists the language model providers (Ollama by its address) and the agents Termux has.
- Other Form apps signed with the same key find the engine through `EngineProvider` (authority `ai.nodemode.formlit.engine`), with its MCP path `/mcp`.

## Agents through Termux

Claude Code, Codex, OpenCode and Grok Build run on the device inside [Termux](https://termux.dev). The dock's Termux Agents entry checks that Termux is installed, asks for Termux's Run commands permission, asks Termux which of `claude`, `codex`, `opencode` and `grok` it has and lists only those, and shows the two setup steps when Termux does not answer. Ollama is reached by its address, on another computer or in Termux. Cursor and Antigravity have no Android build and never appear; the dock's own terminal and Chat tabs are desktop features.

## AI models in the window

ONNX Runtime has no Android build for Python, so on Android the engine does the AI models' pre- and post-processing and hands each model run to the window (`backend/app/ai/window_infer.py`, `backend/app/routers/infer.py`). The window loads onnxruntime-web 1.31.1 (MIT, pinned) only on Android, the first time a model runs (`frontend/src/io/infer.ts`), and runs the same downloaded `.onnx` files there: on the GPU where the WebView offers WebGPU, otherwise on the CPU through WebAssembly, which is slower. The desktop app is unchanged and still runs ONNX Runtime in its engine. The models are downloaded on the device from Preferences, as on a computer.

## Not available on Android

These need packages that have no Android build for Python 3.13, so the Android app does not carry them, and each says "Not available on Android" where it is used (Preferences, Engine lists them on the device): finding a healing source automatically, Auto Mask edge snapping of brush strokes, the merges, HDR, panorama and focus stacking, and the AI tools that need OpenCV's own routines (faces, Remove) (the OpenCV functions the port does not cover); camera raw files (rawpy; see below); HEIC and HEIF photos (pillow-heif); JPEG XL, AVIF and compressed TIFF files (imagecodecs); PDF/X output (pikepdf); the terminal and the agent tabs (agents run in Termux instead). formlit renders in its engine on the CPU and has no WebGPU or WebGL path for that, so only the AI models use the GPU on Android; lens correction, masks and retouching run their per-pixel helpers as plain Python there and are the slowest steps.

Camera raw: LibRaw may ship under its LGPL-2.1 option as its own replaceable `libraw.so`, with rawpy built against it by `setup/android_wheels.py`. That is not built yet. It needs rawpy's Cython extension cross-compiled for Python 3.13 and numpy 1.26.2 on arm64 with the NDK (the wheel script builds only Rust wheels today), and a decode of a sample DNG or CR2 on an arm64 device or emulator, which the build machine does not have. Tethered capture, Edit In another program and opening catalogs on external drives are desktop features.

## Build

```bash
setup/build_android 0.61.0
```

It needs Java 17 or newer, the Android SDK (`ANDROID_SDK_ROOT`), Node 22, Python 3.13 as `python3.13` and Rust with the `aarch64-linux-android` target; it installs NDK 28.2 unless `NDK_HOME` names one. The result is `release-dist/formlit-<version>-android-arm64.apk`, signed with the family's release key when `FORMAI_ANDROID_KEYSTORE` (a path), `FORMAI_ANDROID_KEYSTORE_PASSWORD`, `FORMAI_ANDROID_KEY_ALIAS` and `FORMAI_ANDROID_KEY_PASSWORD` are set (`FORMLIT_ANDROID_*` and `FORMPDF_ANDROID_*` work as fallbacks), and with Android's debug key otherwise. While formai-binaries has no `aarch64-linux-android` FFmpeg the build stops, unless `FORMAI_ANDROID_ALLOW_MISSING_BINARIES=1`, which builds without it.

## Requirements

Android 14 (API 34) or newer on 64-bit Arm (`arm64-v8a`), and an Android System WebView recent enough to run start-of-document scripts.
