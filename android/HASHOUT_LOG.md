# android HASHOUT_LOG

Living log for formlit's Android shell, v0.61.0. The Kotlin carries no comments beyond one line on each bridge method; the reasons live here, anchored by file and symbol. Times are US Eastern.

## Org navi map

```
settings.gradle.kts, build.gradle.kts      one app module; AGP 8.13.2, Kotlin 2.2.21, Chaquopy 17.2.0, Gradle 8.14.3
app/build.gradle.kts                       version from frontend/package.json or -PformlitVersion, arm64-v8a, minSdk 34, signing, chaquopy, staged jniLibs
app/src/main/AndroidManifest.xml           one activity, content-only VIEW, SEND and SEND_MULTIPLE for image and video, EngineProvider, loopback-only cleartext
app/src/main/java/ai/nodemode/formlit/     FormlitApp, Engine, MainActivity, Files, SecretKey (shared), Termux (shared), EngineProvider (shared)
staged/                                    written by setup/build_android, never committed
```

## 1. FormPDF's shell, formlit's names · v0.61.0, logged 2026-12-15

kind: feat · contracts C5, C9

The layout, versions and signing are FormPDF's, by way of formDAM's copy. What differs: the application id and the Kotlin package are both `ai.nodemode.formlit` (formcompiler's `catalog.identifier`); the version comes from `frontend/package.json`, which moves with `tauri.conf.json`; the Python entry is `formlit_android.start(filesDir, nativeLibraryDir, secretKey)`; the file types are image and video; and `jniLibs` carries FFmpeg. `extractPackages("app", "formlit_res")` unpacks the engine and its resources to real files, since the engine reads `shared/` (the develop control table, the lens data) and the window's files from disk.

## 2. The secrets key (Engine.whenReady)

`SecretKey.kt` is the family's shared file, unchanged but for the package line. Before Python starts, `Engine` calls `FormSecretKey.load(context, "formlit-secrets")`, passes the bytes to `formlit_android.start` in the process and zeroes them in Kotlin right after; the engine hands them to `keys.start(android_key=...)`, which configures `form_secrets` in Android mode, so provider keys are sealed in `files/formlit/secrets.sealed` with no key file anywhere. A `SecretKeyError` stops the start and the app shows its message as it is; nothing is made anew over an existing key, and the engine refuses to start without the key.

## 3. The window key (MainActivity.open)

The desktop shell gives the window its key with an initialization script that sets `window.__FORMLIT_WINDOW_KEY` on the engine's origin. The Android shell does the same with a second document-start script limited to that origin, so a reload gets it again and no other page ever sees it; the window reads it once and deletes it (`io/window-key.ts`). The address carries no key.

## 4. Files in (MainActivity.take, Files.bringIn)

VIEW, SEND and SEND_MULTIPLE take only `content:` URIs; any other scheme is refused with the open-failed message and never read. Each item is copied into `files/formlit/Inbox` under a safe name, stopping at 4 GB (the partial copy is removed and the too-large message shown). Items whose MIME type is not image or video are refused. The window is handed the full paths through `window.__formlitOpen` once it has loaded and adds them to the catalog with `library.import` (`add`, so the inbox copy is the original the catalog points at).

## 5. Files out (MainActivity.saveFiles, Files.exported, Files.stage, Files.copyToTree, MainActivity.download, Files.fetch)

Every export leaves through the save sheet, never a browser download. When an export, book, slideshow, web, print, proof or catalog-export task finishes, the window hands the paths it wrote to `FormlitAndroid.saveFiles`. `Files.exported` keeps only existing files inside `filesDir` (canonical paths), so the window cannot make the shell copy anything else out. One file is staged in the cache and offered with `ACTION_CREATE_DOCUMENT` (the cache copy is removed afterwards); several go to a folder the person picks with `ACTION_OPEN_DOCUMENT_TREE`, each created there with `DocumentsContract.createDocument`. The originals stay in the app's storage.

A link the window offers with `download` is fetched from the engine's own origin only, with the window's cookies, into the app's cache, capped like files in, and handed to Android's save sheet (`ACTION_CREATE_DOCUMENT`); the cache copy is removed afterwards either way.

## 6. FFmpeg in jniLibs (setup/android_binaries.py)

Android runs no program an app downloaded (API 29 and newer), so FFmpeg ships inside the APK. formai-binaries' Android FFmpeg is built `--enable-shared`: `ffmpeg-aarch64-linux-android` becomes `libffmpeg.so`, `ffprobe-aarch64-linux-android` becomes `libffprobe.so`, and every library in `lib-aarch64-linux-android/` is copied under its own name, since the programs ask for them by name and find them flat in `nativeLibraryDir`. Every file is checked against the engine's SHA-256 record first. With `extractNativeLibs="true"` and `useLegacyPackaging = true` they are plain executable files in `nativeLibraryDir`; `formlit_android._programs` links `files/bin/ffmpeg` and `ffprobe` to them so the engine's calls by name are unchanged. The record has no Android build yet, so the build stops unless `FORMAI_ANDROID_ALLOW_MISSING_BINARIES=1`; the notices then say FFmpeg is not in that build.

## 7. Form factor and the menu row (MainActivity.formFactor, reform)

`window.__FORM_PLATFORM__ = {os: "android", form, keyboard}` is set by a document-start script limited to the engine's origin, before any of the window's scripts. `desktop` is a window at least 1024 dp wide with a real mouse or touchpad, `tablet` at least 600 dp, else `phone`. A configuration change or an input device coming or going updates the script and fires `form-platform`. The window's boot script reads it before the first paint and sets `data-chrome="android"` and `data-form`, so the menu row's height is reserved from the start.

## 8. Termux and the engine provider

`Termux.kt` and `EngineProvider.kt` are the shared files with only the package line changed, per `shared/CHANGES.md`: no permission element in the manifest, the provider exported and answering only callers signed with the same key, `EngineProvider.clear()` when the engine fails to start and when its thread ends. The bridge `FormlitAndroid` offers `termuxProbe`, `termuxAllow` and `termuxStart`, each answering through `window.__formlitAndroidDone` and only while the WebView shows the engine's own origin.
