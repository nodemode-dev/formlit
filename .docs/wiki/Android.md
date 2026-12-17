# Android

The Android app is the same engine and the same window as the desktop app, inside a Kotlin shell. Chaquopy runs the engine's Python in the app's own process on a loopback port, and an Android WebView shows `frontend/dist`. It targets Android 14 (API 34) or later on 64-bit Arm (`arm64-v8a`): tablets, Samsung DeX, Chromebooks and phones. `android/README.md` is the long reference and `android/HASHOUT_LOG.md` records why each part is the way it is.

## Layout

| Path | What lives there |
| --- | --- |
| `android/app/build.gradle.kts` | The app module: version from `frontend/package.json`, arm64-v8a only, minSdk 34, signing, Chaquopy, the staged jniLibs |
| `android/app/src/main/AndroidManifest.xml` | One activity; VIEW, SEND and SEND_MULTIPLE for images and video (`content:` only); the engine provider; cleartext only to the loopback address |
| `android/app/src/main/java/ai/nodemode/formlit/MainActivity.kt` | The WebView, files in, saves out, the Termux bridge, the form factor |
| `android/app/src/main/java/ai/nodemode/formlit/Engine.kt` | Starts Python once per process and hands it the data key |
| `android/app/src/main/java/ai/nodemode/formlit/Files.kt` | Copies shared files into the inbox and exported files out |
| `android/app/src/main/java/ai/nodemode/formlit/SecretKey.kt`, `Termux.kt`, `EngineProvider.kt` | The family's shared files, with only the package line changed |
| `backend/formlit_android.py` | Starts the engine inside the app and links FFmpeg into the app's files/bin folder |
| `backend/requirements_android.txt` | The Python packages the APK carries |
| `backend/app/core/android_guard.py` | Says which features are not available on Android and why |
| `backend/app/core/cv2_lite.py` | numpy and Pillow versions of the OpenCV steps the develop pipeline uses |
| `backend/app/ai/window_infer.py`, `backend/app/routers/infer.py`, `frontend/src/io/infer.ts` | AI model runs handed from the engine to the window (onnxruntime-web) |
| `frontend/src/io/android.ts` | The window's view of the platform (`os`, `form`, `keyboard`) |
| `frontend/src/styles/lit-android.css` | The touch-sized menu row and the phone layout |
| `setup/build_android` | Builds the APK |
| `setup/android_binaries.py`, `setup/android_wheels.py` | Places FFmpeg in jniLibs; builds the Rust wheels (pydantic-core) for Android |

## How the APK is built

`setup/build_android [VERSION]` builds `release-dist/formlit-<version>-android-arm64.apk`. VERSION defaults to the one in `frontend/package.json`. It needs Java 17, the Android SDK (`ANDROID_SDK_ROOT` or `ANDROID_HOME`), Node 22, Python 3.13 as `python3.13` (Chaquopy builds with the same Python version as the app) and Rust with the `aarch64-linux-android` target. It installs NDK 28.2 unless `NDK_HOME` names one.

- **Signing.** With `FORMAI_ANDROID_KEYSTORE`, `FORMAI_ANDROID_KEYSTORE_PASSWORD`, `FORMAI_ANDROID_KEY_ALIAS` and `FORMAI_ANDROID_KEY_PASSWORD` set, the APK is signed with the family's release key (the `FORMLIT_ANDROID_*` and `FORMPDF_ANDROID_*` names work as fallbacks); otherwise with Android's debug key.
- **FFmpeg** comes from the formai-binaries release the engine's record names (ffmpeg 7.1.5-3, triple `aarch64-linux-android`), checked against the record's SHA-256, and ships as `libffmpeg.so` and `libffprobe.so` with its libraries in jniLibs. `FORMAI_ANDROID_ALLOW_MISSING_BINARIES=1` builds without it.
- **In a release**, formcompiler's experimental Android extra runs `setup/build_android "$FORMCOMPILER_VERSION"` on Ubuntu 24.04 and attaches the APK to the draft. A failed extra does not block the desktop release ([[Releasing]]).

## What works on Android

The catalog, folders, collections, keywords, metadata, the Library grid and Loupe, developing photos (on the numpy reference of the finish and `cv2_lite.py`, so slower than a computer), exports, Map, publishing, the Assistant, and the AI models (run in the window with onnxruntime-web 1.31.1, on the GPU where the WebView offers WebGPU, otherwise on the CPU through WebAssembly). Photos and videos opened or shared from other apps are copied into the app (up to 4 GB each) and added to the catalog.

## What does not

These say "Not available on Android" where they are used, and Preferences, Engine lists them on the device: camera raw files (rawpy and LibRaw are not built for Android yet), HEIC and HEIF, JPEG XL, AVIF and compressed TIFF, automatic healing-source search, brush edge snapping, the merges (HDR, panorama, focus stack), faces and Remove, PDF/X output, tethering, Edit In, catalogs on external drives, and the dock's own terminal and Chat tabs.

## Saving: ACTION_CREATE_DOCUMENT

Every save leaves through Android's own save sheet, never a browser download. When an export, book, slideshow, web gallery, print file, proof or catalog export finishes, the window hands the written paths to the shell (`FormlitAndroid.saveFiles`). `Files.exported` keeps only files inside the app's own storage. One file is staged in the cache and offered with `ACTION_CREATE_DOCUMENT`, so the person picks the name and place. Several files go to a folder the person picks with `ACTION_OPEN_DOCUMENT_TREE`, each created with `DocumentsContract.createDocument`: that path does not use ACTION_CREATE_DOCUMENT, and is the one known exception. A download link the window offers is fetched from the engine's own origin and handed to `ACTION_CREATE_DOCUMENT` as well.

## Agents through Termux

Claude Code, Codex, OpenCode and Grok Build run on the device inside Termux. The dock's Termux Agents entry checks that Termux is installed, asks for its Run commands permission, lists only the agents Termux has, and shows the two setup steps when Termux does not answer. Ollama is reached by its address. Cursor and Antigravity have no Android build and never appear.

## Gotchas

- No run on a real Android device or emulator is recorded in the CHANGELOG or the HASHOUT log; WebGPU in an Android WebView, Termux and the Keystore path are not verified.
- The engine refuses to start without the data key from the Android Keystore, and the app shows the reason; nothing is made anew over an existing key.
- Android runs no program an app downloaded, so FFmpeg must be inside the APK. A build with `FORMAI_ANDROID_ALLOW_MISSING_BINARIES=1` has no video.

## Related

[[Architecture]] · [[Manual-Android]] · [[Releasing]] · [[Desktop]]
