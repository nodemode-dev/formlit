# HASHOUT_LOG · backend · formlit

Living log of all comment content, explainers, rationale, TODOs and removed code for the engine. Source files stay comment-free; everything they would have said lives here, indexed. Read this first, then edit code surgically.

Current build version: v0.64.2
Last updated: 2026-12-25 · v0.64.2 a catalog cannot be closed under running work and starts clean, undo of chains of renames and of moves, one owner per file and per sidecar, locations in XMP and out of every export, `turn.py`, preset files with names of their own, dates and file types in intelligent collections, a start with a damaged catalog (the entries logged v0.64.2 stand beside the code they belong to). Before: 2026-12-23 · v0.64.1 no engine changes (version string only). Before: 2026-12-22 · v0.64.0 one answer for the Home page (#home-start), engine_start before any import, MCP from the engine itself, one-folder Windows engine (#family-start), service and gallery passwords in the key store (#kept-passwords), key status from keys.json (#key-index). Before: 2026-12-18 · v0.63.0 frame-ancestors for loopback and Tauri pages, and their iframe navigations through LocalGuard (#bench-framing). Before: 2026-12-17 · v0.62.0 the master point curve keeps each colour's hue, kernel and reference both (#curve-hue). Before: 2026-12-16 · v0.61.1 the ffmpeg record names ffmpeg-7.1.5-3, with the Android build (#ffmpeg-7-1-5-3). Before: 2026-12-15 · v0.61.0 Android engine and the OpenCV port, the shared key store, providers and the Assistant, OpenCode and Ollama in the dock (#android-suite). Before: 2026-12-14 · v0.60.1 the geometry kernels under pool.LOCK (the Mac workqueue abort), the crash log, CI on workqueue, app_restart (#workqueue-crash). Before: v0.60.0 external drives on macOS, Windows and Linux: drives.py, catalog journal by file system, safe catalog switch and start, Reconnect Drive, the AI models folder, explained file errors (#external-drives). Before: 2026-11-17 · unreleased: overlay.sharpen views, missingModel on 409 answers with model choices, BiRefNet and SAM 2.1 base plus as the recommended selection models, removable and card flags on file roots and camera roots (#review-gaps); camera import, bundled Lensfun profiles and DCP checks merged from feat/camera-import-profiles (#camera-import-profiles). Before: 2026-11-11 · v0.51.3 a failed move to the Trash leaves no copy behind; a cached thumbnail or preview removed while it is read no longer fails the request; setup picks Python by the interpreter's own architecture, native first on Apple silicon (#v0-51-3). Before: 2026-11-10 · v0.51.2 the i18n review covers the demo strings; clean --all removes the venv on Windows whatever else is there; the MCP status names the engine's real port; chat and first messages that start with a dash reach Claude Code as text; FTP makes relative remote folders; eject after import works on Windows; tethered and auto-imported shots count {seq} on; virtual copies follow their master in a copying catalog import; agents install writes a valid Codex config on Windows; session settings find their photos on Windows; video exports check collisions under the name they write; exports stack with their own originals; Rename and Move commit the files that went through when one fails; TIFF orientation and planar TIFFs read one way; agents cannot change the consent and program preferences or open a demo through run_command; TIFF and DNG leave non-ASCII text out of their ASCII tags; Delete from Disk moves each file before it removes the photo (#v0-51-2). Before: 2026-11-10 · v0.51.1 no engine changes (version string only). Before: 2026-11-09 · v0.51.0 demo.open builds the three browser demos as new demo catalogs under Formlit/Demos (#demo-open), _switch_catalog takes publish. Before: 2026-11-07 · v0.50.0 the Form extension host (formext_host.py vendored, cmd_extensions, the extensions router, the files-route guard exemption for GET and HEAD, extensions_list and extension_command); v0.49.3 no backend changes (version string only); v0.49.2 no backend changes (version string only); v0.49.1 no backend changes (version string only); v0.49.0 no backend changes (version string only); 2026-11-05 · v0.48.0 the engine install makes its environment with the same Python choice as the rest of setup (3.13 or 3.12 on Intel Macs), and remakes one an Intel Mac made with 3.14; v0.47.9 the install picks Python 3.12 to 3.14 (3.13 on Intel Macs) and Intel Macs pin the last libraries with Intel builds; 2026-11-04 · v0.47.8 no engine changes (the folder-removal test looks the folder up by its resolved path, as the importer stores it, so it passes on macOS where the temp folder is under the /var symlink); v0.47.7 no engine changes (README in the Form family template, Mackin's #6, merged with main); v0.47.6 no engine changes (version string only); 2026-11-03 · v0.47.5 no engine changes (version string only); 2026-10-31 · v0.47.4 .js, .mjs and .css keep their types on Windows, ffmpeg arrives on first run, the Linux packages pull in the media plugins; 2026-10-30 · v0.47.3 no engine changes (Windows desktop build passes --config, macOS OpenCV pinned, .gitattributes); 2026-10-26 · v0.47.1 the family test suite, no engine changes; 2026-10-23 · v0.46.2 Intelligent Previews and Adaptable preset groups with every built-in id kept (builtin_id), five presets retuned; v0.46.1 no engine changes (releases move to formcompiler, version string only); v0.46.0 no engine changes (the app icon was redrawn, see the frontend log); v0.45.3 no engine changes (LCM DreamShaper and MI-GAN fills measured against LaMa in Remove and not kept; for MI-GAN the mask is 255 to keep, the hole is not blanked, and input must be sRGB: RESEARCH_GENFILL.md); v0.45.2 no engine changes (the SD 1.5 Detail pass was built, measured softer than LaMa and not kept: RESEARCH_GENFILL.md in the sidecar); v0.45.1 no engine changes (generative fill researched and not added: see the sidecar's RESEARCH_GENFILL.md); v0.45.0 Same Surface and Same Depth sample windows, develop.sampleDepth; v0.44.0 Keep Lines for Remove (lines_fill, keep_lines), brush Edge Snap; v0.43.0 control maps (ai.controlMaps, get_control_maps), Remove from the same surface; v0.42.2 no engine changes; v0.42.1 no engine changes; v0.42.0 678 researched presets (978 built in), preset zip packs and group export, Edge Range masks, Remove from the same depth; v0.41.1 no engine changes; v0.41.0 the learned style calibrates itself per control on the person's edits; v0.40.0 PDF/X-1a:2001 passing the preflight gem, Check My Style, the i18n review round trip; v0.39.0 PDF/X-1a with embedded fonts and a self-check, shadows hidden behind the subject; v0.38.0 per-window blend exposure, SFTP, freeze collects all modules, Remove sample-from area, low-sun shadows, CMYK books; v0.37.0 KDP inside margin by page count, proofing pick limit, Send by FTP after export; v0.36.0 Apply My Style (develop.applyStyle, apply_my_style), collapsed-stack filtering, describe smart rule, skin maxSize; v0.35.1 new imports indexed for search; v0.35.0 book PDFs for Lulu, Amazon KDP and IngramSpark; v0.34.1 no engine changes (its user-facing strings are in the window's translation catalogs); v0.34.0 remove controls (shadows and reflections, seeded Refresh, plainest first), remove_object; v0.33.0 flash and window blending, ai.flashBlend, merge_flash_blend; v0.32.0 batch skin retouching, retouch.skin, retouch_skin; v0.31.0 search by description and Find Similar (SigLIP), search.* commands, two MCP tools; v0.30.2 astro sky line at full size, landscape aligned when the camera moved; v0.30.1 astro alignment for wide lenses, checked on a real time-lapse; v0.30.0 client proofing without accounts, astro check on a real photo; v0.29.0 astro stacking; v0.28.0 sessions, settings kept in the session folder, rendered exports without the recipe, MCP session tools; v0.27.0 the learned denoiser (SCUNet); v0.26.3 edge points on AI masks, develop.maskOutline; v0.26.2 hair and skin parts from the parts model, each person apart with the instances model, fills on a crop; v0.26.1 the model features on their real models, four fixes; v0.26.0 skin-tone uniformity, develop.skinPick; v0.25.0 focus stacking; v0.24.0 adjustment layers, addLayer and setLayer; v0.23.0 refine, shift and feather on AI mask components, the refine op; v0.22.0 code replacements, caption variables, required fields; v0.21.0 per-face cull scores, cull.groups, get_cull_groups; v0.20.0 no engine changes; v0.19.0 chat token usage, tool-result images, chat.sessions and chat.adopt, claudecode.open resume; v0.18.0 no engine changes; v0.17.0 photo ids on chat tool events; v0.16.0 chat text, context and note, Stop verified; v0.15.0 the Chat tab's chat.* commands; v0.14.0 Claude Code settings from preferences; v0.13.0 no engine changes; v0.12.0 show_in_window reference; v0.11.0 shoot recipes, templates, noise reduction by ISO, export presets, {shoot} at import; v0.10.0 professional workflow prompts, pro ingest, Refine Photos, version tools, 300 presets; v0.9.1 face-part model requirement, empty masks refused, model pins verified; v0.9.0 match_look, reports on writes, set analysis, save_preset, part masks, a forgiving run_command, 66 more presets; v0.8.0 photo analysis, 134 researched presets, preset previews and search, broken built-in profiles, scaled hues and curves; v0.7.0 the terminal, Claude Code in formlit, the in-app consent token, modern list fields; v0.6.0 outside-agent consent, MCP sessions, the sidecar port; v0.3.4 the preview deadlock, keyword and stack integrity, value ranges; v0.3.3 previews read before answering, search operators; v0.3.2 originals protected, undo moves files, typed parameters, sanitized settings; v0.3.0 look tables, maker notes, DCP baselines, the frozen engine

---

## v0.64.0 · the first step of the engine, MCP from the engine itself, the one-folder Windows engine (2026-12-21) {#family-start}

- refers-to: engine_start.py, engine_mcp.py (new, the family's shared files, copied unchanged); formlit_engine.py :: main, mcp, serve; ../setup/freeze_backend, ../setup/freeze_backend.bat; ../setup/agents.py :: packaged_launch; ../formlit, ../formlit.bat; ../src-tauri/tauri.windows.conf.json (new); ../.github/workflows/ci.yml
- kind: fix

**The pipe from the window (2026-12-21).** `own_stdin()`, called by `prepare()`, moves stdin to a private descriptor and gives 0 the null device before anything loads. On Windows the C runtime locks descriptor 0 while a read waits; NumPy's OpenBLAS (its Fortran runtime looks at stdin as it loads), or a program that inherits the pipe, then waits for ever. This, not WMI, is what stopped FormWav 2.48.5: no report has shown the WMI hang described below, so that part is a precaution. GFORTRAN_STDIN_UNIT=-1 is set with `os.putenv`, so programs given a copy of `os.environ` do not get it. Checked on Linux with a shim that adds Windows' lock; not run on Windows.

`engine_start.prepare()` runs before any app import. On Windows Python 3.12 answers `platform.system()` and `platform.machine()` by asking WMI with no time limit, and formlit asks at import: `main.py` calls `ffmpeg_fetch.start()` (host_triple) and `services/drives.py` sets SYSTEM at module level. A PC whose WMI never answers therefore never opened formlit. The calls in the app package stay as they are, because the Android build packs `app/` alone and prepare() already turns the question off for the whole process. `watch_start` writes where a start hangs to the engine log after 30 seconds.

`formlit-engine run mcp` (also `mcp` and `--mcp`) answers the protocol and its lists from `routers/mcp.py` inside the process with formlit closed, forwards to the running app when there is one, and opens the app beside it for a tool call. It takes no engine lock and writes nothing to the data folder. `setup/mcp_stdio.py` is packed into both freezes for the address and the key. `--check` runs the engine once more as a child and prints one line. The manifest's `mcp.launch` is written from tauri.conf.json's externalBin and the engine's entry.

A one-file engine unpacked itself into %TEMP% at each Windows start, where antivirus could hold it past the shell's 90 seconds. The .bat freeze now makes a program with `formlit-engine-files` beside it; tauri.windows.conf.json adds the folder to the installer. macOS and Linux still freeze one file. Not run on Windows.

---

## v0.64.0 · service and gallery passwords in the key store (2026-12-21) {#kept-passwords}

- refers-to: app/output/passwords.py (new); app/output/publish_sdk.py :: REF, PRIVATE, public, same_address (keep_secrets removed); app/output/publish.py :: run, comments, add_comment; app/engine/cmd_output.py :: publish_services, publish_create_service, publish_update_service, publish_delete_service, web_export, prefs_set; app/engine/cmd_library.py :: collection_create, collection_update; app/routers/mcp.py :: _refuse_service_change; tests/test_mcp_standard.py :: _stored
- kind: feature

Publish service passwords and keys lay in the catalog in plain text, and a web gallery's upload password in saved galleries and templates. A service's secrets are now one JSON value in the key store under `publish:<random>`; the catalog holds only that name as `secretRef`, which never leaves the engine and is never taken from a caller. A gallery's password is kept under `web:<hash of host and user>` and is filled in only for an upload the window asked for, so an agent cannot use it. The rule for edits is as before: secrets stay only while every address field stays.

`seal_plain` moves what an earlier version left, each time the publish services are listed (the window does so when it opens a catalog): saved to the key store and read back first, then the plain copy is replaced with `secure_delete` on, outside Undo, and the write-ahead log is emptied. If the key store refuses, nothing changes and the log says so. A changed or removed service's old secret is deleted at once, so undoing that asks for the password again. A catalog opened on another computer has no passwords; publishing then says to type them again. The test helper `_stored` opens the secret through the same function; what the tests check is unchanged.

---

## v0.64.0 · one answer for the Home page (2026-12-22) {#home-start}

- refers-to: app/engine/cmd_home.py (new) :: home_start, _recent, _covers, _catalogs; app/engine/boot.py :: COMMAND_MODULES; app/core/prefs.py :: DEFAULTS (homeAtStart, homeNav, homeNavHidden)
- kind: feature

`home.start` gives the window everything Home shows in one request, because Home is the first frame and the window waits for it before it reveals itself. Recent is the library's own `recent` source (30 days before the newest import), newest import first, with its count from SQL and at most 200 photos sent. Photos folded under a closed stack are left out: opening one would show another photo. A collection's cover is the one chosen, else its first photo, else the first match of an intelligent collection. The catalogs are the open one, the ones opened lately and formlit's own default, which is never in the recent list until something else was opened.

---

## v0.64.0 · key status without opening the key store; the dock tour's flag (2026-12-21) {#key-index}

- refers-to: app/core/key_index.py (new, the family's shared file); app/core/keys.py :: get, put, summary, adopt, kept, where; app/services/providers.py :: key_views; app/engine/cmd_providers.py :: _view; app/core/prefs.py :: DEFAULTS (dockTourSeen)
- kind: fix

Opening Preferences read every provider's key to show its last four characters, which on a Mac with an engine the Keychain does not know can raise a password prompt. Status now comes from `keys.json` (names and last four characters, 0600), and a key is read only when a request uses it. `adopt` lists keys saved before keys.json existed, once per install, without their last four. It runs at the first status question of a run and goes by a marker in the file, not by the file's existence: another key's first use can create the file before.

`dockTourSeen` in preferences.json says whether the agent dock's tour was shown (frontend #dock-tour).

---

## v0.63.0 · the window may be framed by FormBench, by loopback and Tauri pages only (2026-12-18) {#bench-framing}

- refers-to: app/core/frame_guard.py :: FRAME_ANCESTORS, POLICY, framed_page, with_policy, FrameGuard; app/core/local_guard.py :: LocalGuard.__call__ (framed_page); app/main.py (app.build_middleware_stack wrapped in FrameGuard)
- kind: feature

FormBench shows a Form app's own window in an iframe for its guided parity tests (the window side is frontend #bench-bridge, the protocol docs/FORMBENCH.md). Until now the engine sent no framing rule, so any page could frame the window it serves. `FrameGuard` adds `Content-Security-Policy: frame-ancestors 'self' http://127.0.0.1:* http://localhost:* tauri://localhost http://tauri.localhost https://tauri.localhost` to every HTTP response that has no CSP of its own; the extension files keep the CSP `formext_host.headers_for` gives them. It is the outermost guard after GZip, so LocalGuard's refusals carry it too.

LocalGuard refused every request whose `Sec-Fetch-Site` is `cross-site` and that has no Origin. A frame opened by FormBench's desktop window (`tauri://localhost`, or `http://tauri.localhost` on Windows) is cross-site to `http://127.0.0.1:<port>`, so the window's own page never loaded there. `framed_page` lets through only a GET or HEAD that the browser marks as an iframe navigation (`Sec-Fetch-Dest: iframe`, `Sec-Fetch-Mode: navigate`), to a loopback Host, outside `/api/` and `/mcp`: the static window files, which hold no key. A navigation does not say which page holds the frame, so the browser enforces who may by the `frame-ancestors` above; a page anywhere else gets the response and may not show it. Everything under `/api/` still needs the window's own origin and key, as before.

Review fixes, 0.63.0 (before release). The first cut added the policy only to responses with no CSP. Extension files carry the CSP from `formext_host.csp_for`, which has no `frame-ancestors`, and LocalGuard lets a GET under `/api/extensions/files/` through from anywhere, so any site could frame those pages. `with_policy` now appends `; frame-ancestors ...` to the first CSP header when none of the response's CSP headers already has a `frame-ancestors` directive (one that has its own is left alone), and adds the header when there is none. FrameGuard was also an ordinary middleware, and Starlette puts ServerErrorMiddleware, which sends the `@app.exception_handler(Exception)` 500s, outside every user middleware, so those answers went out without the policy. main.py now wraps the whole built stack (`app.build_middleware_stack`) in FrameGuard, so it is the outermost layer and every response, 500s included, carries it. Checked by hand with a TestClient on a route that raises; no test file covers the middleware, see the FormBench test plan.

---

## v0.62.0 · the master point curve keeps each colour's hue (2026-12-17) {#curve-hue}

- refers-to: app/develop/finish.py :: prepare (p.mhue, p.hcurve), pixels (the curve block); app/develop/kernel.py :: F_MHUE, F_HCURVE, B_P0 to B_PB, _row (the curve block), _pack (ccurve now 6 rows), _probe (a red channel curve)
- kind: fix

A user wrote that skin tones are not natural or colour-accurate when adjusted. Measured on a synthetic linear Rec. 2020 frame with six skin patches (ColorChecker dark and light skin and four more from pale to deep, each at two exposures a stop apart) and a grey ramp, rendered as a raw through `render.render`, CIELAB hue of each patch against the default render, patches under 6 chroma left out. Every slider stays within 3 degrees over its full range except these: the master point curve (S curve: mean 5.55, max 12.0 degrees; a lift to 0.62 at mid: 3.66, 8.03; a darken to 0.40: 2.65, 6.66), Dehaze -100 (5.5, 9.7, the haze is mixed in toward a neutral air colour, kept), and the Color Mixer hue sliders, which are meant to move hue. The point curve was the cause: it runs on each of R, G and B through the same curve, so a channel near the steep part of the curve moves more than the others and the hue turns (skin toward orange on a lift, toward red on a darken). Refine Saturation only ever corrected chroma, not hue.

Now, when the master curve is set, the result keeps its Oklab lightness and chroma (so the curve's contrast and its saturation change stay, and Refine Saturation still blends chroma back) and takes its hue from the colour before the curve. When R, G or B curves are set too, the hue comes from the colour with only those channel curves applied (`p.hcurve`, `composite(None, channels)`), so a deliberate channel-curve colour shift still lands. A pixel whose reference has no chroma keeps its own a and b. Channel-only curves are unchanged. After: S curve mean 0.46, max 1.41 degrees; lift 0.21, 0.63; darken 0.19, 0.53; what is left is the gamut mapping and CIELAB against Oklab hue. Mask curves (`mccurve`) still run per channel.

The kernel packs the channel-only LUTs as rows 3 to 5 of `ccurve` so `_row` and `_run` keep their arguments; two flags gate it. The probe gained a red channel curve beside the master curve so `warm()` checks this path: kernel against reference max difference 0.0 to 6e-8 on the test frame for an S curve, master plus blue with Refine Saturation 40, red only, and a darken with Refine Saturation 0.

Measured and kept. White balance is a Bradford adaptation in linear Rec. 2020 after rawpy's camera matrix (`colour.wb_matrix`), not new multipliers in camera space. A spectral simulation (the "Nikon 5100 (NPL)" camera sensitivities and the BabelColor ColorChecker average, both from colour-science, used only locally; matrix fitted under D65; shot with daylight white balance and corrected in formlit to the light's own temperature) found camera-space multipliers better for skin (light skin under illuminant A: CIEDE2000 9.47 against 4.44; 3200 K: 7.90 against 4.17; D50: 4.51 against 3.67) but worse on the whole chart under warm light (mean of 24 at A: 2.94 against 4.14) and a little worse for skin at 7500 K (2.42 against 2.74). That is one camera and a mixed result, so the order stays. The working space is already linear Rec. 2020 in float64 until the output encode, HSL bands are already in Oklab with smoothstep falloff, Vibrance already protects skin hues, and Skin uniformity (v0.26.0) is the skin-aware control. The default render puts the six skin patches within 0.4 to 2.4 degrees of the source hue, with chroma 9 to 26 percent higher from the raw saturation gain (`SAT_GAIN`, the camera-like look).

The Develop view already previews while a slider moves: each drag step renders at 0.6 of the view size with JPEG quality 80, and the full size and the 1:1 region follow on release (`view.ts` renderLong, body, run). On a 2560 px source with two cores the drag render took 125 to 200 ms with the numba kernel and the settle render 400 to 760 ms.

## v0.61.1 · the ffmpeg record names ffmpeg-7.1.5-3, with the Android build (2026-12-16) {#ffmpeg-7-1-5-3}

- refers-to: app/ffmpeg_record.py :: RELEASE, FILES; THIRD-PARTY-NOTICES.txt (the ffmpeg section)
- kind: fix

formai-binaries published `ffmpeg-7.1.5-3`: the four desktop builds of 7.1.5-2 byte for byte (same files, same SHA-256, archive names that carry the new release) plus `aarch64-linux-android`. `RELEASE` is `7.1.5-3` and `FILES` gains `aarch64-linux-android` with the nine files of the published `ffmpeg-licence.json` (`ffmpeg-aarch64-linux-android`, `ffprobe-aarch64-linux-android` and the seven libraries in `lib-aarch64-linux-android/`); the desktop pins did not change. Edited by hand; all five targets equal the published record. `setup/android_binaries.py` therefore no longer exits 3 and `setup/build_android` carries FFmpeg without `FORMAI_ANDROID_ALLOW_MISSING_BINARIES` (the android log's line "The record has no Android build yet" describes v0.61.0). The desktop download now lands in `formcut-binaries/ffmpeg-7.1.5-3`; a 7.1.5-2 folder from before is not read again. The ffmpeg section of THIRD-PARTY-NOTICES.txt was edited by hand to what `setup/notices.py` renders for the new release, checked by rendering it. Checked against the real release: `setup/android_binaries.py` placed `libffmpeg.so`, `libffprobe.so` (AArch64 PIEs) and the seven libraries with every hash matching; `ffmpeg_fetch.fetch()` on Linux x86_64 into a temporary `XDG_DATA_HOME` installed the build and `ffmpeg -version` printed 7.1.5.

## v0.61.0 · Android, the shared key store, providers and the Assistant, OpenCode and Ollama (2026-12-15) {#android-suite}

- refers-to: app/core/android_guard.py (new); app/core/cv2_lite.py (new); app/core/form_secrets.py (new, the family's shared file, byte-identical); app/core/keys.py (new); app/core/config.py :: is_android, shared_dir, notices_path; app/services/providers.py (new); app/services/formportal_paths.py (new, the family's copy); app/services/formext_host.py :: portal_root; app/engine/cmd_providers.py (new); app/engine/agent_programs.py :: PROGRAMS, report, ollama_row, _ollama_argv, _tab_file, _table; app/engine/claude_code.py :: agent_lookup.register; app/engine/commands.py :: WINDOW_GROUPS, WINDOW_PREFS; app/engine/boot.py :: start; app/routers/commands.py :: _run; app/routers/system.py :: capabilities; app/routers/mcp.py :: PERSON_PREFS, WINDOW_ONLY; app/main.py :: lifespan, _unhandled; app/ffmpeg_fetch.py :: start; formlit_android.py (new); requirements_android.txt (new)
- kind: explainer

Keys (C5). `form_secrets.py` is copied unchanged and configured once in the lifespan (`keys.start()`, app id `formlit`, data in `config.data_dir()`; the key file, when there is no keychain, goes to the user config folder's `formlit`, never beside `secrets.sealed`). On Android `formlit_android.start` passes the Keystore-wrapped data key to `keys.start(android_key=...)` before the app is imported and the lifespan skips its own start. formlit kept no language model keys before, so nothing is migrated. Publish service passwords and the web gallery's upload password stay in the catalog as before; moving them is an open question for the orchestrator.

Providers (C2). `providers.py` is formDAM's family helper with formlit's store: `providers` and `assistant` live in `preferences.json` through `prefs.update`, both in `WINDOW_PREFS` and the MCP server's `PERSON_PREFS`. The commands are in the groups `providers` and `assistant`, which are window only in `commands.WINDOW_GROUPS`, `cmd_extensions.WINDOW_GROUPS` and `mcp.WINDOW_ONLY`, so no agent can read a key's tail or start a conversation on the person's key. A key is answered as present and its last four characters only.

Agents (C3). The finder (`agent_lookup.py`) is the family's shared file, so OpenCode and Ollama are registered at run time from `claude_code.py` and Grok is re-registered as Grok Build there. OpenCode's tab gets formlit's MCP entry in `opencode.json` (its `mcp` table, `type: remote`) in its own folder, taken out when the tab closes. An Ollama tab runs `ollama run` with the model of the Ollama provider (or the first `ollama list` has) and gets no tools; with no program but a server answering at the provider's address, the report says so.

Android (C5, W7). Developing photos is formlit's core, so it is ported rather than turned off. OpenCV has no Chaquopy build for Python 3.13: `cv2_lite.py` answers the calls the pipeline makes (resize through Pillow's BOX, BILINEAR and BICUBIC per channel, separable Gaussian, Sobel, Laplacian, small 2D filters, affine warps and remaps with OpenCV's border modes, erode, dilate and OpenCV's ellipse element, borders, colour order, PNG and JPEG encoding, mask files, polygons, phase correlation). Checked against OpenCV on the desktop: within 1e-5 for everything but a fractional INTER_AREA downscale (0.7 percent at most on a smooth image); a developed render of a test photo matches the desktop's to a mean of 0.01 levels in 255. numba's decorators become no-ops, so the finish runs on its numpy reference (`kernel.best_finish` with the kernels never warmed; `boot.start` does not warm on Android) and the helpers of lens correction, masks and retouching run as Python, slowly. What stays missing (matchTemplate, watershed, the merges, rawpy, pillow-heif, imagecodecs, pikepdf, ONNX Runtime, ptyprocess) is a stand-in module whose use raises ModuleNotFoundError naming the package; `_run` and `_unhandled` answer it 501 with the sentence, and `/api/capabilities` lists both kinds for Preferences. Stand-ins have no `__spec__`, so `find_spec` checks still say False. FFmpeg ships in jniLibs and is reached through `files/bin` links on PATH, so the engine's calls by name are unchanged.

AI models on Android (app/ai/window_infer.py and app/routers/infer.py, both new; app/ai/models.py :: in_window, session). ONNX Runtime has no Android build for Python, and the AI models are core, so `models.session()` returns a window Session there: the same model file, inputs and output names, so every caller's pre- and post-processing is unchanged. `run()` keeps the feeds, publishes an `infer` event and waits for the window to claim it (20 s, else a sentence that the window must be open) and to post the outputs (raw little-endian arrays, shapes and dtypes in `X-Formlit-Outputs`). The routes serve only files inside the models folder with a model suffix and answer 404 off Android. onnxruntime left FEATURES; `/api/capabilities` reports onnx on Android, and SLOWER says the models run in the window. `cv2_lite` gained `imwrite` for the 16-bit depth map. Checked: the depth model through the window in headless Chrome matched desktop ONNX Runtime (correlation 0.99998).

---

## unreleased · the MCP standard: window claim, agent key, per-call consent, granted folders (2026-12-09)

- refers-to: app/core/window_key.py; app/core/agent_key.py (new); app/core/agent_paths.py (new); app/core/prefs.py :: DEFAULTS, validation of agentFolders; app/engine/agents.py; app/engine/events.py :: watching; app/engine/commands.py :: WINDOW_PREFS; app/routers/system.py :: claim_window_key, window_signing_key; app/routers/mcp.py :: _hints, _tool, _bad_args, _clobbers, _refuse_command, call_tool, NEVER, NO_ALWAYS, OVERWRITE; app/main.py :: lifespan, WindowKeyGuard tab_token
- kind: explainer

Window key. The claim route no longer hands the key to the first caller. A launcher that runs in a terminal makes a claim code, exports `FORMLIT_WINDOW_CLAIM_CODE` and prints `<window url>/#claim=<code>`; the engine pops the code from its environment at import, so nothing it starts inherits it. `POST /api/window/key {code}` compares SHA-256 digests with `hmac.compare_digest`: a wrong or missing code is 403, a second valid claim is 409 and sets `secondClaim`, and an engine with no terminal and no launcher code answers 404 (an engine an agent's bridge started cannot be claimed). An engine that makes its own code prints it on stderr only when stderr is a terminal or `FORMLIT_WINDOW_CLAIM_PRINT=1`. The desktop shell's stdout handover is unchanged. A claim is recorded in `window-session.json` in the data folder (0600, digests only, written whole and renamed) so `uvicorn --reload` keeps the window's key without reopening the claim; a new launcher code ignores and replaces an old record.

Guard. `WindowKeyGuard` is deny by default under `/api/` and `/mcp`. Open: `/api/window/key`, `/api/health`, `/api/version` and GET or HEAD of `/api/extensions/files/`. `/mcp` takes the window key, the agent key (Authorization: Bearer) or a live Claude Code tab token; anything else is 403, not 401, because a 401 starts an OAuth flow in MCP clients. Other `/api` GETs take the window key header or, for the element-loaded routes in `signed_urls.SIGNED_READS` only, a signed URL (see the signed URL entry below; the earlier `formlit-window` cookie is gone); the agent key reads only `/api/commands` (the CLI's list and describe). `/api/mcp/status` and `/api/events` are therefore window-only.

Agent key. `agent_key.issue` writes a fresh token to `mcp-agent.key` (O_EXCL temp file at 0600, then rename) at each start and keeps only its digest; `withdraw` deletes the file at shutdown only when it still holds this run's token. The stdio bridge and the CLI read the file on every request, so an engine restart needs no reconnect. formlit's agent entries are all stdio, so no config file ever holds the key.

Consent. Read-only tools run under Ask me without a question. Every other call asks, per call and per tool: deny, once or always, 90 s, with the tool name and its full arguments as JSON (invisible and control characters escaped, values of arguments whose names look like keys, tokens, secrets, passwords or cookies replaced). A question longer than 20,000 characters is refused (413) instead of shown cut. Always is kept in memory for that tool name until the engine restarts, never keyed on the agent's self-reported name, and never offered for `run_command` or `extension_command`. With no window subscribed to `/api/events` the call is refused at once (NO_WINDOW). A declined tool cools down for 120 s. `FORMLIT_MCP_ALLOW_DELETE=1` no longer bypasses the gate: the reserved commands become askable, deny or once only, on every call, even when Agent access is Allowed; `agents.respond` stays unreachable.

Folders. `agent_paths` collects path-like arguments (path, paths, folder, dir, directory, destination, dest, backup, parent, file, files, cmyk_profile) at any depth, plus `sameAsOriginal: true` and a `subfolder` with `..`. A relative path is refused. A path outside the granted folders (data/Agent at 0700, the Exports folder, the library folder, and `agentFolders`, compared by realpath) forces a deny-or-once question on every call, even when Allowed. `agentFolders` is a list of at most 50 absolute paths and only the window can set it. Claude Code tabs inside formlit are exempt, as before.

Overwrite. `export_photos` already writes unique names. `print_pdf`, `make_book` and `export_slideshow` refuse an existing file at `path`, and `export_web_gallery` a folder that holds files, unless the call passes `overwrite: true`; the check runs before the question so the person is never asked about a call that will be refused.

Schemas and hints. Every tool is built by `_tool(name, title, _hints(...), description, props, required)`. `_hints` takes the four hints as required keyword booleans and refuses a non-boolean or read-only plus destructive at import. Schemas carry `additionalProperties: false`, and `_bad_args` returns unknown, missing, wrongly typed (a boolean is not an integer) or out-of-enum arguments as a tool error that lists what the tool takes. `run_command` lists its `id` and `args` aliases so the forgiving forms keep working. Hint changes: `reset_develop` is undoable and no longer destructive; import, AI merges (new DNGs), sessions and session moves, templates that rename files, saved presets and code replacements, and every export are destructive; `publish`, `run_command` and `extension_command` are open-world.

---

## unreleased · review follow-ups: exact paths, export sink check, secrets shown as fingerprints (2026-12-09)

- refers-to: app/core/agent_paths.py :: PROTOCOL, FREE_TEXT, exact_path, absolute, _plain, named; app/core/prefs.py :: agentFolders validation; app/output/export.py :: folder_path, folder_for; app/routers/mcp.py :: _export_params, _export_folders, _export_away, _redacted, call_tool; app/engine/agents.py :: secret_name, hidden, carries_secret, shown_name, escaped, MAX_WAITING; app/core/window_key.py :: normalised, NO_ORIGIN
- kind: explainer

Paths are checked exactly as given. A path argument that is present must be a non-empty absolute path with no surrounding white space and no `..` part; nothing is stripped. Every other string outside the free-text keys (message, title, text, query, keywords, caption, description, name and similar) is refused when it opens like a URL or media protocol (see Protocols below) or has a `..` part, so a value under an unexpected key cannot reach a reader. `sameAsOriginal` and `useSubfolder` must be real booleans and `subfolder` a plain folder name. `agentFolders` uses the same exact-path rule.

Exports are checked at the sink. `_export_folders` merges the preset and the call's settings with `export.merged`, then computes each photo's folder with `export.folder_path`, the function `folder_for` now uses before it creates the folder, so a preset that writes beside the originals or into another folder is asked about even when the call names no path. A call with `overwrite: true` is asked about every time.

Publish services (refers-to: app/routers/mcp.py :: SERVICE_REFUSED, _refuse_service_change; app/output/publish_sdk.py :: PLACEMENT, same_address, keep_secrets). Agents publish to the services a person set up and may rename one, but may not create a network service or change any stored connection or sign-in setting: `publish.updateService` with settings that differ from the stored ones in any field outside `PLACEMENT` (prefix, publicRead), or that carry a secret field, is refused before any question, and so is `publish.createService` for any kind but folder. Checking hosts instead (an earlier version resolved names and refused private addresses) left too many ways round it: S3 bucket and addressing style change the real host, names can rebind after the check, redirects follow, and plug-ins declare their own address fields. A window edit keeps the stored password and keys only while every field outside `PLACEMENT` and the secrets stays the same. With that, no agent value is an http address: every non-free-text string that opens like a URL or protocol is refused.

Secrets fail closed. A name is split on `_`, `-` and camelCase; it is a secret when any word is token, secret, password, passwd, passphrase, apikey, credential, auth, authorization, bearer or cookie (plurals too), when two neighbouring words are api, access, secret, private or signing followed by key, or when it is a bare `key`. Under a secret name the whole value, objects and lists included, is replaced: in the question by its length and the first 8 hex characters of the SHA-256 of its JSON, in what an agent reads back by `(hidden)`. `agents.masked` is the one function behind both, and `carries_secret` uses the same test: a call carrying a secret is never offered always and is not covered by an earlier always.

Protocols. Any string outside the free-text keys whose leading run of letters, digits, `+`, `.` and `-` holds a letter and ends in `:` or `,` is refused (`subfile,,...:`, `concat:`, `x:/...`, `f,/...`); numbers such as `16:9`, `00:00:05` and `1,2,3` pass, as do a Windows drive root `X:\` and an http(s) address under a key named url, endpoint or webhook. `export.previous` is checked like `export.run`, from the stored last export settings. The agent's name is NFKC-normalised, has Cc, Cf, Zl, Zp, Co, Cs and Cn characters escaped and is cut to 60 characters; at most 4 questions wait.

Guard. The path is normalised once (empty and `.` segments dropped, a `..` segment refused) and the guard decides on that. A change under `/api/` with no Origin header is refused, whatever key it carries; browsers always send Origin on these requests.

Window session record (refers-to: app/core/window_key.py :: _save, _record_mac, _read_record, restore). The record kept for dev reloads holds the key digest and an HMAC of it keyed by the launcher's claim code, which the launcher keeps across a `--reload` and the file never holds; it keeps no digest of the code, so a process that can write the data folder cannot plant its own key. Before reading, `lstat` must show a regular file owned by this user, mode 0600 and one link; it is opened with O_NOFOLLOW and its identity is checked against the lstat. With no claim code (desktop, stdout mode) nothing is written or restored. A record from another launcher session fails the HMAC and is removed.

Signed URLs replace the window cookie (refers-to: app/core/signed_urls.py; app/core/window_key.py :: WindowKeyGuard.caller; app/routers/system.py :: window_signing_key; app/output/web.py :: preview_html). Browsers send a localhost cookie to every port, so any local process that read it could replay it. `signed_urls.SIGNING_KEY` is 32 random bytes made at import, kept in memory only (never in `window-session.json`), and handed to the window by `POST /api/window/signing-key` with the window key. A signature is base64url HMAC-SHA-256 of `"<expiry>\n<decoded path>\n<sorted query pairs as compact JSON>"` without `flx` and `fls`, so a signed URL cannot change its query. It opens GET and HEAD only, only on the `SIGNED_READS` full matches (photo thumb, preview, full, original, source and masks, file thumbnails, faces, the event stream, output files and audio), only while `now <= flx <= now + 1860`, and the given signature must be ASCII and equal as bytes. `HideSignatures` blanks `fls` in uvicorn's access log. The web gallery preview is built by the engine, so it signs its own picture URLs. After an engine restart the old signatures fail; the event stream re-fetches the key before it reconnects, and a page reload signs everything again.

---

## v0.50.0 · the Form extension host (2026-11-07)

- refers-to: app/services/formext_host.py (new, vendored); app/engine/cmd_extensions.py (new); app/routers/extensions.py (new); app/routers/__init__.py :: ROUTERS; app/engine/boot.py :: COMMAND_MODULES; app/core/local_guard.py :: LocalGuard.__call__; app/routers/mcp.py :: WINDOW_ONLY, TOOLS (extensions_list, extension_command)
- kind: explainer

`formext_host.py` is the Form Extension Contract kit's resolver, copied unchanged (NOTICE row): FormPortal's root, `extensions/formlit/enabled.json` and `dev.json`, manifest checks with their refusal reasons, and safe file serving (`file_for`, `headers_for`, `csp_for`). `cmd_extensions.resolved` caches its list by the two files' modification times (`stamp`), so the window's 2 s poll and every file request cost two `stat` calls; `reload=true` (Reload Extensions) re-reads every manifest.

Routes: `GET /api/extensions` (the list with `stamp`; `since=<stamp>` answers `changed: false`) and `GET /api/extensions/files/{id}/{version}/{path}`, 404 with no detail for anything `file_for` refuses (outside the folder, a symlink, a type not in the contract's list, a refused or unknown extension or version), with the contract's headers on every answer. The window gives frames a relative `src`, so the files come from the window's own origin (the engine, or Vite's proxy in development) and the CSP's BASE is `'self'`.

`LocalGuard` lets GET requests under `/api/extensions/files/` through from any origin, still on a loopback Host only: a sandboxed frame has an opaque origin, so its module scripts arrive with `Origin: null` and its styles with `Sec-Fetch-Site: cross-site`, which the guard refuses everywhere else. The files are the package's own and public (the contract sends them with `Access-Control-Allow-Origin: *`); every other route keeps the guard as it was.

`extensions.apply` runs an extension's ops through `dispatch` and folds the undo entries they pushed into one entry named by the extension's label (`Catalog.push_undo`). It does not hold the catalog lock across the ops, because commands that wait for a task would deadlock against the task's own changes; a person's edit made in the same instant from another window could fold into the extension's step. When an op fails, the entries already pushed are undone and taken off the redo stack, then the error goes back (-32004 in the window). The window-only groups and the commands MCP keeps with the person are refused before anything runs.

Agents: `extensions.agentList` and `extensions.run` publish `extensions.request` and wait on a `threading.Event` for the window's `extensions.reply` (5 s for the list, 150 s for a command, covering the contract's 120 s headless limit). The MCP tools run in a worker thread (`asyncio.to_thread`), so the wait does not block the event loop. With no event-stream subscriber the list comes from the engine (no permission state) and a command fails at once. `extensions` is in `WINDOW_ONLY`, so `run_command` cannot reach these commands (an agent could otherwise answer its own request); the two tools call them directly after `agents.require`.

The files route answers GET and HEAD, and the guard's exemption covers both (contract section 4, updated at 07:47); POST and every other route keep the guard. `formext_host.py` was copied again from the updated kit: a development extension's version comes from its manifest before any refusal, and a non-object `entry` or `contributes` or a non-text `entry.ui` is refused with the standard message instead of raising.

`extensions.saveFile` never replaces a file: an existing name gets ` 2`, ` 3` and so on. `extensions.manage` opens `formai://extensions?product=formlit` with the system's opener (`open`, `os.startfile`, `xdg-open`), so it works from the desktop shell and from a browser on the same computer.

---

## v0.47.4 · ffmpeg arrives on first run, from formcut-binaries (2026-10-31)

- refers-to: app/main.py :: ffmpeg_fetch.start() after the MIME lines; app/ffmpeg_fetch.py (new); app/ffmpeg_record.py (new)

The two modules are new and identical in formvis, formvfx, formwav, formlit, formpromo and formDAM. ffmpeg stays external, as formcut's does: nothing is bundled. When no ffmpeg is on PATH, the frozen engine downloads, in a background thread, the LGPL build pinned in `ffmpeg_record.py` (release 7.1.5-2, the record formcut carries) from `nodemode-dev/formcut-binaries`, checks every file for the host triple against its SHA-256 before placing any, and installs it in the shared per-person folder `formcut-binaries/ffmpeg-7.1.5-2` (Application Support on macOS, LOCALAPPDATA on Windows, XDG_DATA_HOME or ~/.local/share on Linux), so the family downloads it once. The programs get their plain names and the folder goes first on PATH, so `services/decode.py`, `services/metadata.py`, `output/export.py` and `output/slideshow.py` find them by name with no change. An ffmpeg already on PATH is used and nothing is fetched. Outside a frozen build nothing is fetched unless `FORM_FFMPEG_AUTO=1`, so tests never reach the network; `FORM_FFMPEG_AUTO=0` turns it off in a desktop build, and `FORMCUT_FFMPEG_RELEASE` points at a mirror. Checked against the real release in the formvis copy of the module (byte-identical): pins equal the record, the Linux archive downloaded, verified and ran from the new PATH entry (7.1.5, LGPL), a tampered hash installed nothing, and the background start fetched only when no ffmpeg was on PATH. Not run in a built desktop app.

## v0.47.4 · the Linux packages pull in the media plugins (2026-10-31)

- refers-to: src-tauri/tauri.conf.json :: bundle.linux (deb.recommends, rpm.recommends, appimage.bundleMediaFramework); formcompiler apps/formlit.json :: toolchain.linux_packages

The Library's video player and the Slideshow (`frontend/src/modules/library/video-player.ts`, `modules/output/slideshow.ts`) play in WebKitGTK on Linux, which decodes with GStreamer. The config now follows formdeck: the deb recommends `gstreamer1.0-plugins-base`, `gstreamer1.0-plugins-good` and `gstreamer1.0-libav`, the rpm recommends `gstreamer1-plugins-base` and `gstreamer1-plugins-good`, and the AppImage bundles the media framework. formcompiler installs the base and good sets on the Linux runner so the AppImage step finds them. apt and dnf install recommends by default; `dpkg -i` and `--no-install-recommends` skip them. On Ubuntu 24.04 `libwebkit2gtk-4.1-0` already depends on base and good but only suggests `gstreamer1.0-libav` (the H.264 and AAC decoders), so the deb recommends it. The AppImage carries base and good only, since libav would copy the runner's own FFmpeg into the app. Checked: the config parses and formcompiler's `registry.py check` passes; no Linux build was run here.

## v0.47.4 · .js, .mjs and .css keep their types on Windows (2026-10-31)

- refers-to: app/main.py :: the three mimetypes.add_type calls after the last import

Python's `mimetypes` takes file types from the Windows registry (`HKEY_CLASSES_ROOT\.js`, value `Content Type`) over its own table, and some installers and editors set `.js` to `text/plain`. On those PCs the engine served the built window's scripts as `text/plain`, WebView2 refused every module script under strict MIME checking, and the desktop window stayed blank; macOS, Linux, dev mode (Vite serves the page) and Windows PCs with the default value never showed it. The three calls pin `.js` and `.mjs` to `text/javascript` and `.css` to `text/css`, which covers `StaticFiles`, `FileResponse` and any direct `guess_type`. They sit after the last import, not above the imports: a module that re-reads the registry while importing cannot undo them, and no import follows a statement (E402). They look redundant off Windows; keep them. Repro on a Windows PC: `reg add "HKCU\Software\Classes\.js" /v "Content Type" /d "text/plain" /f`, then launch the rebuilt app; restore with `/d "text/javascript"`. Checked here: with the table poisoned to `text/plain` for js, mjs and css through `mimetypes.init(files=...)`, the three calls return `text/javascript`, `text/javascript` and `text/css`; `py_compile` passes. Not yet run on a Windows PC.

## v0.47.3 · formcompiler builds on every OS (2026-10-30)

- formlit.bat `desktop build` passes its third to ninth arguments to setup\desktop_build.bat, which passes all of them (`%*`) to `tauri.cmd build`. formcompiler's Windows line can now end in `%FORMCOMPILER_CONFIG_ARG%` (`--config <file>`), so Windows builds get the updater settings and latest.json gets a windows-x86_64 entry. With no extra arguments the build is the same as before. The macOS and Linux `setup/desktop_build` already passed `"$@"`.
- requirements_macos.txt pins `opencv-python-headless==5.0.0.93`, the version requirements.txt uses on Linux and Windows. On macOS OpenCV is built from source without FFmpeg (formcompiler sets `PIP_NO_BINARY` and `CMAKE_ARGS`; freeze_backend refuses a GPL FFmpeg library), so an unpinned name meant each build compiled whatever OpenCV was newest that day. The other macOS entries stay unpinned as before.

---

## v0.47.1 · the family test suite (2026-10-26)

- `backend/tests` (pytest 9.1.1, `backend/requirements-test.txt`) runs in CI and writes only what FAMILY_TEST_PLAN names: F1 guard, F2 consent, F3 MCP, F4 versions, F5 boot, F9 release profiles, and formlit's own P1 set (originals never modified, develop math, catalog migration, export files). No engine code changed and no bug was found.
- `conftest.py` builds the app against a temporary data folder, home and library folder, with `FORMLIT_LIBRARY_DIR` set so nothing reaches `~/Pictures`. Photos are generated with Pillow, one per test with a distinct pixel so the importer's duplicate skip never drops one.
- Differences from the family template: formlit has no `engine.json`, so the stdio relay test points `FORMLIT_MCP_URL` at the booted engine; consent has no "no window" refusal, `ask` waits `agents.WAIT_SECONDS` (120 s) for the window's answer, so the F2 tests shorten the wait and answer through `agents.respond`; every tool, read-only ones too, passes `agents.require`; the websocket probe uses `/api/terminal/probe` with an explicit loopback Host (TestClient's default Host would fail the loopback check before Origin is read) plus a positive case that reaches the route (close 4404); `http://tauri.localhost` is not in `cors_origins()` (see the 0.46.8 note) so the allowed list is formlit's five origins.
- The develop math tests render generated strips through `render.render` and compare with the closed form (exposure is a multiplication of linear light by 2^stops, within 0.012 of display value; the master curve maps the middle where the point says; white balance moves red and blue in the stated direction; black and white removes colour and the mix moves only its own colour). The numba kernel and the numpy reference are compared on the kernel's own probe in sRGB, Adobe RGB and ProPhoto (max difference under 2e-4, the bar `kernel.warm` uses).
- The migration test builds the catalog as it was before `xmp_state` and `xmp_time` were added to `photos` (the only ALTER in `Catalog.__init__`), opens it, and checks the columns, every photo, develop settings, keywords, metadata, the schema and created meta, undo and a second open.
- The first numba compile in a fresh process takes about 200 s on the 2-CPU build box and is paid once per pytest run (the cache was not written under `app/develop/__pycache__` here); the suite runs in about 4.5 minutes.

---

## Org-navi-map

```
backend/
├── formlit_engine.py              PyInstaller entry for the desktop sidecar
├── boot_backend(.bat)             dev boot with uvicorn --reload on 8390
├── oc_install(.bat)               venv and requirements install
├── requirements*.txt              pinned deps; _ml adds the AI extra, _desktop adds PyInstaller
└── app/
    ├── __init__.py                __version__
    ├── ffmpeg_fetch.py            first-run download of the pinned LGPL ffmpeg, PATH order
    ├── ffmpeg_record.py           release and per-file SHA-256 pins for that download
    ├── main.py                    FastAPI app, routers, startup and shutdown
    ├── core/
    │   ├── config.py              ports, data folders, workers, env loading
    │   └── prefs.py               JSON preferences in the data folder, including outsideAgents
    ├── engine/
    │   ├── agents.py              outside-agent consent: the gate, status and respond, the in-app token
    │   ├── terminal.py            pseudo-terminal sessions: spawn, scrollback, subscribers, restart
    │   ├── cmd_terminal.py        terminal.* commands for the dock
    │   ├── claude_code.py         finds the claude CLI, builds its MCP config, claudecode.* commands
    │   ├── boot.py                loads command modules, warms the numba kernel
    │   ├── catalog.py             SQLite catalog, Change (undo, events), schema
    │   ├── commands.py            @command registry, dispatch, resolve_ids
    │   ├── events.py              server-sent event bus
    │   ├── tasks.py               background tasks with progress and cancel
    │   ├── query.py               photo queries, smart rules, text filter, facets
    │   ├── records.py             row decoding, summaries and details
    │   ├── presets.py             develop presets, adaptive presets, search, blended previews, import and export
    │   ├── preset_library.py      the 200 researched built-ins with descriptions and tags
    │   ├── cmd_analyze.py         develop.analyze and develop.match: measurement, findings, reference matching
    │   ├── cmd_library.py         catalog, import, folders, collections, keywords, stacks, metadata
    │   ├── cmd_develop.py         settings, history, snapshots, copy and sync, Before
    │   ├── cmd_ai.py              models, AI masks, remove, merges, enhance, faces, culling
    │   ├── cmd_search.py          search.* commands: index, describe, similar, status
    │   ├── cmd_retouch.py         retouch.skin: batch skin mask and blemish heals
    │   └── cmd_output.py          export, print, book, slideshow, web, publish, map, Edit In, video, tether
    ├── develop/
    │   ├── settings.py            control table, defaults, groups, clamping
    │   ├── render.py              stage orchestration, caching, render and render_region
    │   ├── geometry.py            Frame: crop, rotation, lens warp, Upright, sampling
    │   ├── turn.py                quarter turns of the crop, masks, spots and perspective
    │   ├── planes.py              denoise, low-frequency planes, blurs
    │   ├── finish.py              numpy reference finish, overlays, output transfer
    │   ├── kernel.py              numba finish (the fast path)
    │   ├── masks.py               mask shapes, ranges, evaluation, local terms and curves
    │   ├── retouch.py             spots (heal, clone, remove) and red eye
    │   ├── colorops.py            OkLCh colour operations, mixer, Point Color, grading
    │   ├── colour.py              colour spaces, Bradford, OkLab, encodings
    │   ├── curves.py              tone LUTs, monotone point curves
    │   ├── auto.py                Auto tone, Auto white balance, Auto B&W
    │   ├── profiles.py            built-in looks baked to colour tables, .cube LUTs, profile import
    │   ├── adobe_profile.py       Adobe creative profile (.xmp RGBTable) reader and resampler
    │   ├── camera_styles.py       camera-matching styles per maker and their names
    │   ├── makernotes.py          as-shot picture style from each maker's raw maker notes
    │   ├── dcp_kernel.py          numba evaluation of DCP and look hue/saturation/value tables
    │   ├── pool.py                the one lock around every parallel numba kernel call
    │   ├── dcp.py                 DNG camera profiles applied in camera space
    │   ├── camera_look.py         fitted Camera Look from the embedded JPEG
    │   ├── lensprofile.py         DNG opcode lens profiles
    │   ├── fringe.py              defringe
    │   ├── lensblur.py            depth-driven lens blur
    │   └── output.py              ICC profile writing, 8-bit conversion
    ├── ai/
    │   ├── models.py              model catalogue, SHA-pinned downloads
    │   ├── nets.py                ONNX sessions: U2-Net, sky, depth, SAM
    │   ├── parts.py               people and landscape parts
    │   ├── people.py              per-person masks from faces
    │   ├── cull.py                sharpness, exposure, eyes, groups
    │   ├── merge.py               HDR and panorama merge
    │   ├── enhance.py             denoise, super resolution, raw details
    │   ├── upright.py             line segments, vanishing points, straighten
    │   ├── semantic.py            SigLIP tokenizer, image and text vectors, the search index
    │   ├── skin.py                blemish detection on skin, feature protection from landmarks
    │   ├── flash.py               flambient blend and darken-mode window pulls
    │   ├── shadows.py             cast shadows and reflections next to an object, for Remove
    │   └── dng.py                 linear and CFA DNG writer and reader
    ├── output/
    │   ├── export.py              export settings, render_photo, export_one, video, DNG
    │   ├── encode.py              formats, metadata filtering, EXIF and XMP, HDR encode
    │   ├── gainmap.py             HDR gain maps, SDR rendition, Ultra HDR
    │   ├── icc.py                 ICC profiles, soft proof, conversions
    │   ├── layout.py              print and book page layouts, templates
    │   ├── pages.py               PDF, JPEG pages, printers
    │   ├── slideshow.py           slideshow layout and video
    │   ├── web.py                 web galleries and FTP upload
    │   ├── publish.py             publish services, status, run, comments
    │   ├── publish_sdk.py         plug-in loader and session
    │   └── services/
    │       ├── webdav.py          WebDAV and Nextcloud plug-in
    │       └── s3.py              S3-compatible plug-in (SigV4)
    ├── services/
    │   ├── decode.py              raw and image decoding to linear Rec.2020
    │   ├── importer.py            scan, import, duplicates, transfer
    │   ├── previews.py            thumbnails, previews, sources, smart previews
    │   ├── metadata.py            EXIF, IPTC, XMP read and write
    │   ├── xmp_presets.py         Camera Raw settings to and from formlit
    │   ├── xmpwrite.py            automatic sidecar writing, conflict check
    │   ├── xmpembed.py            XMP inside JPEG, TIFF and DNG
    │   ├── rename.py              rename templates
    │   ├── lensdb.py              Lensfun database
    │   ├── tether.py              gphoto2 and digiCamControl sessions
    │   ├── watch.py               auto import folder watcher
    │   └── catalog_io.py          Export as Catalog, Import from Another Catalog
    └── routers/
        ├── __init__.py            router list
        ├── commands.py            /api/commands and /api/batch
        ├── events.py              /api/events
        ├── photos.py              thumbs, previews, originals, render, masks
        ├── files.py               file browser, uploads
        ├── faces.py               face crops
        ├── output.py              exported files, slideshow audio
        ├── system.py              health, version, capabilities
        └── mcp.py                 MCP server: tools, prompts, sessions, consent gate, window bridge
```

---

## Table of contents

- [formlit_engine.py](#formlit-engine)
- [app/core/config.py](#core-config)
- [app/core/prefs.py](#core-prefs)
- [app/engine/agents.py](#engine-agents)
- [app/engine/terminal.py, cmd_terminal.py, routers/terminal_socket.py](#engine-terminal)
- [app/engine/claude_code.py](#engine-claude-code)
- [app/engine/boot.py](#engine-boot)
- [app/engine/catalog.py](#engine-catalog)
- [app/engine/commands.py](#engine-commands)
- [app/engine/cmd_library.py](#engine-cmd-library)
- [app/engine/cmd_develop.py](#engine-cmd-develop)
- [app/engine/cmd_ai.py](#engine-cmd-ai)
- [app/engine/cmd_output.py](#engine-cmd-output)
- [app/engine/presets.py, preset_library.py](#engine-presets)
- [app/engine/cmd_analyze.py](#engine-analyze)
- [app/develop/settings.py](#develop-settings)
- [app/develop/render.py](#develop-render)
- [app/develop/finish.py and kernel.py](#develop-finish-kernel)
- [app/develop/masks.py](#develop-masks)
- [app/develop/lensblur.py](#develop-lensblur)
- [app/develop/profiles.py, adobe_profile.py and dcp.py](#develop-profiles)
- [app/develop/reflections.py (removed in v0.2.0)](#develop-reflections)
- [app/ai/people.py](#ai-people)
- [app/ai/merge.py and enhance.py](#ai-merge-enhance)
- [app/output/export.py](#output-export)
- [app/output/encode.py](#output-encode)
- [app/output/gainmap.py](#output-gainmap)
- [app/output/layout.py and pages.py](#output-layout-pages)
- [app/output/slideshow.py](#output-slideshow)
- [app/output/publish.py and publish_sdk.py](#output-publish)
- [app/output/services/s3.py](#output-services-s3)
- [app/output/services/webdav.py](#output-services-webdav)
- [app/services/decode.py](#services-decode)
- [app/services/previews.py](#services-previews)
- [app/services/tether.py](#services-tether)
- [app/routers/output.py](#routers-output)
- [app/routers/photos.py](#routers-photos)
- [app/routers/mcp.py](#routers-mcp)
- [Files with no entries](#no-entries)

---

## formlit_engine.py {#formlit-engine}

### formlit_engine.py · main
- refers-to: formlit_engine.py :: main (startup)
- kind: explainer
- logged: v0.1.0 · 2026-10-07

The frozen entry sets `FORMLIT_DESKTOP=1` and `FORMLIT_DIST` to the bundled frontend with `setdefault`, then binds `FORMLIT_PORT` (0 picks a free port) and prints the port on its startup line; the Tauri shell reads that line. Development never runs this file.

### formlit_engine.py · usable_port
- refers-to: formlit_engine.py :: usable_port, main; src-tauri/src/main.rs :: ENGINE_PORT
- kind: rationale
- logged: v0.6.0 · 2026-10-12

The desktop shell used to start the sidecar with `FORMLIT_PORT=0`, a random port that the Form plugin's bridge could never find. It now asks for 8390, formlit's registry port. When something already listens there (a second formlit, a dev engine, another program) the sidecar must still start, so `usable_port` returns 0 and the OS picks a free port, which the shell still reads from the startup line. The probe connects to the port instead of binding it: a bind check reports the port busy while Linux holds it in TIME_WAIT after a quick relaunch, and a relaunch is exactly when 8390 has to be reusable. The plugin cannot reach a fallback engine; the window still can.

### formlit_engine.py · selfcheck
- refers-to: formlit_engine.py :: selfcheck; setup/freeze_backend(.bat) hidden imports
- kind: warning-context
- logged: v0.3.0 · 2026-10-07

The first local Linux build (v0.3.0 work) produced an engine that exited at startup: `app.engine.cmd_output` was missing from the frozen archive. `boot.load_commands` and `publish_sdk` import modules by name, and `--collect-submodules app` collected nothing, because the spec's collection step runs before the backend folder is on PyInstaller's search path (passing `--paths` did not change that). The freeze scripts now name each dynamically imported module with `--hidden-import`, and `--selfcheck` imports every command module and the built-in publish services and exits 1 if any is missing. The freeze scripts run the selfcheck on the fresh binary in `dist-engine` before copying it to `src-tauri/binaries`, and stop if it fails, so a broken engine never replaces a working one there (`desktop_dev` skips freezing when that binary exists). A new command module or publish service must be added to both lists. Since 0.47.3 the freeze scripts also put the backend folder on `PYTHONPATH` before PyInstaller runs, so the spec's `--collect-submodules app` sees the `app` package and collects every module: cmd_style, cmd_retouch, cmd_layers and cmd_color (added 2026-10-14) were in boot's list but not in the hidden imports, and the first formcompiler Linux freeze stopped on the selfcheck. The hidden-import list stays as a second line.

### formlit_engine.py · free_port
- refers-to: formlit_engine.py :: free_port, main; app/core/config.py :: engine_port, engine_url
- kind: rationale
- logged: v0.7.0 · 2026-10-12

When 8390 is taken the sidecar used to pass port 0 to uvicorn, so only the shell (reading the startup line) ever learned the real port. The terminal's `FORMLIT_ENGINE_URL` and the Claude Code MCP config need it inside the engine, so `free_port` binds port 0 once, reads the number, and the engine starts on that concrete port and writes it back to `FORMLIT_PORT`. The startup line still carries it, so the shell is unchanged.

### formlit_engine.py · serve, watch_shell; app/core/startup.py; app/core/runtime.py
- refers-to: formlit_engine.py :: serve, watch_shell, main; app/core/startup.py (new, the family's file); app/core/runtime.py (new); tests/test_startup.py (new)
- kind: explainer
- logged: unreleased, after v0.53.0 · 2026-11-19

The family's pattern for starting and stopping cleanly beside the app, on Windows too, as FormTools 0.10.0 has it. Nothing here ran on Windows or macOS, and no frozen engine was built: "frozen" in the proofs is this entry with `sys.frozen` set.

`app/core/startup.py` is FormTools's file, copied unchanged except five names at its top (`APP`, `NAMES`, `SHELL_ENV` = `FORMLIT_SHELL_PID`, `ALONE_ENV` = `FORMLIT_NO_SHELL`, `ERRORS_NAME`). `PLACES` is as it came: formlit's engine sits beside the app's program in all three install layouts (Windows install folder, `FormLit.app/Contents/MacOS`, `/usr/bin`), which `.` covers.

formlit had no engine lock and no engine log file before this. Both are new and both belong to this entry only: `python -m uvicorn app.main:app` (development, the tests' `engine` fixture, the CI probe) takes no lock, starts no log file and watches nothing, as before.

What `serve` does, in order: the bundled-frontend variables as before; the data folder and `Logs/formlit-engine.log` in it (`runtime.start_logging`, rotating, 1 MB, 3 kept), where a folder that cannot be made is one sentence on standard error and exit code 5; `startup.keep_errors` (an absent standard error goes to `Logs/formlit-engine-errors.log`); a frozen engine started with no `FORMLIT_SHELL_PID` opens the app beside it and returns 0, or says "formlit-engine is a part of FormLit and serves nothing on its own" and returns 4, with no lock and no port (`FORMLIT_NO_SHELL=1` lets a build check serve); `engine.lock` in the data folder, where a live engine whose shell lives refuses the new one with "formlit is already running on [folder] (engine process N)." and exit code 2, and an engine whose shell is gone is ended and replaced; the watch on the shell's process, which gives up the lock and leaves with code 0 within about two seconds of the shell ending; then the window key line and the server as before.

`from app.core import config` is inside the `try`: `config` makes `Cache/kernels` under the data folder when it is imported (NUMBA_CACHE_DIR), so the folder error is raised by the import, not by `data_dir()`. Seen: with the import outside, a data folder under a plain file ended in a traceback and exit code 1.

`uvicorn.run` became `uvicorn.Server(uvicorn.Config(...))` so the second `runtime.start_logging` can sit between the two: `Config` applies uvicorn's log setup, which removes every handler from the `uvicorn` loggers, and the second call puts the file handler back. Without it the log held one line. The startup line the shell reads ("Uvicorn running on http://127.0.0.1:PORT", standard error) is unchanged. The entry returns 3 when the server never started. SIGTERM gives up the lock and leaves with code 0.

Only the process named in `FORMLIT_SHELL_PID` is watched. formlit watched nothing before, so an engine started without the variable (a development run of this file, or a frozen one with `FORMLIT_NO_SHELL=1`) is not tied to its parent.

A lock from a released formlit does not exist (no release wrote one), so the "released engine" row of the pattern never applies: an engine left behind by 0.53.0 or older holds no lock and is not ended by the new one. It keeps port 8390, and the new engine takes a free port (`usable_port`). FormPortal's cleanup or a restart removes it.

Two development runs of this file on one data folder used to both serve; the second is now refused with the sentence.

Seen on Linux, with `sleep` as the stand-in shell and the real entry: second engine exit 2 with the sentence while the first kept answering `/api/health`; engine exit 0 and no lock 0.5 s after its shell was ended; a stopped (`kill -STOP`) engine whose shell was gone replaced after the five seconds, its exit 137; locks holding `not json at all`, `[1, 2]`, `{"pid": "x"}` and nothing replaced; a lock naming an unrelated `sleep` replaced and the `sleep` left running; started alone with a stand-in app in each of the three layouts exit 0, the app's mark written, no lock; with no app near exit 4 and the sentence; with the three streams closed `/api/health` answered and descriptors 0, 1 and 2 were the null device. `tests/test_startup.py` (15 tests, POSIX stand-ins) holds these.

### src-tauri/src/main.rs, engine_start.rs, win_job.rs · the shell's side of the same pattern
- refers-to: src-tauri/src/main.rs :: engine_program, forward_lines, start_engine, read_port, open_main, engine_exit_code, engine_failed, kill_backend, setup; src-tauri/src/engine_start.rs (new); src-tauri/src/win_job.rs (new, the family's file); src-tauri/Cargo.toml, Cargo.lock (windows-sys 0.61.2 under the Windows target)
- kind: explainer
- logged: unreleased, after v0.53.0 · 2026-11-19

Logged here because `src-tauri` has no log of its own. The shell was not compiled, on any system: this machine has no WebKit libraries. What was proved is listed at the end.

`win_job.rs` is FormTools's file, unchanged: `hold(&child)` puts the engine into a job object with kill-on-close, `end()` ends everything in the job. Windows closes the job when the shell ends, however it ends, and that ends the engine and what it started. `engine_start.rs` is FormTools's file with formlit's names, a two minute limit on the wait for the address (FormTools has one minute; formlit's one-file engine unpacks itself and loads more at a first start, and it had no limit at all before), and `data_folder` rewritten to mirror `app/core/config.py :: data_dir`: `FORMLIT_DATA_DIR` when it is set (a leading `~` is the home folder), else `Formlit` in the home folder, on every system. The two are kept the same by hand; the unit test `the_log_is_where_the_engine_writes_it` is where a mismatch shows.

The way taken for the plugin: formlit started its engine through tauri-plugin-shell's `sidecar`, which gives no `std::process::Child`, and `win_job::hold` takes one. The one start moved to `std::process::Command` (`start_engine`, `forward_lines`, as FormTools has them), so `win_job.rs` stays unchanged. `engine_program` finds the engine where the plugin did: `formlit-engine` (`.exe` on Windows) beside the app's own program, through `tauri::utils::platform::current_exe`. The start keeps the plugin's no-console flag on Windows. Standard input is the null device now (the plugin gave a pipe that nothing wrote to). The plugin itself stays registered; nothing else used it for the engine.

What changed in the start: `FORMLIT_SHELL_PID` is set to the shell's process id; every line of the engine's output goes into a `Tail`; `read_port` is FormTools's loop (the key and the address from either stream, the address wait limited, ten seconds for the key after the address, output read for as long as the engine lives); a missing engine program, a start that fails, an engine that stops, a wait that runs out and a window that does not build all end in `engine_failed`, which shows the sentence, the engine's last lines and the log's path in a dialog and only after the dialog closes the loading window, stops the engine and exits with code 1. Before, a missing or unstartable engine was a panic, a window that failed to build closed the loading window and left the app running with no window, and the one failure dialog came after the loading window was closed.

`kill_backend` ends the job on Windows before the kill, and waits for the engine.

Not done, on purpose: the single-instance plugin (a new crate). A second start is a second shell whose engine meets the lock and exits 2, and the person reads "FormLit could not start: another copy of its engine holds its data folder." with the first engine's own line under it.

Proved here: a scratch crate that takes `engine_start.rs` and `win_job.rs` by path passed `cargo check --target x86_64-pc-windows-msvc` with no error (rustc on this machine, windows-sys 0.61.2); `cargo test` on Linux ran the module's unit tests and FormTools's loop tests over `read_port` and `engine_exit_code` cut from this `main.rs` with `awk`, behind a stand-in `tauri` module. The `Cargo.lock` line was added by hand and proved with `cargo update --workspace --offline` on a scratch copy of `Cargo.toml` and the old lock: the result is the same file. `main.rs` as a whole was read against FormTools's, not compiled: `engine_program`, `start_engine`, `open_main`, `engine_failed` and the start in `setup` have never been built.

### app/core/startup.py · finished, gone_by
- refers-to: app/core/startup.py :: finished (new), gone_by; tests/test_startup.py :: test_a_holder_that_has_ended_but_was_not_collected_counts_as_gone_where_there_is_no_proc
- kind: warning-context
- logged: v0.55.0 · 2026-11-20

FormCut's macOS check found this in the family's file, and formlit carries the same file. Ending a leftover engine waits until it is gone (`end`, `gone_by`). `_alive_posix` asks `kill(pid, 0)`, which still answers for a process that has ended and that its parent has not collected, and it tells such a process apart only by reading `/proc`, which macOS does not have. So on macOS the wait ran out and the start was refused with "formlit could not stop an engine that was left running". It happens when the leftover engine's own parent is alive and slow to collect it; in a test the holder is the test's child, so it always happens.

`finished(pid)` asks `ps -o stat= -p <pid>` only where there is no `/proc` (never on Windows, never on Linux) and answers true for a state that starts with `Z`. `gone_by` stops waiting when the process is not alive or is finished. `alive` is unchanged, so the watch on the app (every two seconds) starts no program.

Seen on Linux with `PROC` pointed at a folder that does not exist: with `finished` in the file and not yet used by `gone_by`, the new test failed with that sentence after ten seconds; with the change it passes, and the whole file is 16 passed. Not run on macOS.

### src-tauri/src/engine_start.rs · ADDRESS_WAIT; setup/freeze_backend, setup/freeze_backend.bat · the engine without a console
- refers-to: src-tauri/src/engine_start.rs :: ADDRESS_WAIT, tests::a_wait_that_runs_out_says_how_long_and_for_what; setup/freeze_backend :: windowed; setup/freeze_backend.bat :: WINDOWED
- kind: decision
- logged: v0.55.0 · 2026-11-20

Logged here because `src-tauri` and `setup` have no log of their own. The owner's decision for the whole family: the shell waits 90 seconds for the engine's address, in every app. formlit had 120 s, chosen in 0.54.0 for a slow first start of its one-file engine; it is 90 s now, and the dialog's sentence says "waited 90 seconds".

The owner's decision for the whole family: a Windows engine is packaged with no console window, as FormWeb's is. Both freeze scripts give PyInstaller `--noconsole` on Windows unless `FORMLIT_ENGINE_WINDOWED=0`; macOS and Linux builds are unchanged. `formlit_engine.py` already replaces a missing `sys.stdin`, `sys.stdout` or `sys.stderr` with the null device before anything else (see the entry "the engine starts without output streams"), so `--selfcheck`, which the scripts run on the built engine, does not stop on a stream that is `None`.

Proved here: `bash -n setup/freeze_backend`; the `.bat` was read, not run. The scratch crate's loop test for a silent engine ran out after 90 s. No Windows build has shown the windowed engine.

---

## app/core/config.py {#core-config}

### app/core/config.py · NUMBA_CACHE_DIR
- refers-to: app/core/config.py :: module bottom
- kind: warning-context
- logged: v0.1.0 · 2026-10-07

`NUMBA_CACHE_DIR` is set at import, before anything imports numba, so the compiled kernel is cached in the data folder and later warms in about 0.3 s instead of recompiling. Moving it below a numba import silently disables the cache.

### app/core/config.py · previews_dir, masks_dir, faces_dir
- refers-to: app/core/config.py :: previews_dir
- kind: rationale
- logged: v0.1.0 · 2026-10-07

Caches sit beside the catalog file, not in the data root, so two catalogs never share previews or masks keyed by the same photo id.

---

## app/core/prefs.py {#core-prefs}

### app/core/prefs.py · outsideAgents, CHOICES
- refers-to: app/core/prefs.py :: DEFAULTS, CHOICES, update; app/engine/agents.py :: setting
- kind: rationale
- logged: v0.6.0 · 2026-10-12

Whether outside agents may use formlit is a preference like the others, kept in `preferences.json` in the data folder, so it survives restarts and belongs to the person, not to a catalog. The default is `ask`. `CHOICES` lists the values a text preference may take and `update` refuses anything else, so the file cannot hold a value the gate does not understand; `agents.setting` also reads an unknown stored value as `ask`, the safe reading of a damaged file.

---

## app/engine/agents.py {#engine-agents}

### app/engine/agents.py · require
- refers-to: app/engine/agents.py :: require, WAIT_SECONDS, POLL_SECONDS; app/routers/mcp.py :: call_tool
- kind: rationale
- logged: v0.6.0 · 2026-10-12

Every MCP tool call passes `require` before it runs. `allowed` returns at once and `blocked` raises a refusal that names Preferences, AI agents. `ask` publishes `agents.consent` so the window can show its prompt, then polls the preference every quarter second for up to two minutes; polling is what lets a click in the window, a change in Preferences or `prefs.set` from the CLI all release the call without a separate wake-up channel. The wait is an `await` on `asyncio.sleep`, so the engine keeps serving the window and its other requests; a thread-blocking wait would freeze the very window the person has to answer in. After two minutes the call is refused with a sentence that tells the agent to ask the person to open formlit and not to retry in a loop.

### app/engine/agents.py · _later, Not now
- refers-to: app/engine/agents.py :: respond, _later, require
- kind: rationale
- logged: v0.6.0 · 2026-10-12

Not now must refuse the calls that are waiting without changing the setting, and must not poison calls that arrive afterwards. A counter does that: each waiting call remembers its value when it started, `respond("later")` bumps it, and only calls that started before the bump are refused. The agent's next call asks again, which is what Not now means.

### app/engine/agents.py · one setting for every client, _seen
- refers-to: app/engine/agents.py :: note, status, MAX_SEEN; app/routers/mcp.py :: _caller
- kind: rationale
- logged: v0.6.0 · 2026-10-12

The setting is global, not per client. Names come from the client itself (`clientInfo`, or `x-formlit-agent` from `./formlit mcp`), so they label the prompt and the Seen list and are never an identity to trust or to allow on their own. `_seen` keeps at most 40 names and drops the least recent, so a client that invents a new name for every call cannot grow it.

### app/engine/agents.py · pending, a window that connects late
- refers-to: app/engine/agents.py :: status (pending), _waiting; frontend/src/modules/shared/agent-consent.ts
- kind: explainer
- logged: v0.6.0 · 2026-10-12

The plugin's bridge opens the desktop app when its first call finds no engine, so the window can connect after `agents.consent` was published and the event is gone. `status` therefore lists the calls still waiting, and the window reads it when its event stream says hello or resyncs and shows the prompt for any call that is pending.

### app/engine/agents.py · scope, respond
- refers-to: app/engine/agents.py :: respond; app/routers/mcp.py :: BLOCKED; setup/freeze_backend(.bat) hidden imports
- kind: warning-context
- logged: v0.6.0 · 2026-10-12

The gate covers the MCP surface, which is what the plugin and `./formlit mcp` use. The window, the CLI and the REST commands on the loopback address are the person's own and are not gated, so a program the person runs on the same computer can call them, as the window does. `agents.respond` is the answer to the prompt, so it is in the MCP `BLOCKED` set: an agent that could call it through `run_command` would approve itself. The module is imported by name from `boot.COMMAND_MODULES`, so it is also a `--hidden-import` in both freeze scripts.

---

### app/engine/agents.py · INAPP_TOKEN, the inapp channel
- refers-to: app/engine/agents.py :: INAPP_TOKEN, INAPP_CLIENT, require; app/routers/mcp.py :: _caller; app/engine/claude_code.py :: mcp_config
- kind: rationale
- logged: v0.7.0 · 2026-10-12

Claude Code started from the dock is the person's own action in the window, so asking them again whether "an outside agent" may use formlit would be noise. The engine makes a random token per run and puts it only in the MCP config it hands to the Claude Code it spawns; `_caller` maps a request carrying it in `x-formlit-inapp` to the `inapp` channel and the name Claude Code in formlit. `require` lets `inapp` through under Ask but still refuses it under Block, because Block is the person's standing answer. The token never leaves the engine and its children, and a new one is made at every start, so a leaked config stops working on restart.

---

## app/engine/terminal.py, cmd_terminal.py, routers/terminal_socket.py {#engine-terminal}

### app/engine/terminal.py · Session, _pump, gen
- refers-to: app/engine/terminal.py :: Session, _pump, _spawn, restart, close
- kind: explainer
- logged: v0.7.0 · 2026-10-12

Ported from Format's terminal. Each session owns a pseudo-terminal process (ptyprocess on macOS and Linux, pywinpty on Windows) read by one daemon thread, keeps the last 256 KB as scrollback for a window that attaches late, and fans output to WebSocket subscribers through the event loop with `call_soon_threadsafe`. `gen` counts restarts: a pump thread belonging to an older process returns without touching the session, so the old shell's last bytes and its exit never reach a restarted tab. A session keeps its argv and env, so Restart on a Claude Code tab starts Claude Code again rather than a shell. `start` and `stop` are routers' startup and shutdown hooks; `stop` ends every shell with the engine.

### app/engine/terminal.py · base_env
- refers-to: app/engine/terminal.py :: base_env
- kind: rationale
- logged: v0.7.0 · 2026-10-12

Shells get `FORMLIT_ENGINE_URL` and `FORMLIT_MCP_URL` (the second is what `setup/mcp_stdio.py` reads), so `./formlit mcp` and `./formlit cli` reach this engine even on a fallback port. The repo folder goes on the PATH only in a source checkout; a frozen engine has no repo folder.

### app/engine/cmd_terminal.py · mutates False
- refers-to: app/engine/cmd_terminal.py
- kind: rationale
- logged: v0.7.0 · 2026-10-12

Terminal commands change nothing in the catalog, so they are not mutating; that keeps them out of undo and the revision counter.

### app/routers/terminal_socket.py · origin check
- refers-to: app/routers/terminal_socket.py :: _local, attach
- kind: warning-context
- logged: v0.7.0 · 2026-10-12

Browsers apply no CORS to WebSockets, so any web page could otherwise open `ws://127.0.0.1:8390/api/terminal/{id}` and type into a shell. The socket refuses an Origin that is not loopback or Tauri (close code 4403); clients that send no Origin are local programs. Session ids are 48 random bits and are only listed through `terminal.list`, which outside agents cannot call.

---

## app/engine/claude_code.py {#engine-claude-code}

### app/engine/claude_code.py · cli, _from_login_shell
- refers-to: app/engine/claude_code.py :: cli, CANDIDATES, SYSTEM_PATHS, _from_login_shell
- kind: rationale
- logged: v0.7.0 · 2026-10-12

A desktop app opened from the Finder or a launcher gets a minimal PATH, so `shutil.which` alone misses most Claude Code installs. The search goes `FORMLIT_CLAUDE_BIN`, the PATH, the installer folders Format checks, then asks the person's login shell (`command -v claude`), which sees whatever their profile adds (nvm, volta, brew).

### app/engine/claude_code.py · argv, child_env
- refers-to: app/engine/claude_code.py :: argv, child_env, mcp_config, NOTE
- kind: rationale
- logged: v0.7.0 · 2026-10-12

Claude Code runs interactively in a dock tab, the way the person would run it in a terminal, with `--mcp-config` adding formlit over HTTP (the person's own MCP servers stay), `--allowedTools mcp__formlit` so formlit's tools do not ask per call, and `--append-system-prompt` telling it where it is. On macOS and Linux it is started through the login shell (`shell -l -c "exec claude ..."`) so an npm-installed `claude` finds its node. `CLAUDE*` variables are dropped from its environment except the sign-in ones, as Format does, so a formlit started from inside another Claude Code session does not make the child think it is nested. A prompt from the Ask line becomes the first message when Claude Code starts, or is typed into the running tab followed by Enter.

---

## app/engine/boot.py {#engine-boot}

### app/engine/boot.py · _warm
- refers-to: app/engine/boot.py :: _warm
- kind: warning-context
- logged: v0.1.0 · 2026-10-07

Until the numba kernel is warm, `kernel.best_finish` falls back to the numpy reference finish, which holds several full-size float arrays (band weights alone are 8 floats a pixel). A full-size export of a 24 MP raw in that window peaks far higher than with the kernel. The warm thread starts at boot; with the cache in place it finishes in well under a second.

---

## app/engine/catalog.py {#engine-catalog}

### app/engine/catalog.py · Change.insert
- refers-to: app/engine/catalog.py :: Change.insert (photos branch)
- kind: rationale
- logged: v0.1.0 · 2026-10-07

SQLite reuses the highest rowid once the last rows are deleted (undoing an import does exactly that), and preview files are named `{pid}-{rev}-{size}`. A new photo with a reused id and develop_rev 0 used to show the removed photo's thumbnail. Inserting a photos row now calls `previews.drop_source` and `previews.clear` for the id. Undo and redo re-insert through `_apply`, not `insert`, so a redo keeps its own valid cache.

### app/engine/catalog.py · Change and undo
- refers-to: app/engine/catalog.py :: Catalog._apply, undo
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Each change keeps its operations (insert, update with before and after, delete, meta). Undo replays them reversed; events are published after commit with the photo ids added, removed and changed (with the changed fields), and the lists touched.

### app/engine/catalog.py · Change.moved, the move operation
- refers-to: app/engine/catalog.py :: Change.moved, Catalog._apply, undo, redo, keyword_id; cmd_library.py :: rename_photos, folder_update, _remove, delete
- kind: rationale
- logged: v0.3.2 · 2026-10-08

Undo used to restore only the catalog: undoing Rename Photos or Rename Folder left the files under their new names, so the photos went missing. A command that moves a file or folder now records `ch.moved(src, dst)` in its change; `_apply` checks every move first (the source must exist and the target must be free), then renames on disk in replay order, so undo and redo move the files with the rows. If a check fails, nothing is applied and the entry goes back on its stack, so the user can fix the clash and try again (which paths count as free: the next entry). Delete from Disk is not undoable (the files are in the system trash, which formlit cannot reach on every platform), so its catalog removal is recorded with `undoable=False` and the confirmation says so. `keyword_id` refuses an empty or non-text keyword, which had created keyword 0 and stray one-letter keywords.

### app/engine/catalog.py · Catalog._apply, a chain of moves; Change.put_back
- refers-to: app/engine/catalog.py :: Catalog._apply, _same_file, Change.put_back, undo, redo
- kind: fix
- logged: v0.64.2 · 2026-12-25

The check of every move looked only at the disk as it was before the first one, so renumbering `Shoot-2, -3, -4` to `Shoot-1, -2, -3` could never be undone: each name is free only once the move before it has run, and the entry then blocked everything under it on the stack. The check now walks the moves in replay order and knows which names the earlier ones leave (`left`) and make (`made`). `folded` with `samefile` is for disks that do not tell `Shoot-3.JPG` from `Shoot-3.jpg` (Rename Photos lowers the extension): there the target exists, but as the file an earlier move takes away. A clash from outside still refuses with nothing applied. When a rename fails half way (a file held open on Windows), the moves already made are put back with the rolled-back rows.

### app/engine/catalog.py · Catalog.untrimmed · app/engine/cmd_extensions.py · apply
- refers-to: app/engine/catalog.py :: Catalog.untrimmed, undo_depth, change, push_undo; app/engine/cmd_extensions.py :: apply
- kind: fix
- logged: v0.64.2 · 2026-12-25

`extensions.apply` finds its own entries by the length of the undo stack before the first op. With 300 entries on the stack each new one pushed the oldest out, the length stayed 300, and so a failed change was not taken back and a successful one had no step of its own. The stack is not trimmed while the ops run and goes back to `UNDO_DEPTH` afterwards, which also covers a change of more than 300 ops.

### app/engine/catalog.py · claim, release, working, switching · app/engine/tasks.py · APART
- refers-to: app/engine/catalog.py :: claim, release, working, switching; app/engine/tasks.py :: APART, start; app/engine/cmd_library.py :: _switch_catalog, _become_catalog; app/services/importer.py :: import_files; app/services/watch.py :: _loop; app/services/xmpwrite.py :: flush
- kind: fix
- logged: v0.64.2 · 2026-12-25

A catalog switch closed the database under running work. An import asks `catalog.get()` again for every photo, so after the switch it raised on the closed catalog, and a Move import had by then taken the files off the card without registering them anywhere. Work now claims the open catalog by its label and a switch is refused, with the labels, while there is a claim; it waits two seconds first, because Auto Import claims it for a moment on each tick. A task holds its claim from `start`, not from its first line, because a queued task already carries photo ids of this catalog. `APART` are the tasks that never touch a catalog. A task cannot start while a switch is under way, for the same reason; `import_files` and the watcher wait, because they carry paths and read their settings afterwards. The watcher is restarted after the switch, not inside it, where it would be waited for while it waits. Metadata still due to be saved (1.5 s after a change) is saved before the switch, or its ids would be looked up in the other catalog.

### app/engine/catalog.py · carry; app/engine/cmd_library.py · photo_move, folder_move can be undone
- refers-to: app/engine/catalog.py :: carry, Catalog._apply; app/engine/cmd_library.py :: photo_move, folder_move
- kind: fix
- logged: v0.64.2 · 2026-12-25

Undo skipped Move Photos and Move Folder, although what they moved can be moved back. They now record their moves like Rename Photos. Move to Selects, Move to Session Trash and Move Back to Capture go through `photo_move` and can be undone too; the session's settings file for the photo is written again at its old place by the saver. A move can cross drives, where `rename` fails with EXDEV, so replay goes through `carry`, which then copies and removes as the command itself does. `put_back` uses it too, or a replay that fails half way could not be taken back between drives; and a copy that breaks off (a full drive) is deleted, or it would be in the way of the next try. When the folder a photo came from is not there (a card that was taken out), Undo says which folder is offline and keeps the step, as it does for a file in the way.

---

## app/engine/commands.py {#engine-commands}

### app/engine/commands.py · dispatch
- refers-to: app/engine/commands.py :: dispatch
- kind: warning-context
- logged: v0.1.0 · 2026-10-07

Unknown parameters are rejected, so a renamed parameter breaks callers loudly. The CLI parses every `key=value` as JSON when it can, so numbers arrive as ints: commands that need strings convert explicitly (`tether.set` calls `str()` on its key and value for this reason).

### app/engine/commands.py · _typed
- refers-to: app/engine/commands.py :: _typed, dispatch
- kind: rationale
- logged: v0.3.2 · 2026-10-08

An engine sweep of 3,100 calls found 90 that ended in a 500 (AttributeError, IndexError, OverflowError and similar) because a parameter of the wrong type reached the command. `dispatch` now checks every declared parameter against its schema type before the call: integers and numbers (numeric strings are converted, NaN and infinity refused, `minimum` and `maximum` enforced), booleans (0 and 1 accepted), strings (numbers converted), objects and arrays (`ids` may also be one id, "selection" or "active"), and `enum`. `None` always passes through, because several commands give it a meaning (a `null` parent is the top level for keywords and collections). The parameters must be an object. After this, the same sweep ends in three 500s, all fixed in their commands.

---

## app/engine/cmd_library.py {#engine-cmd-library}

### app/engine/cmd_library.py · remove
- refers-to: app/engine/cmd_library.py :: photo remove
- kind: rationale
- logged: v0.1.0 · 2026-10-07

Removing the top photo of a stack left the others hidden behind a missing top. Remove now renumbers the stack, or dissolves it when one photo is left.

### app/engine/cmd_library.py · keyword and stack integrity, folder prefixes
- refers-to: app/engine/cmd_library.py :: keyword_update, keyword_merge, _keyword_tree, keyword_delete, stack_group, folder queries; query.py :: like_under, _folder_ids, collection_descendants; tasks.py :: start
- kind: rationale
- logged: v0.3.4 · 2026-10-08

From the command sweep: a keyword could be renamed to blank or to a sibling's name (an IntegrityError), moved under a keyword that does not exist or under itself or a child (which made the recursive queries loop while holding the catalog lock), and merged into a keyword that does not exist or into its own child. All are now refused with a sentence, and every recursive keyword and collection query uses `UNION` rather than `UNION ALL`, so a cycle already in a catalog ends instead of looping. Stacking photos that were already stacked left one-photo stacks behind and accepted duplicates and missing ids; `stack.group` now de-duplicates, keeps only existing photos and tidies the stacks they left. Folder subtree queries matched `_` and `%` in folder names as wildcards (removing a folder `a_b` also removed `aXb`); `like_under` escapes them. A cancelled task now ends as `cancelled`, not `done`, and the interface treats both as finished.

### app/engine/query.py · _through, compile_rule (dates), parse_text
- refers-to: app/engine/query.py :: _DAY, _through, compile_rule, parse_text
- kind: fix
- logged: v0.64.2 · 2026-12-25

Dates are text, so `2026-05-31T10:00:00` sorts after `2026-05-31`, and "is before" or "is in the range" left out the whole last day. An upper bound that names a day, a month or a year now gets a `~`, which sorts after every character a stored time can hold, so it takes everything that begins with the bound: also the last month of `2026-01` to `2026-05`, fractions of a second and a time zone. A bound with a time stays as it is. Lower bounds were right. `<` and `>` keep their meaning (`< 2026-06-01` is still May and earlier), and "is" with a bare day means that day. In the search field `date>=2026-05-01` was read as `date:2026-05-01`; it compares now.

### app/engine/query.py · compile_rule, File Type is Image
- refers-to: app/engine/query.py :: compile_rule; frontend src/modules/library/smart.ts :: CHOICES.kind
- kind: fix
- logged: v0.64.2 · 2026-12-25

The editor offered Image, a value `decode.kind_of` never stores, so such a collection stayed empty and "is not Image" held everything. Collections saved with it exist, so `image` keeps a meaning instead of being dropped: every kind that is not raw, video or other. The editor also lists the stored kinds one by one; a new kind in `kind_of` needs a line there.

### app/engine/query.py and callers · photo ids as one JSON parameter
- refers-to: app/engine/query.py :: source_clause (previousImport, ids); app/engine/cmd_library.py :: stack_auto, folder_sync, photo_move; app/engine/cmd_output.py :: _aspects, gps_lookup, gps_tracklog; app/output/slideshow.py :: clips; app/services/xmpwrite.py :: check
- kind: fix
- logged: v0.64.2 · 2026-12-25

SQLite takes at most 32766 parameters in a statement, so Previous Import after a larger import, and every command given a selection that large, ended in "too many SQL variables". A list of photos goes in as one JSON text read by `json_each`, as the describe rule already did. New queries over a person's photos should do the same, or work in chunks.

### app/engine/query.py · like_under, a drive's top folder · app/engine/cmd_library.py · _repath
- refers-to: app/engine/query.py :: like_under; app/engine/cmd_library.py :: _repath
- kind: fix
- logged: v0.64.2 · 2026-12-25

`E:\` and `\\nas\photos\` end in a separator, so `like_under` asked for `E:\\%` and Synchronize, Remove Folder and Update Folder Location passed over every subfolder. The end is stripped before the pattern is made; the exact match beside it still gets the path as stored. Now that the subfolders are found, `_repath` joins the rest of each path with the new folder instead of gluing the two texts together, which would have made `F:\PhotosDCIM` out of `E:\DCIM` (and `F:\\DCIM` when the new place is itself a drive's top folder). Tried with `PureWindowsPath` on Linux, not run on Windows.

### app/engine/cmd_library.py · collection rules and parents, photo.readMetadata
- refers-to: app/engine/cmd_library.py :: collection_create, collection_update, _collection_descendants; query.py :: validate_rules, compile_rules, RULE_OPS
- kind: rationale
- logged: v0.3.2 · 2026-10-08

One smart collection saved with malformed rules (`{"rules": "zzz"}`) made `library.tree` fail with a 500 until it was deleted, and a rule with an unknown field matched every photo. Rules are now validated when a smart collection is created or edited (known field, known operator, a single value except for between, nesting at most 8 deep), and `compile_rules` skips anything malformed already in a catalog (a broken rule matches nothing rather than everything, and its arguments are discarded so the others stay aligned). A collection cannot be moved into itself or one of its own children, which would loop in the recursive queries, and a new collection's parent and photos must exist.

### app/engine/cmd_library.py · WATCH, changed_files, folder.synchronize
- refers-to: app/engine/cmd_library.py :: changed_files, folder_synchronize
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Files edited elsewhere (Edit In, other apps) are found by size and modification time; their previews and decoded source are dropped and `develop_rev` bumped so every view re-renders. Synchronize is scoped to the folder and its subfolders; a dry run returns what would change, and Remove Missing only touches that folder.

---

## app/engine/cmd_develop.py {#engine-cmd-develop}

### app/engine/cmd_develop.py · before_of
- refers-to: app/engine/cmd_develop.py :: before_of, develop.setBefore
- kind: explainer
- logged: v0.1.0 · 2026-10-07

The Before state is stored in catalog meta under `before:{pid}`; without it Before is the defaults. It can be set from the After, the defaults, a history step or a snapshot, and swapped with the After.

---

## app/engine/cmd_ai.py {#engine-cmd-ai}

### app/engine/cmd_ai.py · adapt, ensure_masks
- refers-to: app/engine/cmd_ai.py :: adapt, ensure_masks, missing_bitmaps
- kind: rationale
- logged: v0.1.0 · 2026-10-07

AI mask bitmaps live per photo at `Masks/{pid}/{key}.png`, so a mask that reaches another photo (sync, paste, preset, virtual copy, import with a preset) has no bitmap there. `adapt(pids)` recomputes the missing ones in the background after those commands; `ensure_masks` recomputes synchronously inside export so a file never ships with an empty mask.

### app/engine/cmd_ai.py · _people
- refers-to: app/engine/cmd_ai.py :: _people, ai/people.py persons
- kind: rationale
- logged: v0.1.0 · 2026-10-07

Connected components seed people only when the face model is not installed; with faces available, components produced false people in photos without anyone in them.

### app/engine/cmd_ai.py · develop.findDust
- refers-to: app/engine/cmd_ai.py :: find_dust
- kind: rationale
- logged: v0.1.0 · 2026-10-07

A plain threshold found about 200 false spots on textured photos. The criterion is a signal-to-noise test: the dip must exceed `max(k, (12 - 6 * sensitivity) * ring)` where `ring` is the local noise around it.

### app/engine/cmd_ai.py · _fill_hole alpha mode
- refers-to: app/engine/cmd_ai.py :: _fill_hole
- kind: rationale
- logged: v0.1.0 · 2026-10-07

Remove People fills showed ghost outlines; the alpha patches take their grain from outside the hole and feather into it.

### app/engine/cmd_ai.py · find_faces, SAME_FACE, _own_keyword, people_name, people_rename
- refers-to: app/engine/cmd_ai.py :: find_faces, faces_add, SAME_FACE, _own_keyword, people_name, people_rename; app/engine/cmd_library.py :: keyword_delete, keyword_merge
- kind: fix
- logged: v0.64.2 · 2026-12-25

Find Faces keeps the confirmed faces of a photo and added every detection again beside them, so each run doubled a person's count. A detection that overlaps a kept face by more than 0.3 is now that face; 0.3 is the overlap at which the detector itself sees one face and at which a drawn region takes a detection's features. Suggestions doubled by earlier versions go away at the next run; ones that were confirmed have to be deleted by hand.

`people.keyword_id` outlived its keyword, and SQLite gives a freed id to the next keyword, so naming Carl could tag the photo with Beach. Deleting a keyword now clears the reference in the same undo step and merging it points the person at the keyword that stays. `_own_keyword` trusts a reference only when the keyword is marked as a person's or carries the person's name; anything else is a leftover of an earlier version, and the next naming makes People|Carl again. Rename Person renamed the leftover's keyword as well.

Renaming a person to a name in use ended in the text of the database error. It is refused with a sentence. Joining the two silently was the other choice; it cannot be told from a typing mistake, and the way to do it on purpose is there already.

---

## app/engine/cmd_output.py {#engine-cmd-output}

### app/engine/cmd_output.py · slideshow.layout
- refers-to: app/engine/cmd_output.py :: slideshow_layout
- kind: explainer
- logged: v0.1.0 · 2026-10-07

With Fit to Music on, every still slide gets `seconds` from `slideshow.still_seconds`, so the in-app player and the running time match the exported video. Clip slides carry their own `seconds` and `clip`.

### app/engine/cmd_output.py · publish.createService
- refers-to: app/engine/cmd_output.py :: publish_create_service
- kind: rationale
- logged: v0.1.0 · 2026-10-07

The kind is not an enum in the schema because plug-in kinds load at run time; the command checks folder, ftp and the loaded plug-ins instead.

---

## app/engine/presets.py {#engine-presets}

### app/engine/presets.py · builtin_id, _id_part, LEGACY_SLUGS
- refers-to: app/engine/presets.py :: builtin_id, _id_part, LEGACY_SLUGS, all_presets; setup/agents.py :: presets_reference
- kind: warning-context
- logged: v0.46.2 · 2026-10-23

Built-in preset ids are slugs of the group and the name, and saved favourites, history, stacks and agent scripts keep them. The owner's trademark plan (2026-10-23) renamed the "Adaptive:" groups to "Adaptable:" and "Sharpen Adobe Sample Balanced" to "Sharpen Balanced Start"; ids stay as they were (the owner's T5: labels change, ids do not). `_id_part` maps an `adaptable-` group slug back to `adaptive-` and `LEGACY_SLUGS` keeps the renamed preset's old slug. All 978 ids were compared before and after the rename and are identical. Every place that makes a built-in id must call `builtin_id` (all_presets and the agents reference do); a new rename adds its old slug to `LEGACY_SLUGS`. Removed, for the record: `"id": f"builtin:{_slug(p['group'])}/{_slug(p['name'])}"` in all_presets and the same f-string in setup/agents.py.

### app/engine/preset_library.py, presets.py · five presets retuned
- refers-to: preset_library.py :: Teal and Orange, Moody Green, Portra Style, Tri-X Style, NOTES["Matte Fade"]; presets.py :: Matte Fade
- kind: rationale
- logged: v0.46.2 · 2026-10-23

The owner's copyright plan (C2, approved 2026-10-23). Five presets said their values came from someone else's preset ("matching a real exported Cinematic Teal and Orange preset", "after a real Moody PNW preset", "from a real Kodak Portra 400 preset's values", "from a real Kodak Tri-X 400 preset", "Matte look from a real exported preset"). Each was retuned with formlit's own values, the same look in a lighter hand (less contrast and grain, slightly different grading hues), and the source note was taken out of the description and its translation key. Values before, for the record: Teal and Orange light -0.1/24/-40/30/15, grading sh 209,20 mid 35,7 hi 36,15 blending 75 balance -30, mixer green -60,-40 blue 0,-20 orange sat 10, grain 15/25/50, vignette -10; Moody Green light -0.5/38/-75/75/25, dehaze 10, saturation -45, mixer green 50,-60 yellow 0,-30 orange lum 80, grading sh 260,10 hi 160,10 blending 75, grain 30/32/55; Portra Style light 0.5/-8/-55/32/-2/12, grading sh 210,8 hi 45,12 blending 50, mixer orange -3,-5,15 yellow -8 green 15,-22 aqua 0,-10 blue -5,-15,-10, grain 28/25/50; Tri-X Style contrast 35, highlights -14, shadows 25, whites 15, blacks -30, bw red 30 orange 20 yellow -5 green -25 blue -40 magenta -5, grain 55/35/65; Matte Fade contrast -20, highlights -25, shadows 15, whites 10, dehaze -8, saturation -8, vibrance -5. The new values were chosen here and not rendered against test photos. New presets take their values from formlit's own tuning or from published technique articles, never from another vendor's or creator's preset file.

### app/engine/presets.py, preset_library*.py, cmd_library.py, query.py, services/previews.py · vendor names out
- refers-to: the "Adaptable:" preset groups (presets.py, preset_library.py, preset_library_2.py, preset_library_3.py), "Sharpen Balanced Start" (preset_library_1.py), "Define Brows" description (preset_library.py); library.buildSmartPreviews and library.discardSmartPreviews labels, progress and change labels (cmd_library.py); the smartPreview query column (query.py); the missing-original message (previews.py)
- kind: rationale
- logged: v0.46.2 · 2026-10-23

The owner's approved rename table: Lightroom's "Smart Previews" are formlit's Intelligent Previews, Lightroom's "Adaptive" preset groups are "Adaptable:" groups, and no preset name or description names Adobe. Command ids (`library.buildSmartPreviews`, `library.discardSmartPreviews`), the task id `smartPreviews`, the `smart_preview` column and the `smartPreview` query field keep their names. The window's translation keys were renamed in place, so each language keeps its entry; their translated values still use the old words and are reviewed in the translation pass.

### app/engine/presets.py · user_file
- refers-to: app/engine/presets.py :: user_file, delete, update; output/export.py :: delete_preset
- kind: warning-context
- logged: v0.3.2 · 2026-10-08

A user preset id is `user:` plus a path under the Develop presets folder. `preset.delete` and `preset.update` joined that path without checking it, so `user:/any/file` or `user:../../x` deleted or overwrote any file the engine could reach, including over MCP. `user_file` resolves the id, requires a `.flpreset` inside the presets folder that exists, and answers 404 otherwise. Export presets are deleted only when their id is one `list_presets` returns.

### app/engine/presets.py · create, _save, _add · app/output/export.py · save_preset
- refers-to: app/engine/presets.py :: create, _user_presets, _save, _add, import_presets; app/output/export.py :: save_preset; frontend src/modules/develop/left.ts :: develop.newPreset
- kind: fix
- logged: v0.64.2 · 2026-12-25

A preset's file is named by its slug, which keeps only a to z and 0 to 9. "Warm Look" and "Warm-Look" shared a file, and every name in Japanese, Chinese, Cyrillic, Greek or Arabic became `preset.flpreset`, so each new preset replaced the one before without a word. The file now takes a free name (`-1`, `-2`); the name people see is in the file, and ids of saved presets do not change. The same name in the same group is refused with the way to replace it, and the dialog comes back with what was typed. An import cannot ask: a preset already there with the same settings is left alone, one with other settings comes in as "Name 2". `.flpreset` files go the same way instead of being copied over a file of the same name. Export presets had the smaller form of it (`Web 1/2` and `Web 1:2`); saving one under its own name still updates it, which is the only way to.

### app/engine/presets.py · merge_masks, adaptive built-ins
- refers-to: app/engine/presets.py :: merge_masks
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Applying a preset with masks merges them into the photo's masks (scaled by the preset amount) rather than replacing them; the nine adaptive built-ins (sky, subject, portrait) carry AI mask shapes that `adapt` computes per photo.

### app/engine/presets.py · profile ids that did not exist
- refers-to: app/engine/presets.py :: BUILTIN (Golden Negative, Faded Print, Chrome Slide, Teal Night, Warm Glow, Sepia Tone, Selenium Tone, Infrared Dream, Matte Fade, Pastel Day, Earth Tones, Vintage Vignette); app/develop/profiles.py :: BY_ID
- kind: warning-context
- logged: v0.8.0 · 2026-10-13

Twelve of the original built-ins named profiles (`fl.film.warm`, `fl.film.faded`, `fl.film.slide`, `fl.film.matte`, `fl.cine.teal`, `fl.cine.golden`, `fl.bw.sepia`, `fl.bw.selenium`, `fl.bw.ir`, `fl.muted.pastel`, `fl.muted.earth`) that `profiles.py` never defined, and an unknown profile id is ignored, so Sepia Tone and Selenium Tone changed nothing at all and the others did only their extra sliders. They are now explicit settings (treatment, B&W mix, grading, the matte curve) or point at profiles that exist. Every built-in is checked against `profiles.BY_ID`, the control ranges and the sanitizer before a change ships.

### app/engine/preset_library.py · where the values come from
- refers-to: app/engine/preset_library.py :: LIBRARY, MATTE, NOTES; .claude/skills/formlit-driving/references/editing-guide.md
- kind: rationale
- logged: v0.8.0 · 2026-10-13

134 presets in Adobe's preset categories (Portrait, Cinematic, Film-Inspired, Vintage, B&W, Seasons, Landscape, Golden Hour, Night and Astro, Travel, Food, Urban Architecture, Concerts, Lifestyle, Moody, Futuristic, Underwater, Curves, Detail, Effects, Color Fixes, and adaptive sky, subject, portrait and landscape). Magnitudes follow the sourced research in the driving skill's editing guide: grading saturation about 7 to 20, the matte curve 0,20 64,55 128,128 192,196 255,235 and the Cinematic Teal and Orange, Moody PNW, Portra and Tri-X values from real exported .xmp files, the low-key portrait recipe, the winter and underwater white-balance advice. They avoid `wb` (an absolute temperature) so they behave the same on raws and JPEGs; warmth comes from grading. `description` and `tags` feed `preset.list` search and the generated `references/presets.md`; `NOTES` describes the original built-ins without editing each entry.

### app/engine/presets.py · blended, preset previews
- refers-to: app/engine/presets.py :: blended, apply, list_presets; app/routers/mcp.py :: _preview; app/engine/cmd_analyze.py :: _settings
- kind: explainer
- logged: v0.8.0 · 2026-10-13

`blended` is the one way a preset meets a photo's settings, shared by `preset.apply`, `get_preview` and `develop.analyze`, so a preview is exactly what applying would store. Adaptive presets preview without their masks until `adapt` has computed the bitmaps for that photo.

---

## app/engine/cmd_analyze.py {#engine-analyze}

### app/engine/cmd_analyze.py · what it measures
- refers-to: app/engine/cmd_analyze.py :: measure, findings, analyze, ZONES, BANDS
- kind: rationale
- logged: v0.8.0 · 2026-10-13

Agents judged exposure from a 1024 px JPEG and guessed. `develop.analyze` renders the photo at 640 px through the same pipeline as previews (with proposed values or a preset when given, unsaved) and returns numbers: Rec.709 luminance on the 8-bit output, its percentiles and spread, the share in Adobe's tonal bands (blacks 0 to 10, shadows 10 to 30, midtones 30 to 70, highlights 70 to 90, whites 90 to 100, from Adobe's Tone Control Adjustment page), clipping per channel and in all channels, saturation, and each colour-mixer band's share, saturation and luminance (hue ranges chosen to match the mixer's eight bands). The cast is measured only on near-neutral midtone pixels, and its finding says what share of the photo that was, because a sunset or a night scene is warm or cool on purpose. Findings are suggestions with control ids and starting values, not edits.

### app/engine/cmd_analyze.py · match, the engine iterates instead of the agent
- refers-to: app/engine/cmd_analyze.py :: match, _step, _distance, _look, LIMITS, MATCH_ROUNDS
- kind: rationale
- logged: v0.9.0 · 2026-10-13

An agent matching a look by hand needed a dozen preview, guess and commit rounds, each a tool call and an image. `develop.match` does the loop in the engine at 384 px: measure the reference once, then up to six rounds of nudging exposure, contrast, highlights, shadows, whites, blacks, saturation, temperature, tint and each shared mixer band toward the reference's statistics, keeping the best round and stopping when a round gets 15 percent worse. Every control is held within `LIMITS` of where the photo started so a strange reference cannot wreck it. White balance starts from `seed_wb`, the photo's effective values, so raws and JPEGs shift the same way. Tint moves with the reference's green-magenta balance (positive is magenta, as in Lightroom; the first version had the sign reversed and pushed a violet reference green). Grading, masks and selective colour are left alone: statistics cannot tell a deliberate selective grade from a global one, so the result says to add those after.

### app/engine/cmd_analyze.py · quick and summary
- refers-to: app/engine/cmd_analyze.py :: quick, summary, analyze (ids); app/routers/mcp.py :: _report, _preview (analyze)
- kind: rationale
- logged: v0.9.0 · 2026-10-13

`quick` is the compact measurement (median, end points, contrast, clipping, saturation, cast, issue names) that writes return with `report` and previews return with `analyze`, so an edit and its check are one call. `get_preview` measures the very render it returns instead of rendering again.

---

## app/develop/settings.py {#develop-settings}

### app/develop/settings.py · scale keeps grading hues, eases curves
- refers-to: app/develop/settings.py :: scale; app/engine/presets.py :: blended
- kind: warning-context
- logged: v0.8.0 · 2026-10-13

A preset applied at an amount scales every number toward its default. Grading hues (`grading.*.hue`) default to 0, so at 50 percent an orange highlight tint (hue 40) became hue 20, a different colour; hues now stay and only saturation, luminance, blending and balance scale, which is what weaker means for a tint. Point curves were copied at full strength whatever the amount; each point now moves toward the diagonal by the amount, so a matte curve at 50 percent lifts the blacks half as far.

---

## app/develop/render.py {#develop-render}

### app/develop/render.py · stage cache keys
- refers-to: app/develop/render.py :: _stage_render
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Three cached layers per slot: geometry (sampled image, spots, red eye), linear (white balance, noise reduction, defringe, lens blur) and masks. Each key includes everything its layer reads, so a slider in the finish stage never re-samples. Mask evaluation re-runs when masks change or when a luminance, colour or edge range depends on exposure.

### app/develop/render.py · apply_curves placement
- refers-to: app/develop/render.py :: render, render_region
- kind: alternative
- logged: v0.1.0 · 2026-10-07

Local mask curves are applied after the finish, through each mask's alpha, instead of inside both finish implementations. The output is decoded to the sRGB-encoded values the global curve sees, curved, and re-encoded, so the curve behaves the same in every output space. Moving them into the kernel would put them before grain and the profile LUT.

### app/develop/render.py · camera profile in the linear stage
- refers-to: app/develop/render.py :: _stage_render (dcp.apply_linear)
- kind: rationale
- logged: v0.2.0 · 2026-10-07

A DCP is applied right after white balance, in linear ProPhoto, which is where Camera Raw applies a profile's hue and saturation map and look table, so exposure and the tone sliders work on the profile's colours instead of under them. The profile id joins the linear key only when it is a DCP, so switching between built-in looks never re-runs the linear stage.

### app/develop/render.py · the look step
- refers-to: app/develop/render.py :: Stages (base, look_key), _stage_render; profiles.py :: look_of; dcp.py :: apply_camera, apply_look
- kind: rationale
- logged: v0.3.0 · 2026-10-07

The linear stage is cached in two steps. `st.base` holds white balance, a DCP's matrices and hue/saturation map (`dcp.apply_camera`), noise reduction, defringe and lens blur, keyed without Exposure. `st.lin` adds the look step (`dcp.apply_look`): a DCP's look table or an imported Adobe look table with its Amount, keyed by the look and, only when the table depends on value, by Exposure. Dragging Exposure with such a table re-runs only the look step and the planes (0.64 s at 1600 px instead of 2.7 s). Without a look `st.lin` is `st.base`, so nothing is copied. Planes and masks key on the look key, since they read `st.lin`. The look now runs after noise reduction, defringe and lens blur rather than before them; all three are close to colour-neutral, and Camera Raw also denoises before its look.

### app/develop/render.py · Whole, what a 1:1 tile needs from the rest of the photo
- refers-to: app/develop/render.py :: Whole, stage_render, render_region; app/develop/masks.py :: _Ctx.whole_edges, edge_strength, edge_reach, EDGE_LONG, EDGE_SOBEL; app/develop/retouch.py :: _outside, apply_spots; app/develop/geometry.py :: Frame.part; app/develop/layers.py :: alpha, composite
- kind: fix
- logged: v0.64.2 · 2026-12-25

`render_region` renders its rectangle as a photo of its own, which is right for everything that is local. Two things are not.

Edge Range measures the blur from the picture's long side and calls the 99th percentile of the slopes "a full edge". A tile has its own long side and its own percentile, so sky and foliage got different thresholds. A tile now takes the photo's long side, and the percentile from the whole photo at 2000 px (kept in its own stage slot, so panning does not repeat it). Slope at another size: it falls with the blur, with 0.75 px for the Sobel kernel on top (`EDGE_SOBEL`), within 2 to 4 percent from 1000 to 4000 px on a photograph. The fit view and the export measure themselves as before, so saved edits look the same. The tile's margin grows by the reach of the two blurs. An Edge or Color Range also stayed where it was when Exposure moved, until something else changed: only a luminance range put exposure into the mask key.

A heal or clone spot reads its source from the tile, and a source outside it was mirrored back in from the edge. `_outside` samples just that patch from the photo on the same pixel grid, with the earlier spots applied to it, so a chain of spots matches as well. Growing the tile to reach the source would render most of the photo. A source outside the crop is still mirrored at the edge of the crop, in every view and in the export, as before.

---

## app/develop/finish.py and kernel.py {#develop-finish-kernel}

### app/develop/finish.py · decode_trc
- refers-to: app/develop/finish.py :: decode_trc, encode_trc
- kind: explainer
- logged: v0.1.0 · 2026-10-07

`encode_trc` turns the sRGB-encoded finish result into the output space's transfer (linear, gamma 1.8 or 2.2); `decode_trc` is its inverse for passes that work on the encoded values after the finish.

### app/develop/kernel.py · parity with finish.py
- refers-to: app/develop/kernel.py :: finish
- kind: warning-context
- logged: v0.1.0 · 2026-10-07

The numba kernel and the numpy reference must give the same picture. Any change to one is made to the other in the same turn and compared on the demo photos.

### app/develop/pool.py · LOCK
- refers-to: app/develop/pool.py :: LOCK; kernel.py :: finish, warm; dcp.py :: lookup
- kind: warning-context
- logged: v0.3.0 · 2026-10-07

FastAPI runs each render request on its own worker thread, and the interface sends several at once (the view, the zoomed region, Before, thumbnails). numba's default threading layer on macOS and on Linux without TBB or OpenMP is `workqueue`, which is not thread-safe: when two threads launch `parallel=True` kernels at the same moment it prints "Numba workqueue threading layer is terminating: Concurrent access has been detected" and aborts the whole engine process, which the interface sees as a 502 and every later request fails. Reported from v0.2.0 on macOS. Every call into a parallel kernel (`kernel.run`, `dcp_kernel.table`) now holds `pool.LOCK`. Each kernel already uses every core, so serializing them costs no throughput; decoding, planes and encoding still run concurrently. Checked with 24 overlapping renders (CR2, CR3, DNG and a 10401 px TIFF, view and region sizes): all 200, the engine stays up. A new parallel kernel must take the same lock. `warm` now also compiles the DCP kernel at boot, so its first compile does not hold the lock during a user's first render.

---

## app/develop/turn.py {#develop-turn}

### app/develop/turn.py · turned, and who calls it
- refers-to: app/develop/turn.py :: turned, turned_box, turned_masks, side_key, base_key; app/engine/cmd_library.py :: rotate; app/engine/cmd_develop.py :: _regrouped; app/engine/presets.py :: blended, merge_masks; app/routers/photos.py :: render; app/engine/cmd_retouch.py :: retouch_one
- kind: fix
- logged: v0.64.2 · 2026-12-25

Crop, masks, spots, red eye, lens blur strokes and perspective are stored as fractions of the photo as it is turned, and Rotate changed only `orientation`, so all of them slid onto another part of the picture. `turned` moves every one of them with the photo. Points and offsets are rounded to nine places, so four turns give back the same numbers. A radial shape swaps `rx` and `ry` and keeps its angle (adding 90 degrees as well would turn it twice). One flip changes places with the other, or a mirrored photo would turn the wrong way. Vertical and Horizontal trade places through the rotation matrix they make (`_geometry`), which also gives the small Rotate value that two of them together need; Upright's matrix is turned as it is. Settings saved before stay as they are.

Saved mask bitmaps and Remove fills are turned pixel for pixel into a new file, `<key>-r<orientation>`, and the old file stays: Undo, history steps and snapshots name it. `_free` takes the earlier file again when its pixels are the ones needed. A bitmap that is not on disk only gets the new name, and `adapt` makes it for the photo as it now stands. The fixed names of the Adaptable presets and Retouch Skin carry the orientation too (`side_key`), or a preset applied after a turn would pick up the bitmap from before it.

Paste, Sync and Reset with the Crop group change `orientation` as well; `_regrouped` first turns what the photo keeps. Face regions turn with the photo.

---

## app/develop/masks.py {#develop-masks}

### app/develop/masks.py · terms
- refers-to: app/develop/masks.py :: terms
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Besides the slider terms, a mask's adjust can hold `colorHue` and `colorSat` (tint), `pointColors` (applied on linear light by `apply_points`) and `curve` (built with `curves.curve_luts`, applied by `apply_curves`). Both kernels ignore keys they do not know, so new structured terms stay out of the hot loop.

---

## app/develop/lensblur.py {#develop-lensblur}

### app/develop/lensblur.py · apply
- refers-to: app/develop/lensblur.py :: apply (blend loop)
- kind: removed-code
- logged: v0.1.0 · 2026-10-07

```python
levels = [src] + [_shaped(src, max_r * k / (LEVELS - 1), bokeh, shape) for k in range(1, LEVELS)]
out = np.zeros_like(lin)
for k in range(LEVELS - 1):
    m = (i0 == k)[..., None]
    out = np.where(m, levels[k] * (1 - t) + levels[k + 1] * t, out)
```

Held all six full-size blur levels plus three full-size temporaries per step; a 24 MP raw with Lens Blur exhausted memory and the engine was killed. Replaced by generating levels one after another and blending only the pixels of each band (max difference 2.4e-7, peak 2.9 GB for the same export).

---

## app/develop/profiles.py, adobe_profile.py and dcp.py {#develop-profiles}

### app/develop/profiles.py · PROFILES
- refers-to: app/develop/profiles.py :: PROFILES, effective
- kind: todo (resolved v0.2.0)
- logged: v0.1.0 · 2026-10-07

Built-in looks were setting offsets applied beneath the sliders. Resolved in v0.2.0: colour looks are baked to 3D tables, Adobe creative profiles import, and DCPs apply in camera space. See the entries below.

### app/develop/profiles.py · table_of, is_table, SPATIAL
- refers-to: app/develop/profiles.py :: table_of, is_table, effective, lut_of
- kind: rationale
- logged: v0.2.0 · 2026-10-07

A look is baked once into a 33-point sRGB table by running the numpy finish over a lattice with the look's per-pixel deltas, then applied through the same LUT hook as an imported `.cube`, so Amount scales it from 0 to 200 percent and the sliders stay at their own values instead of carrying the look's offsets. Two kinds of key stay as offsets (`offset_key`): Clarity, Texture and Dehaze (`SPATIAL`), which are neighbourhood operations a per-pixel table cannot hold, and the `bw.*` mix of black and white looks, which is a colour filter that has to act before the conversion to grey. A black and white look is the treatment switch plus those mix offsets plus a table holding its tone and toning; the table is baked on colour input but at render time it receives the already-grey picture, so it adds contrast and toning without touching the user's own B&W mix. The lattice uses `log_l` equal to `base` so local contrast terms see no detail; `info.raw` is False so no camera tone is applied twice. The table runs before grain (both finish implementations) so a look never reshapes the grain.

### app/develop/profiles.py · in_space, lut_of(dev, space)
- refers-to: app/develop/profiles.py :: in_space, SPACE_N, _SPACE_TABLES; finish.py and kernel.py call sites
- kind: rationale
- logged: v0.2.0 · 2026-10-07

Tables are authored in sRGB, but the finish hands them values encoded in the export's own primaries, so a ProPhoto or Adobe RGB export used to get a different look. `in_space` re-expresses a table for a space once (49 points, cached against the table object): each lattice point is converted to sRGB, looked up, and the change is carried back as a linear delta, so in-gamut colours match the sRGB result exactly and wide-gamut colours keep their gamut instead of being clipped to sRGB.

### app/develop/camera_styles.py and profiles.py · camera-matching sets
- refers-to: app/develop/camera_styles.py :: STYLES, SETS, RENAME, MAKES, as_shot, id_for_name, crs_name; profiles.py :: _delta, style_of, effective(dev, info), catalogue(camera, keep); finish.py :: camera_matrix_look
- kind: rationale
- logged: v0.2.0 · 2026-10-07

Lightroom's camera-matching profiles are Adobe-made DCPs per camera model, which cannot be shipped. formlit's equivalent has two parts. Camera Look is fitted per photo to the camera's own embedded JPEG (tone curve and colour matrix), so it reproduces whatever picture style the photo was shot in. Each maker's named styles (`SETS`, with maker wording in `RENAME`, chosen from the first word of the catalog's camera name through `MAKES`) are tables built on top of Camera Look (any id beginning `fl.camera` turns it on in `camera_matrix_look`). The deltas describe each style relative to the maker's standard rendering, from the makers' published descriptions, and are approximations.

Because Camera Look already contains the as-shot style, the other styles are built relative to it: `as_shot` reads the style from the raw through `makernotes.picture_style` (see below), the decoder stores it as `cameraStyle`, and `_delta` subtracts that style's deltas, so choosing the as-shot style gives exactly Camera Look and no style is applied twice. Colour grading hues are absolute angles and are copied, every other key (mixer hues included) is subtracted. A black and white as-shot style is ignored (its JPEG holds no colour to build from). Raws that do not record a style (DNGs from phones, some older cameras) assume Standard, and the Profile Browser says so. `catalogue(keep=...)` keeps a photo's current camera style in the list even when it belongs to another maker's set. `xmp_presets` maps Camera Raw's `CameraProfile` names (including the renamed ones) to these ids and back.

### app/develop/makernotes.py · picture_style
- refers-to: app/develop/makernotes.py :: Tiff, picture_style, _from_tiff, _cr3, _raf, _embedded, _fuji, CANON, NIKON, SONY, FUJI_FILM, FUJI_MONO, PANASONIC, OLYMPUS, PENTAX
- kind: explainer
- logged: v0.3.0 · 2026-10-07

Reads only the first 4 MB. Canon CR2: maker note IFD at the note, offsets from the TIFF header, ProcessingInfo (0x00A0) element 10 (0x81 Standard to 0x88 Fine Detail; 0x87 Auto counts as Standard). Canon CR3: the `CMT3` box is a TIFF of the maker note, offsets from the box data. Nikon: "Nikon\0" plus a TIFF header 10 bytes in; Picture Control Data (0x0023) holds the version in 4 bytes, then name and base, 20 bytes each, at 4 and 24 for versions 01xx and 02xx and at 8 and 28 for 03xx; the base is used, so custom controls map to what they were built from. Sony: Creative Style (0xB020) string, offsets from the file's TIFF header, with or without a "SONY DSC" header. Fujifilm: the RAF's embedded JPEG (offset and length big-endian at 84) holds Exif; the "FUJIFILM" maker note is little-endian with offsets from the note; Film Mode (0x1401), else the monochrome modes in Saturation (0x1003). Panasonic RW2: Exif sits in the embedded JPEG (tag 0x002E); Photo Style (0x0089). Olympus and OM System: "OLYMPUS\0II" or "OM SYSTEM\0\0\0II" headers, offsets from the note, the Camera Settings sub-IFD (0x2020, type IFD) holds Picture Mode (0x0520). Pentax: "PENTAX \0II" (offsets from the note) or "AOC\0" (offsets from the file), Image Tone (0x004F). The make (0x010F) chooses between Canon and Sony, whose notes have no header. Checked against exiftool on 13 raws.

### app/develop/makernotes.py · container_exif
- refers-to: app/develop/makernotes.py :: container_exif, _box; services/metadata.py :: read_exif; engine/cmd_library.py :: photo.readMetadata
- kind: rationale
- logged: v0.3.0 · 2026-10-07

exifread reads no Exif from CR3 (an ISO media container) or RAF, so before v0.3.0 those photos imported with no camera, lens, exposure or capture time (the file date stood in). `read_exif` now falls back to `container_exif` when exifread returns nothing: for a RAF it runs exifread on the embedded JPEG; for a CR3 it runs exifread on each of the `CMT1` (IFD0, keys renamed `Image`), `CMT2` (Exif, keys renamed `EXIF`) and `CMT4` (GPS, keys renamed `GPS` with their GPS tag names) boxes, so `read_exif` sees the same key names it sees from a TIFF raw. Checked against exiftool on R5, R10, X-T3 and X100V files. Photos imported before v0.3.0 are filled in by `photo.readMetadata` (Metadata > Read Metadata from File): when a photo's stored camera is empty it re-reads Exif and sets the camera, lens, exposure and the Exif record; it fills a GPS column only when that column is still empty (anything there was set by hand, since the import read no GPS), and replaces the capture time only when it is still the import's stand-in (the file's modification time as stored in `file_mtime`), so a re-timed or geotagged photo keeps its edits. Photos that already have a camera are left alone.

### app/develop/adobe_profile.py · format
- refers-to: app/develop/adobe_profile.py :: _base85, read, to_srgb
- kind: explainer
- logged: v0.2.0 · 2026-10-07

An Adobe creative profile is an XMP with `crs:RGBTable` naming a `crs:Table_[md5]` attribute. The attribute is Adobe's base85 (alphabet in `ALPHABET`, little-endian 32-bit groups, least significant digit first) over a 4-byte little-endian length and a zlib stream. The stream holds a header (type 1, version 1, dimensions 3, divisions), then uint16 samples stored as deltas from the identity lattice, red outermost and blue innermost, then the primaries, gamma and gamut enums and the amount range as two doubles. Enums follow the DNG SDK: primaries 0 sRGB, 1 Adobe RGB, 2 ProPhoto, 3 Display P3, 4 Rec.2020; gamma 0 linear, 1 sRGB, 2 1.8, 3 2.2, 4 Rec.2020; gamut 0 clip, 1 extend. Layout checked against the MIT-licensed CUBE-to-XMP converter (round trip max error 7.6e-6); no code was copied from either source. Tables in other spaces are resampled into an sRGB lattice through XYZ with Bradford adaptation, then saved as a `.cube` with a JSON sidecar for the name, group and the grayscale flag.

### app/develop/adobe_profile.py · look_table_only
- refers-to: app/develop/adobe_profile.py :: look_table_only (removed v0.3.0)
- kind: todo (resolved v0.3.0)
- logged: v0.2.0 · 2026-10-07

v0.2.0 refused Adobe profiles that hold an HSV look table. Resolved in v0.3.0 by `_look` below.

### app/develop/adobe_profile.py · _block, _look, LOOK_TABLE
- refers-to: app/develop/adobe_profile.py :: _block, _look, read, stem_of; profiles.py :: import_profile_xmp, _look_data, look_of, catalogue
- kind: rationale
- logged: v0.3.0 · 2026-10-07

`crs:LookTable` names a `crs:Table_[md5]` attribute encoded like the RGB table (Adobe base85 over a length and a zlib stream). The stream is read as the DNG SDK's look table: type 0 (the RGB table is type 1), version 1 or 2, hue, saturation and value divisions, then hue shift, saturation scale and value scale as float32 triples with value outermost and saturation innermost (the DCP order), the encoding (0 linear, 1 sRGB) and, in version 2, the minimum and maximum amount as doubles. The layout comes from the SDK's structure as recalled for this build, not from a reference file, so the reader checks the block's exact length against the divisions and refuses anything that does not match, rather than reading a misaligned table. The look is stored in the profile's JSON sidecar (rounded to six decimals); a look-only profile has no `.cube` and is listed from its sidecar. `look_of` scales the deltas by Amount (hue shift times a, saturation and value scales moved from 1 by a) and hands them to the render's look step with the DCP's machinery.

Only a top-level `rdf:Description` whose `crs:PresetType` is `Look` (or absent) counts as a profile (`_profile_desc`, used by `is_profile` and `read`). A Lightroom preset that references a creative profile nests the profile's tables inside `crs:Look/crs:Parameters`; matching any description in the file had imported such a preset as a bare profile and dropped its settings, so it now goes to the preset converter. The compressed block's stated size must lie between 16 bytes and 32 MB and is decompressed with that bound, a look block shorter than its 20-byte header is refused, and malformed XML becomes a ValueError, so every bad file reaches the user as a message from `preset.import`.

### app/develop/profiles.py · _owner, _stem_for, _changed, _meta
- refers-to: app/develop/profiles.py :: _owner, _stem_for, _changed, _meta, _meta_at, import_cube, import_profile_xmp, import_dcp; render.py :: drop_stages
- kind: rationale
- logged: v0.3.0 · 2026-10-07

Imported profiles share one folder and one name space: a plain `.cube`, an Adobe profile (a `.json` sidecar, with a `.cube` when it has an RGB table) and a DCP (a `.dcp` with a `.json` naming it) are told apart by `_owner`. An import replaces only a profile of its own kind with the same name; a name held by another kind gets a numbered stem (`Name_2`), so importing an Adobe look never deletes a user's LUT and a new LUT never inherits an old look. `_changed` runs after every import: it clears the cube, look and DCP caches and drops every cached render stage, because the stage keys name a profile by id, so re-importing a profile under the same name would otherwise keep rendering the old one. `_meta` reads a sidecar through a cache keyed by path and modification time: sidecars can now hold a look table (1.6 MB as JSON for a 90 by 30 by 24 table), and `effective` reads the sidecar on every render.

### app/develop/dcp.py · lookup, dcp_kernel.table
- refers-to: app/develop/dcp.py :: lookup, _apply_table; dcp_kernel.py :: table
- kind: rationale
- logged: v0.3.0 · 2026-10-07

`_apply_table` stays as the numpy reference; `lookup` runs the same arithmetic per pixel in a parallel numba kernel (cached to the data folder like the finish kernel) and falls back to the reference if numba cannot be imported. The two agree within 5e-15 on random tables of every shape (2.5D and 3D, linear and sRGB encoding, any value scale). Both wrap a hue that rounds to exactly 6.0 after the modulo (a tiny negative shift on a red) back to 0; without that the kernel fell through to the magenta sector and the reference raised.

### app/develop/dcp.py · baseline_gain
- refers-to: app/develop/dcp.py :: baseline_gain, tone_knots, MID_GREY; finish.py :: camera_tone
- kind: rationale
- logged: v0.3.0 · 2026-10-07

Camera Raw puts a per-camera BaselineExposure in front of a DCP's tone curve. DNG files carry it; proprietary raws do not (it lives in Adobe's camera tables), so a DCP tone curve on a CR2, NEF, ARW or RAF came out 1.2 to 1.5 EV darker than the camera's JPEG on the test files. When the raw has no baseline of its own, `tone_knots` scales the curve's input so the DCP maps middle grey (0.18) where the fitted camera tone does, within two stops either way. Whether a raw has its own baseline is the decoder's `ownBaseline` flag: true only for a DNG that carries tag 50730. formlit's own linear DNGs (denoise, HDR, panorama, DNG export) write a BaselineExposure that only undoes their storage scale, so `write_linear_dng` carries the source's flag in its private tag and the decoder restores it; a derived DNG then renders a DCP exactly as its source raw does (checked: tone at 0.18 is 0.5649 on a 5D Mark IV CR2 and on its DNG). An earlier test of `sensorGain` against 2^0.35 treated those DNGs, and any DNG with a baseline of exactly 0, the wrong way round. The two-stop clamp is deliberate: the camera tone fit also holds per-photo in-camera brightening (Canon Auto Lighting Optimizer or Highlight Tone Priority, Sony DRO), which is not a camera baseline. On the 5D Mark IV test file the match wanted 2.98 EV, the clamp gave 2 EV and the render sits 0.67 EV under the JPEG; Sony A7 III, Fujifilm X-T3 and Nikon D750 wanted 1.2 to 1.5 EV and land within 0.2 EV. Checked with RawTherapee's camera DCPs (used locally only) on matching raws.

### app/develop/dcp.py · apply_linear, to_prophoto, weight1, tone_knots
- refers-to: app/develop/dcp.py :: load, fits_camera, weight1, _pick, to_prophoto, needs_exposure, apply_linear, tone_knots, _apply_table, LIGHT_K, SENSOR_EV
- kind: rationale
- logged: v0.2.0 · 2026-10-07

The order follows the DNG reference. `to_prophoto`: when the DCP names the photo's camera (`fits_camera` on UniqueCameraModel against the catalog camera) and the decoder recorded LibRaw's camera to Rec.2020 matrix, the image is taken back to white-balanced camera RGB and converted with the DCP's ForwardMatrix to XYZ D50, or, without one, with its ColorMatrix and the neutral of the current white balance, then Bradford to D50. Otherwise the plain Rec.2020 to ProPhoto conversion is used, since matrices only fit their own camera. Both matrices and hue/saturation maps are blended between the two calibration illuminants by 1/T of the white balance temperature (`weight1`; illuminant temperatures in `LIGHT_K` are the DNG SDK's). The hue/saturation map sees sensor-relative values (divided by `sensorGain`), then BaselineExposureOffset is applied, then the look table sees post-exposure values (scaled by 2^(Exposure − 0.35), the 0.35 EV formlit adds at decode); a look table with value divisions or sRGB encoding therefore depends on Exposure, so only then does Exposure join the linear stage's cache key (`needs_exposure`). For sRGB-encoded tables the value scale multiplies the encoded value, as `RefBaselineHueSatMap` does. A ProfileToneCurve becomes the base tone (`tone_knots` resamples it into the 32 knots `camera_look` uses, mapping formlit's scene scale to the DNG one by 2^-0.35); `finish.camera_tone` picks it up for both kernels. Work is done in 256-row chunks to bound memory. Validated with synthetic profiles: a ForwardMatrix equal to LibRaw's conversion reproduces the plain render; grey 0.18 with an sRGB-encoded value scale of 1.25 gives 0.292 as in the reference. Known cost: with a 3D look table, Exposure drags re-run the numpy DCP stage (about 2.7 s at 1600 px).

### app/develop/dcp.py · bake, to_cube
- refers-to: app/develop/dcp.py :: bake, to_cube (removed v0.2.0)
- kind: removed-code
- logged: v0.2.0 · 2026-10-07

```python
def bake(prof: dict, size: int = 33) -> np.ndarray:
    ...
    pp = lin @ SRGB_TO_PP.T
    # hue and saturation map, then look table
    out = np.clip(pp @ PP_TO_SRGB.T, 0.0, 1.0)
    return srgb_encode(out)

def to_cube(src: Path, dst_dir: Path) -> tuple[Path, str]:
    # validate, bake, write a 33-point .cube named after the profile
```

v0.1.0 baked a DCP into a display-referred sRGB table, applied after the tone curve, so the profile's maps saw clipped, tone-mapped values. Replaced by `profiles.import_dcp` (copies the DCP and a JSON name sidecar) and `apply_linear` in the render's linear stage. The module's own Bradford and ProPhoto constants went with it; `colour.py` provides both.

---

## app/develop/reflections.py (removed in v0.2.0) {#develop-reflections}

### app/develop/reflections.py · suppress, layer, global_layer, apply
- refers-to: app/develop/reflections.py (deleted), render.py :: _stage_render, render_region; controls.json `reflections.amount`; settings.py GROUPS `reflections`; F/modules/develop/tools.ts SpotTool sRefl
- kind: removed-code
- logged: v0.2.0 · 2026-10-07

```python
def suppress(e, threshold, lam=1e-7):
    keep = smoothstep(0.7 * threshold, 1.3 * threshold, |grad(luma(e))|)
    kappa = 2cos(pi*i/h) + 2cos(pi*j/w) - 4          # DCT eigenvalues of the Laplacian
    for each channel a:
        div = divergence(keep * grad(a))
        out = idct((kappa * dct(div) + lam * dct(a)) / (kappa**2 + lam))

def global_layer(img, frame, wb_m, strength, key):   # cached per photo, strength, geometry
    small = frame.sample(img, *frame.fit_long(1536)) @ wb_m.T
    return srgb-encoded small minus suppress(small, 0.01 + 0.05 * strength), back to linear

def apply(lin, dev, glob, region, size):             # warp the layer into any size or region
    r = warpAffine(glob, pixel-centre map of region within size)
    return lin - r if amount > 0 else blend toward r + 0.5 * mean
```

A first Reflections slider (-100 to 100, in the Healing tool's remove row, its own sync group) used single-image reflection suppression after Arvanitopoulos, Achanta and Süsstrunk (CVPR 2017): keep strong gradients, drop weak ones, solve the screened Poisson equation in the DCT domain. The plumbing worked (a global layer on a 1536 px proxy, warped into every size and region, agreed with full renders to 1.2e-5), but the method itself did not: an independent audit composited real photos with blurred real reflections and found the slider moved the result further from the true scene in all 12 cases, and on a clean photo Amount 80 changed the picture by a mean of 0.075 (soft backgrounds blotched, skies greyed). A benchmark over four transmissions, three reflections each, two strengths and two blurs gave an error ratio of 2.0 (0.17 of cases improved); high-passing the layer to protect low frequencies cut the damage on clean photos to 0.013 but no case improved. Withdrawn before release rather than shipped as a control that makes photos worse. The plumbing above is the shape to reuse with a learned separation model (for example DSRNet, Apache-2.0), which replaces `suppress` and `layer` with one ONNX pass on the proxy.

---

## app/ai/people.py {#ai-people}

### app/ai/people.py · persons
- refers-to: app/ai/people.py :: persons
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Splits the people segmentation into persons with a watershed seeded from detected faces, sorted left to right, so People masks can target one person.

---

## app/ai/merge.py and enhance.py {#ai-merge-enhance}

### app/ai/merge.py · hdr
- refers-to: app/ai/merge.py :: hdr
- kind: todo
- logged: v0.1.0 · 2026-10-07

Brackets are aligned by translation only; handheld brackets with rotation rely on deghosting.

### app/ai/enhance.py · denoise
- refers-to: app/ai/enhance.py :: denoise
- kind: alternative
- logged: v0.1.0 · 2026-10-07

Denoise is non-local means. A permissively licensed learned model (NAFNet MIT, SCUNet Apache) pinned by hash would replace it; none was adopted for v0.1.0.

---

## app/output/export.py {#output-export}

### app/output/export.py · is_original, place
- refers-to: app/output/export.py :: is_original, place; publish.py :: _names, _delete; engine/cmd_output.py :: _out_path
- kind: warning-context
- logged: v0.3.2 · 2026-10-08

Export to the photo's own folder with "overwrite" replaced the original with the rendered copy (with its edits baked in, which the catalog then applied a second time). A folder publish collection named `..` wrote its exports over originals one level up, and unpublishing then deleted them. `is_original` asks the catalog whether a path is a photo's original or one of its sidecars (`samefile`, so a case-insensitive file system cannot slip past it); `place` never returns such a path, falling back to a numbered name (or skipping when the setting is skip). Publish names go through `rename.safe`, so `..` becomes a plain folder name, and a local unpublish never deletes an original. Book, slideshow, print and web outputs refuse an explicit output path that is an original.

### app/output/export.py · in_private_location
- refers-to: app/output/export.py :: in_private_location, export_one
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Saved locations store a radius in kilometres. A photo whose GPS falls within the great-circle radius of any location marked Private is exported with location removed, as if Remove Location were on. Publish goes through `export_one`, so it is covered too.

### app/output/export.py · DNG export
- refers-to: app/output/export.py :: export_one (dng branch)
- kind: explainer
- logged: v0.1.0 · 2026-10-07

A DNG original is copied with fresh XMP; other raws are written as a CFA DNG with `dng.write_cfa_dng` (uncompressed), falling back to a linear DNG when the mosaic cannot be read.

### app/output/location.py · copy_without, video_args, of_photo, of_video
- refers-to: app/output/location.py (new); app/output/export.py :: _file_private, _video, _ffmpeg, export_one (hide, copy_file)
- kind: fix
- logged: v0.64.2 · 2026-12-25

Original and a DNG source are byte copies, and a video keeps its container tags, so Remove location info and private locations did nothing there. The copy is now cleaned in memory before it is written; the original is only read. Everything is overwritten in place at the same length (the GPS directory zeroed and its entry taken out, XMP names blanked with spaces, IPTC place fields with spaces, the clip box of a motion photo turned into `free`), so no offset moves: the maker notes, the second picture of an MPF or Ultra HDR file and the item table of a HEIC stay valid. That is why JPEG, TIFF, DNG, HEIC, AVIF and WebP need no writer of their own. `_held` then reads the result back with the ordinary EXIF reader and by name; anything left means the export of that photo is refused. A raw, PNG or JPEG XL that holds a location is refused without trying, and so is a DNG with the raw file packed inside; one that holds none is copied as it is. `POINTER` stands in only where no EXIF can be read, because Canon writes a GPS directory with nothing but a version in it.

The names removed are the ones `encode.filtered` leaves out of a rendered export, plus any that begin with GPS (DJI writes its own). Place names inside maker notes are not looked for.

A video is copied stream by stream with only picture and sound, because a GoPro or DJI file keeps its track in data and subtitle streams, and the tags that name a place are emptied; `check_video` reads the result before it gets its name. A clip with nothing to remove is still copied byte for byte. AVCHD camcorders write the position into the picture stream itself, so such a clip is refused (`_gps_in_picture`). Without FFmpeg a video cannot be cleaned and is refused.

Private locations look at the coordinates in the file as well as the ones in the catalog: a pin moved or cleared in the Map module leaves the camera's in the original. Without ffprobe a clip is read by `of_video` itself: the text form (`+48.1+011.5/`) and the 3GPP `loci` box, whose numbers are binary. Include (None, Copyright Only and so on) still says what goes into the sidecar of an Original, as before, not what is taken out of the file.

### app/output/export.py · render_photo with the original offline
- refers-to: app/services/previews.py :: source (fromPreview); app/output/export.py :: render_photo, export_one (dng branch); app/output/pages.py :: cell_image; app/output/slideshow.py :: Slide; app/output/web.py :: write_site; app/output/proof.py :: write
- kind: fix
- logged: v0.64.2 · 2026-12-25

With the drive unplugged `previews.source(full=True)` answers with the 2560 px Intelligent Preview and the original's full size beside it, and `render_photo` enlarged the one to the other: a file with the right pixel count and a preview's detail, reported as done. The answer now carries `fromPreview` (on the copy that is returned, not in the cache, or the mark would outlive the drive's return). An export larger than the preview, Edit In and DNG are refused with what does work; a size that fits is exported as before. Pages, slideshows and galleries pass `soft`: one unplugged photo should not stop a book, so there the picture is limited to the preview, or drawn into its cell as before. The sums for photos whose original is there are unchanged.

### app/output/export.py · place, two photos with one name
- refers-to: app/output/export.py :: place, export_one, run (made); app/output/publish.py :: run (holders, keys, hold, let_go, shared)
- kind: fix
- logged: v0.64.2 · 2026-12-25

Overwrite is for files of an earlier export, but it also let a photo replace one written a moment before in the same run, and Skip left that photo out. A name used in this run now counts as taken and the next free `-1`, `-2` is used; the same export run again gives the same names and overwrites them, where `rename.unique` would have added a new file each time. Names are compared without case, and only while the file is there, so `a.jpg` and `A.jpg` stay apart on a disk that keeps them apart.

A published collection always writes with Overwrite, so two photos of one name shared one file on the server: the second replaced the first, and taking either out deleted the file of both. `holders` knows which photo of the collection has which name, from earlier runs too. A photo that shares a file from an earlier version gets its own at its next publish, and the shared file stays as long as another photo is listed with it. A new name is compared with the last part of every remote id, also as it reads without URL escapes (WebDAV stores `IMG%201.jpg`); whether a file may be deleted is asked with the whole id, because a plug-in's ids can all end alike (`albums/12/photo`).

### app/engine/cmd_output.py · export_run, web_export after Cancel
- refers-to: app/engine/cmd_output.py :: export_run, web_export; app/output/web.py :: _sftp_send, send_files, upload; app/output/publish.py :: run; frontend/src/modules/output/web.ts :: exportSite
- kind: fix
- logged: v0.64.2 · 2026-12-25

`export.run` and `write_site` stop at Cancel and hand back what is finished, and the job then went on to send, import, open or upload it. The job now ends there: the files stay on disk and nothing else is done with them. Sending and uploading look at the flag after each file too, and Publish, which never looked at it, before each photo; photos taken out of the collection then stay on the server until the next Publish.

---

## app/output/encode.py {#output-encode}

### app/output/encode.py · _jxl
- refers-to: app/output/encode.py :: _jxl, encode_hdr
- kind: rationale
- logged: v0.1.0 · 2026-10-07

JPEG XL and 10-bit AVIF use imagecodecs (BSD-3). pillow-jxl-plugin was rejected because it is GPL-3, which cannot ship in a distributed build. HDR files are PQ in Rec.2020 with SDR white at 203 nits.

---

## app/output/gainmap.py {#output-gainmap}

### app/output/gainmap.py · render_pair
- refers-to: app/output/gainmap.py :: render_pair, gain_from
- kind: explainer
- logged: v0.1.0 · 2026-10-07

HDR is the SDR rendition times two to the gain, where the gain comes from an under-exposed render at minus the headroom in stops. The Ultra HDR boost was checked against libultrahdr's decoder and agrees within 5 to 8 percent.

---

## app/output/layout.py and pages.py {#output-layout-pages}

### app/output/layout.py · spine_width, BLEED
- refers-to: app/output/layout.py :: spine_width
- kind: warning-context
- logged: v0.1.0 · 2026-10-07

Spine width is estimated as 0.0025 in a page plus 0.25 in for the boards, and bleed is 0.125 in. Blurb publishes exact spine widths per paper and page count; check theirs before ordering.

### app/output/layout.py · book_pages spreads
- refers-to: app/output/layout.py :: book_pages
- kind: explainer
- logged: v0.1.0 · 2026-10-07

A spread template on a left page lays its cells across two page widths, then splits them into a left page and the following `spread-cont` page on output. Wrap covers are one page of back, spine and front with the spine text rotated 90 degrees.

---

## app/output/slideshow.py {#output-slideshow}

### app/output/slideshow.py and layout.py · value ranges
- refers-to: app/output/slideshow.py :: merged; layout.py :: print_pages grid; core/prefs.py :: update; engine/cmd_library.py :: set_capture_time; query.py :: query limit
- kind: rationale
- logged: v0.3.4 · 2026-10-08

Out-of-range values that produced nonsense are clamped or refused where they enter: slide duration 0.5 to 600 s, fade 0 to 30 s, pan and zoom 0 to 1; print grids 1 to 15 rows and columns with gaps that leave every cell a positive size; preferences that have a default must keep its type (a string for Edit In settings broke Edit In); capture times must parse and shifts stay within 200 years. Schema ranges were added where the meaning is fixed (white balance picker 0 to 1, location latitude, longitude and radius, generative remove 1 to 3 variants, cull threshold 0 to 100), which `dispatch` enforces. `library.query` applies `limit` after collapsing stacks, so it returns as many photos as asked.

### app/output/slideshow.py · write_video timeline
- refers-to: app/output/slideshow.py :: write_video
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Each slide has its own length in frames; the crossfade between slides i and i+1 is the smaller of the fade and half of either slide. Slide i starts at the sum of the earlier lengths minus their crossfades, which is also the delay applied to that slide's clip audio. Music tracks are concatenated, clip sound is delayed into place, both are mixed with `amix normalize=0` (ffmpeg 5.1 or newer), padded and trimmed to the video and faded out over the last two seconds.

### app/output/slideshow.py · Clip
- refers-to: app/output/slideshow.py :: Clip.frame
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Clips are decoded by ffmpeg already scaled to the slide's image size and at the slideshow's frame rate, then graded with the photo's develop settings (minus video, masks, spots, red eye and lens blur, as in video export). Frames are read in order; asking past the end keeps the last frame.

---

## app/output/publish.py and publish_sdk.py {#output-publish}

### app/output/publish_sdk.py · load
- refers-to: app/output/publish_sdk.py :: load, _entries
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Built-in plug-ins import as `app.output.services.*` (so the PyInstaller `--collect-submodules app` picks them up); user plug-ins load from `Plugins/` as files or packages, each failure recorded rather than raised. Kinds `folder` and `ftp` are reserved; a duplicate kind is an error. Settings keys in `SECRET` never leave the engine, and `keep_secrets` keeps a stored secret when an edit leaves it blank.

### app/output/publish.py · comments
- refers-to: app/output/publish.py :: comments, add_comment
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Comments are read live from each comment-capable service the photo is published to; a failing service yields a thread with its error instead of failing the request.

### app/output/publish.py · run, _delete
- refers-to: app/output/publish.py :: run (removed), _delete
- kind: fix
- logged: v0.64.2 · 2026-12-25

`ftplib.all_errors` is a tuple, and inside another tuple in an `except` Python refuses it when it compares the raised error, so a server that said no to a delete ended the whole Publish with a TypeError. It is unpacked now. A refused delete is still not a failure for the person: the photo leaves the collection's list and the file's name goes to the engine log. `refusal` says what counts as one: a permanent FTP answer (550), a plug-in's RuntimeError, a file on this computer that cannot be deleted. Any other error (a lost connection, a busy server, a plug-in's own exception) keeps the photo in the list to be removed, counts it as failed and goes on with the next one; `removed` holds only what was removed. Cancel stops between two removals as well.

---

## app/output/services/s3.py {#output-services-s3}

### app/output/services/s3.py · _send
- refers-to: app/output/services/s3.py :: Client._send
- kind: explainer
- logged: v0.1.0 · 2026-10-07

AWS Signature Version 4 by hand with hmac and hashlib, so no SDK is bundled. Path-style and virtual-hosted addressing both produce signatures identical to botocore's for the same request (checked with keys and paths containing spaces and tildes).

---

## app/output/services/webdav.py {#output-services-webdav}

### app/output/services/webdav.py · comments
- refers-to: app/output/services/webdav.py :: Client.comments, comment, _thread
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Nextcloud and ownCloud comments: PROPFIND the file for `oc:fileid`, REPORT `oc:filter-comments` on `/remote.php/dav/comments/files/{id}` to read, POST JSON to it to write. Servers without `/remote.php/dav/` in the path are plain WebDAV and report no comments. Exercised against a local stand-in that follows Nextcloud's documented responses, not against a live Nextcloud.

---

## app/services/decode.py {#services-decode}

### app/services/decode.py · ICC handling
- refers-to: app/services/decode.py :: icc_matrix, icc_linear, is_srgb
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Matrix and TRC ICC profiles (the usual case for ProPhoto, Adobe RGB and Display P3) are parsed directly: TRCs decoded per channel, the D50 matrix adapted to D65 with Bradford, then mapped into Rec.2020. LUT-based profiles fall back to sRGB.

### app/services/decode.py · _psd_linear
- refers-to: app/services/decode.py :: psd_header, _psd_linear
- kind: rationale
- logged: v0.1.0 · 2026-10-07

Pillow reads only 8-bit PSD, so 16 and 32-bit composites are read from the image data section directly, using Pillow's packbits decoder for compressed rows.

### app/services/decode.py · _cam_to_2020, sensorGain, cameraStyle
- refers-to: app/services/decode.py :: _cam_to_2020, XYZ_FROM_SRGB, _raw_linear, SOURCE_VERSION; previews.py :: source (camera)
- kind: explainer
- logged: v0.2.0 · 2026-10-07

Raw sources now record what DCPs and camera styles need: `camToRec2020`, LibRaw's own path from white-balanced camera RGB to Rec.2020 (its rgb_xyz matrix times dcraw's sRGB matrix, rows normalised, inverted, then sRGB to Rec.2020), `sensorGain` (the 2^(BaselineExposure + 0.35) applied at decode), and `cameraStyle` from `camera_styles.as_shot`. `previews.source` adds the catalog's camera name. SOURCE_VERSION went to 5 so cached sources are decoded again once.

---

## app/services/previews.py {#services-previews}

### app/services/previews.py · _once deadlock
- refers-to: app/services/previews.py :: _once
- kind: warning-context
- logged: v0.3.4 · 2026-10-08

`_once` added its clean-up callback to the future while still holding `_inflight_lock`. When the preview job had already finished by then (a build that fails at once, such as a missing original), `add_done_callback` runs the callback on the spot, in the same thread, and the callback waited for the lock that thread was holding. That thread hung for good and every later preview, thumbnail and develop write that requested a preview queued behind the lock, so the interface stopped getting new previews until the engine restarted. Found with a stack dump of an engine that stalled during the command sweep. The callback is now added after the lock is released.

### app/services/previews.py · clear
- refers-to: app/services/previews.py :: clear, drop_source
- kind: explainer
- logged: v0.1.0 · 2026-10-07

`clear(pid, keep_rev)` deletes cached renders for a photo, keeping the embedded preview and decoded source when a revision is given; `drop_source` evicts the in-memory decoded source.

### app/services/previews.py · kept_source, pass_source · app/engine/cmd_library.py · _recheck
- refers-to: app/services/previews.py :: kept_source, pass_source, source, drop_source; app/engine/cmd_library.py :: _recheck, folder_relocate, volume_reconnect, _remove
- kind: fix
- logged: v0.64.2 · 2026-12-25

`drop_source` also deletes `{pid}-src.npy`, and that file is the photo's Intelligent Preview: with the original offline there is nothing to make it from again. `_recheck` called it for every photo under a relocated folder or a reconnected drive, the ones it had just marked missing included, so pointing a folder at the wrong place cost the previews and Undo could not bring them back. It now hands the photos it found to `changed_files`, which re-reads only a file whose size or time differs, and with it the thumbnail. The preview is kept under the master's id; when the master leaves the catalog `pass_source` gives it to the copy that takes its place, and `kept_source` finds it under any photo of the same file, which covers Set Copy as Master and the undo of both.

---

## app/services/tether.py {#services-tether}

### app/services/tether.py · DigiCamSession
- refers-to: app/services/tether.py :: DigiCamSession
- kind: todo
- logged: v0.1.0 · 2026-10-07

The gphoto2 session was exercised with a simulated gphoto2 (capture, preview, settings and choices). The digiCamControl adapter for Windows follows its command-line documentation and has not been run against the program or a camera.

---

## app/routers/output.py {#routers-output}

### app/routers/output.py · audio
- refers-to: app/routers/output.py :: audio
- kind: warning-context
- logged: v0.1.0 · 2026-10-07

Serves slideshow music from anywhere on disk, so it is limited to audio extensions; the engine listens on loopback only.

---

## app/routers/photos.py {#routers-photos}

### app/routers/photos.py · _file
- refers-to: app/routers/photos.py :: _file, thumb, preview, full
- kind: warning-context
- logged: v0.3.3 · 2026-10-08

`best_thumb` and `best_preview` may pick an older preview file while the background builder is replacing it; `FileResponse` opened the file only when sending, so a file deleted in between raised "File at path ... does not exist" as a 500 (2 of 73 thumbnail requests during a fast slider drag). `_file` now reads the bytes before answering and returns None if the file is gone, and the endpoints ask for the best file again, up to three times.

### app/engine/query.py · parse_text operators
- refers-to: app/engine/query.py :: parse_text; frontend modules/library/filterbar.ts placeholder
- kind: rationale
- logged: v0.3.3 · 2026-10-08

The search box suggests `rating>=3`, but the parser only accepted `field:` followed by an operator (`rating:>=3`). A field name followed directly by `<`, `>`, `=` or `!` is now read as a rule too; words that are not field names stay free text.

### app/engine/cmd_develop.py · whiteBalancePreset on rendered files
- refers-to: app/engine/cmd_develop.py :: wb_preset; render.py :: WB_PRESETS, effective_wb
- kind: rationale
- logged: v0.3.3 · 2026-10-08

Daylight, Cloudy, Shade, Tungsten, Fluorescent and Flash describe light falling on a sensor and only make sense for raws; the render already ignored them for rendered files, but Quick Develop stored the mode on a JPEG, which Develop then showed as a hidden menu entry. The command now skips rendered files for those presets and reports them as `skipped`, and refuses unknown modes.

### app/routers/photos.py · _bad_render, settings.sanitize, main._unhandled
- refers-to: app/routers/photos.py :: _bad_render, render; develop/settings.py :: sanitize; develop/render.py :: effective; develop/masks.py :: evaluate; engine/cmd_develop.py :: current, store; main.py :: _unhandled
- kind: rationale
- logged: v0.3.2 · 2026-10-08

`develop.update` accepted any patch, so `{"light": {"exposure": "abc"}}`, `{"masks": "nope"}` or a non-list of spot points was stored and every later render of that photo failed with a plain-text 500. `settings.sanitize` now cleans a develop record against the control table and the known structures: numeric controls must be finite numbers and are clamped, sections must be objects, crop rect, angle and flips, orientation, treatment, white balance mode, profile id, curve points, spots, masks, red eye, point colours and the disabled list must have their shapes, and anything else is dropped. It runs when settings are stored, when they are read for editing, and at the start of every render (`render.effective`), so records saved before this release render too. A mask that still fails to evaluate is skipped with a warning instead of failing the render. The render endpoint checks its own body (`long`, `size`, `region`, `quality`, `settings`, `overlay` and the string options) and answers 400 with a sentence. Any other unhandled error now returns JSON with the error instead of a bare 500.

### app/routers/photos.py · render hdr modes
- refers-to: app/routers/photos.py :: render
- kind: explainer
- logged: v0.1.0 · 2026-10-07

`hdr: "display"` returns an AVIF in PQ with `X-HDR-Hist` and `X-HDR-Stops` headers for the HDR histogram; `"sdr"` renders the SDR rendition; `"visualize"` paints the areas above SDR white.

---

## app/routers/mcp.py {#routers-mcp}

### app/routers/mcp.py · _straighten, malformed requests
- refers-to: app/routers/mcp.py :: _straighten, mcp
- kind: rationale
- logged: v0.3.2 · 2026-10-08

The `auto_straighten` tool passed `ids` to `develop.autoStraighten`, which takes one `id` and only measures the angle, so the tool always failed. It now measures each photo, then sets the crop angle and the largest crop of the photo's shape that fits the rotation (`geometry.crop_fit_angle`), as the Crop tool's Auto button does. A request body that is not a JSON-RPC object, `params` that are not an object, and a tool or prompt name that is not text now get JSON-RPC errors instead of a 500.

### app/routers/mcp.py · BLOCKED
- refers-to: app/routers/mcp.py :: BLOCKED, ALLOW_DELETE
- kind: rationale
- logged: v0.1.0 · 2026-10-07

Deleting photos and folders and opening or creating catalogs stay with the person in the window unless `FORMLIT_MCP_ALLOW_DELETE=1`; everything else an agent does is undoable. After changing the tools, run `./formlit agents sync`.

### app/routers/mcp.py · call_tool, the consent gate
- refers-to: app/routers/mcp.py :: call_tool, TOOLS; app/engine/agents.py :: require
- kind: rationale
- logged: v0.6.0 · 2026-10-12

`call_tool` is the one place every `tools/call` goes through, so the gate lives there and a new tool inherits it. A refusal comes back as an ordinary tool result with `isError` set, not as a JSON-RPC error, so the agent reads the sentence and passes it on to the person. `initialize`, `tools/list`, prompts and `ping` stay open so a client can connect and list its tools before the person has decided. `get_agent_access` goes through the gate like every other tool, which keeps the rule free of exceptions.

### app/routers/mcp.py · SESSIONS, _caller
- refers-to: app/routers/mcp.py :: SESSIONS, _open_session, _client_name, _caller; setup/mcp_stdio.py :: forward
- kind: rationale
- logged: v0.6.0 · 2026-10-12

The endpoint stays stateless: no header is needed to call it and a client that sends no `Mcp-Session-Id` works. `initialize` issues one only so later calls can be named in the prompt; `SESSIONS` maps it to the client's name and keeps the newest 64. A call is named from, in order, the `x-formlit-agent` header (sent by `./formlit mcp`, plain ASCII because header values must be), the `_meta` client info of protocol 2026-07-28, then the session. A call with none of them is "an outside agent".

### app/routers/mcp.py · WINDOW_ONLY
- refers-to: app/routers/mcp.py :: WINDOW_ONLY, _run_command
- kind: warning-context
- logged: v0.7.0 · 2026-10-12

`run_command` reaches every engine command, and `terminal.write` is a shell. Every `terminal.*` and `claudecode.*` command is refused there whatever the consent setting or `FORMLIT_MCP_ALLOW_DELETE` say, so allowing an agent to develop photos never also hands it a shell on the person's computer. The window and `./formlit cli` still reach them through `/api/commands`.

### app/routers/mcp.py · _params, a forgiving run_command
- refers-to: app/routers/mcp.py :: _params, _run_command; app/ai/models.py :: ModelMissing
- kind: rationale
- logged: v0.9.0 · 2026-10-13

A real Claude Code run spent four calls on `ai.download` because each try shaped the arguments differently (`args` as a JSON string, flat `model`, `id` for the command). `_params` takes `params` or `args`, an object or a JSON string, plus any extra top-level keys, and `id` names the command when `command` is missing, so the first reasonable shape works. The missing-model refusal names the exact call and tells the agent to fall back to the mixer or a gradient if the install fails, which is what stopped the retry loop.

### app/engine/cmd_ai.py · FACE_PARTS need the face model; coverage on every mask
- refers-to: app/engine/cmd_ai.py :: FACE_PARTS, ai_parts, ai_mask; app/routers/mcp.py :: _add_mask; app/ai/parts.py :: people_parts
- kind: warning-context
- logged: v0.9.1 · 2026-10-13

`people_parts` places face skin, hair, eyebrows, eyes, lips and teeth from face boxes. With the people model installed but not YuNet, `_people` returned no faces and those parts came back with zero coverage; the tool still added the empty mask and reported success, so an agent believed it had masked the hair. `ai_parts` now requires the `faces` model for those parts. `ai_mask` reports coverage like `ai_parts`, and `_add_mask` refuses shapes under 0.2 percent, naming them, and returns each mask's coverage. People parts are rules on top of the person mask and face boxes, not a learned face parser; that is stated in the skill so agents check them with a preview.

### app/ai/models.py · pins and their verification
- refers-to: app/ai/models.py :: MODELS
- kind: rationale
- logged: v0.9.1 · 2026-10-13

Every file is pinned to a revision and a SHA-256, and the downloader discards a file whose hash differs. At v0.9.1 all 15 files were checked: two by downloading through `ai.download`, the rest against the SHA-256 Hugging Face shows at the pinned revision. Real-ESRGAN pointed at `main` and is now pinned to 107475e. Its file is a third-party ONNX conversion (skillsafe-ai) of xinntao's RealESRGAN_x4plus under BSD-3-Clause; the sky model is a mirror (JianyuanWang/skyseg) of xiongzhu666's MIT model. Both are protected by the pinned hash, so a changed upload fails closed instead of loading.

### app/routers/mcp_workflows.py · professional workflows as prompts
- refers-to: app/routers/mcp_workflows.py :: WORKFLOWS; app/routers/mcp.py :: PROMPTS, prompts/get; .claude/skills/formlit-driving/references/pro-workflows.md
- kind: rationale
- logged: v0.10.0 · 2026-10-13

Each prompt is a professional workflow from the v0.10.0 verified research, written as steps that name formlit's tools, with its sources named in the first line. They are prompts rather than skill text so every MCP client gets them, skill or not. The news prompt leads with the AP and NPPA limits because an agent's default is to "make it look great", which for news is the wrong instinct. Kept in their own module so `mcp.py` stays the protocol and the catalogue.

### app/engine/cmd_workflow.py · library.refine
- refers-to: app/engine/cmd_workflow.py :: refine; frontend/src/modules/shared/actions.ts :: library.refine
- kind: explainer
- logged: v0.10.0 · 2026-10-13

Lightroom's Refine Photos, as Adobe and Julieanne Kost describe it: unflagged become rejects (-1), picks become unflagged (0), rejects stay. One undo step. The window asks for confirmation first because it touches every photo in view.

### app/engine/cmd_workflow.py · develop.noiseByIso
- refers-to: app/engine/cmd_workflow.py :: ISO_BANDS, iso_preset, noise_by_iso; app/engine/preset_library.py :: Noise by ISO group
- kind: rationale
- logged: v0.11.0 · 2026-10-13

Stands in for Lightroom's ISO adaptive presets: each photo gets the Noise by ISO preset for the highest band at or under its ISO (800, 1600, 3200, 6400, 12800). Bands rather than interpolation, because the presets are the reviewed values and an in-between value would be invented. `blended` touches only the Detail group the preset carries. Under ISO 800 and no ISO are counted, not guessed.

### app/engine/template_library.py, cmd_templates.py · templates and shoot recipes
- refers-to: app/engine/template_library.py :: FILENAME, FOLDER, METADATA, KEYWORDS, SMART, STAGES, SHOOTS; app/engine/cmd_templates.py :: template.*, workflow.setupShoot; app/output/export_library.py :: LIBRARY
- kind: rationale
- logged: v0.11.0 · 2026-10-13

Lightroom's template families (filename templates, metadata presets, keyword sets, smart collections, export presets) as data, plus shoot recipes that bind one of each to a genre. Facts in them come from the v0.11.0 research: Creative Commons 4.0 deed URLs and CC0 from creativecommons.org; Adobe Stock and Shutterstock ask for JPEG, sRGB, at least 4 MP; Canopy MLS and Unlock MLS both ask for at least 2048 x 1536 and Canopy caps at 3000 px and 6 MB; Mpix asks for sRGB JPEG and prints at 250 ppi, WHCC prints most products at 300 dpi; Instagram's help says it keeps photos up to 1080 px across. Facts that research could not confirm are left out: no Meta aspect sizes, no claim about Lightroom's built-in filename template names. The four built-in keyword sets the window had are kept word for word (as Outdoor, Portrait, Wedding and Event Photography) so Alt+1 to Alt+9 still type the same words.
Metadata placeholders resolve from `values`, then the remembered `identity` pref (creator, email, url only), then `year`. A field whose placeholder has no value is skipped; a template whose creator, copyright or usage terms would be skipped is refused, so a half-written copyright never lands. `setupShoot` creates the set, All Photos and the stage smart collections in one change with direct inserts, because `collection.create` makes one undo step each; stage rules are scoped with a `collection = All Photos` rule plus a nested group, which `compile_rules` already supports.

### app/engine/cmd_chat.py · the Chat tab
- refers-to: app/engine/cmd_chat.py :: STATE, _argv, _run, chat.send, chat.state, chat.cancel, chat.reset; app/routers/mcp.py :: WINDOW_ONLY; Format backend/app/engine/claude_code.py (the stream-json chat it is distilled from)
- kind: rationale
- logged: v0.15.0 · 2026-10-13

Format runs a full conversation system over `claude -p --input-format stream-json` with its own permission prompts. formlit keeps one conversation and passes each message as the `-p` argument with `--resume` of the last session id, so Claude Code holds the history and formlit only keeps a short transcript for the window (200 messages, in memory). Tools are limited to `--allowedTools mcp__formlit`: anything else (shell, file edits) is denied by Claude Code in print mode, so the chat can only do what formlit's own tools do, each undoable. The MCP config carries the in-app token, so the outside-agent prompt is skipped as for the Claude Code tab. It starts through the login shell like the tab, so `claude` finds node on the person's PATH. Text deltas (`--include-partial-messages`), tool calls and tool results become `chat.delta`, `chat.tool`, `chat.toolDone`, then `chat.done` with seconds and steps; subagent events (`parent_tool_use_id`) and Claude Code's own ToolSearch are left out of the transcript. One answer at a time: a second send while busy is refused (409). Since v0.16.0 the window sends what the person typed (`text`), what Claude should also know (`context`, the selected ids) and a short label for it (`note`); Claude gets text plus context, the transcript and the `chat.start` event keep text and note, so the bubble shows only the typed words. Since v0.17.0 each tool part and `chat.tool` event carries `photos`: integer ids read from the tool's `id`, `ids`, `reference`, `from` and `photo` arguments (formlit's own argument names; booleans excluded, at most 200), so the window can show what a call touched without parsing tool input itself. `chat.cancel` terminates the `claude` process (the login shell `exec`s into it, so the signal reaches Claude Code itself); checked: stopped in 0.5 s, no process left. Verified with Claude Code 2.1.296: a catalog count over `get_catalog`, a follow-up that used the previous turn, and a rating change from the window.

### app/engine/cmd_chat.py · usage, images and the bridge (v0.19.0)
- refers-to: app/engine/cmd_chat.py :: _usage_of, _save_image, STATE usage, chat.usage events, chat.sessions, chat.adopt, _project_dir, _transcript; app/engine/claude_code.py :: argv(resume), open_(resume)
- kind: rationale
- logged: v0.19.0 · 2026-10-13

Token use comes from Claude Code's own stream: each `message_start` carries the prompt size of that API step (input plus cache creation plus cache read, which is what fills the context window) and each `message_delta` the output so far; the `result` adds the turn's totals, the cost and `modelUsage[model].contextWindow`. Session totals live in `STATE["usage"]`, reset by New Chat and adopt. Images in tool results (formlit's `get_preview`) are base64 blocks; they are written to `<data>/Chat/` so the window loads them as files instead of carrying megabytes through events and the transcript. The bridge relies on Claude Code's storage: sessions for a working folder are `~/.claude/projects/<folder with every non-alphanumeric character as ->/<id>.jsonl` (`CLAUDE_CONFIG_DIR` moves the root), checked against the folders present; `chat.adopt` reads one into the transcript (user text, assistant text and tool calls, skipping meta and sidechain lines) and continues it with `--resume`; `claudecode.open` takes `resume` to continue the Chat's session in a terminal tab. The note asks Claude for light Markdown now that the Chat renders it. Verified with Claude Code 2.1.296: 6 usage events in one answer, a saved preview image, the session listed and adopted.

### app/ai/cull.py and app/engine/cmd_ai.py · per-face scores and cull.groups (v0.21.0)
- refers-to: app/ai/cull.py :: scores (faceList); app/engine/cmd_ai.py :: cull_analyze (faceList, run), cull_groups; app/routers/mcp.py :: get_cull_groups
- kind: rationale
- logged: v0.21.0 · 2026-10-14

The window's Cull view (Phase 1 of the 2026-10-13 research plan, item 2) needs each face, not only the photo's worst eyes score. `scores` now returns `faceList`: up to six faces, largest first, each with its box (0 to 1 across the image that was scored, which is `view_rgb8` at 1024, the photo as shown with its crop), its own sharpness on the same log scale as the photo's, and its eyes-open score (None when the face is too small or has no landmarks). `cull.analyze` stores it with a `run` stamp in milliseconds. Group indexes restart at 0 on every run, so two runs on different sets would collide; `cull.groups` keys groups by (run, group) and returns the photos in the order given, each group placed where its first member appears, with the best frame, the counts of analyzed and total photos, and the scores. Photos never analyzed, and groups of one, stand alone. It is read-only and chunks the id lookup in 500s. `get_cull_groups` hands the same view to agents. Checked on the test catalog: 7 photos in 3 groups ([5, 1, 2, 4], [6, 3], [7]) with bests 5, 3 and 7; `scores` with two synthetic faces returned both boxes with per-face sharpness and eyes. The faces model could not be downloaded in the test sandbox (403 from the proxy), so real face detection on a shoot was not run this version.

### New imports indexed for search (v0.35.1)
- refers-to: app/engine/cmd_library.py :: library.import job (search index after adapt)
- kind: rationale
- logged: v0.35.1 · 2026-10-14

Follow-up from v0.31.0: when the search model is installed, an import ends by starting the search index job for the photos it added (the job is skipped if one is already running; those photos are then picked up by the next search). Checked: a portrait imported into a catalog of 68 was indexed within 15 s and came first for "woman with freckles and blue eyes" (0.98).

### Book PDFs for printers beyond Blurb (v0.35.0)
- refers-to: app/engine/cmd_output.py :: PRINTERS, _printer_checks, book.export (lulu, kdp, ingramspark); app/output/pages.py :: write_pdf (gutterTrim); app/output/layout.py :: book_pages (bleed for every printer); app/routers/mcp.py :: make_book (printer)
- kind: rationale
- logged: v0.35.0 · 2026-10-14
- sources: Amazon KDP help, paperback bleed and margins ("0.125\" (3.2 mm)", page size "trim width + 0.125\"", height + 2 x 0.125", outside margins "0.375 inches (9.6mm) for books with bleed", 24 to 828 pages for 6 x 9 in); IngramSpark Interior File Creation ("Full 0.125\" (3mm) past final trim size, except on bind/spine side", margins "a minimum of 0.5\" (13mm)", "The final page should be blank", fonts embedded, 300 ppi); Lulu help, safety margin (0.125 in bleed, "0.5\" from the trimmed edge")

Phase 3 item 7 (S12: Lightroom's Book module prints only through Blurb). The Blurb path already wrote an interior and a wrap cover with 0.125 in bleed; it now serves any printer in `PRINTERS`. Lulu keeps the bleed on all four sides. Amazon KDP and IngramSpark want no bleed on the binding side, so `write_pdf` takes a `gutterTrim`: interior pages are drawn 0.125 in narrower and right-hand pages (odd page numbers) are shifted left by the bleed, so the cut falls on the binding edge; a 10 x 8 in page came out 10.25 x 8.25 for Lulu and 10.125 x 8.25 for KDP and IngramSpark, as their formulas give. Interiors are padded to an even count, and for IngramSpark to a blank last page. The export returns notes: KDP's minimum of 24 pages, and any page with text closer to the trim than the printer's safety margin (0.375 in KDP, 0.5 in Lulu and IngramSpark). Not done: KDP's gutter widening with page count (only its first and last steps were quoted), CMYK and PDF/X-1a (IngramSpark recommends PDF/X-1a; formlit writes RGB PDFs with embedded fonts), and each printer's cover spine formula (the Blurb estimate is used).

### Generative remove controls (v0.34.0)
- refers-to: app/ai/shadows.py :: attached; app/engine/cmd_ai.py :: _plainness, _fill_hole (seed, ranking), develop.removeFill (shadows, seed, Detect Objects keeps only the parts it touched); app/routers/mcp.py :: _remove, remove_object
- kind: rationale, removed-bug
- logged: v0.34.0 · 2026-10-14
- sources: S14 (TechRadar, Lightroom Classic 2026 review: "you have no control over the process", "You get what you get"); S17 (DPReview, Adobe MAX 2025: the Remove tool "might leave their shadow or reflection", and could "insert something into the selected area, defeating the point entirely")

Phase 3 item 6, three controls for the three complaints. A bug first: Refresh ("Make three new fills") sent the same request again, and the three fills came from a fixed table (pad, flip, grain shift), so it returned the same three; checked by hashing the patches, two seed-0 runs were identical. A seed now picks the table: 0 keeps the standard set, any other number draws pads from 2.5 to 7.5 times the brush, a flip and a grain shift from a generator seeded with it; the window sends the spot's seed plus one and stores it, so Refresh always gives new fills (seeds 0, 1 and 2 shared no fill). Second, the fills are ranked plainest first: the mean gradient inside the hole over the mean in a 7 px ring around it, so a fill that invents an object or an edge sorts last instead of being the one chosen. Third, Shadows and Reflections. The shadow is found next to the object only, from its mid-height down, within 2.5 object sizes sideways and 2 below: luminance (blurred at 3 percent of the object size) under 0.72 of a background estimate and the same rg chromaticity as the inpainted ground within 0.06; components must touch a ring of 12 percent of the object size around it, must not run into the edge of the search area (that is how mowing stripes on a pitch and bands on a sill were caught), and together may not exceed three times the object's area. The background estimate is per chromaticity cluster (k-means, four, on rg at up to 256 px): the mean plus 0.7 standard deviations of that cluster within 0.6 object sizes, so a dark wall under a white sill does not lower the sill's background. Tried first and dropped: inpainting the luminance around the object (the shadow is part of the known area, so it was inpainted into its own background and never found), and a grey closing (it leaked across the sill into the wall and flagged the whole grey band). The reflection is the object mirrored below its bottom edge, taken when the horizontal gradients of the flipped object and the area below correlate over 0.35. Detect Objects also changed: SAM's mask inside the box is cut to the parts that touch the brushed area; on the Messi photo it had taken a piece of the sock above the ball with it. Measured on synthetic scenes (an object and a soft shadow or a mirrored reflection on real sand, a football pitch, water and a window sill): shadow IoU 0.75 to 0.86, reflection 0.91; error left in the shadow area after removal, object only against object with shadow: 0.50 to 0.09 (sand), 0.50 to 0.06 (pitch), 0.47 to 0.05 (reflection), 0.48 to 0.05 (long shadow on the sill). On the real Messi photo the ball comes out cleanly with or without the option and the boot and sock above it stay. `remove_object` gives agents the same tool with x, y, size, detect, shadows and seed.

### Flash and window blending (v0.33.0)
- refers-to: app/ai/flash.py :: windows, blend, _align; app/engine/cmd_ai.py :: ai.flashBlend; app/routers/mcp.py :: merge_flash_blend
- kind: rationale
- logged: v0.33.0 · 2026-10-14
- source: S37 (Fstoppers, Alex Cooke on Nathan Cool, 8 Jul 2026: "Cutting produces that telltale fake look"; paint the view in darken mode rather than select it; flash for the interior, a no-flash ambient frame to repair reflections in the glass; over-flashing adds haze and reflections; each window may need its own exposure)

Phase 3 item 5. The ambient frames are merged with `merge.hdr` (exposure from EXIF when every frame has it, else measured), so the windows exist unclipped in the radiance. The flash frame is aligned to it (MTB) and scaled by the median ratio over room pixels that are not window, not clipped and not black. Room: luminance (1 - flashAmount) x ambient + flashAmount x flash, colour (1 - colorAmount) x ambient chroma + colorAmount x flash chroma (each pixel divided by its luminance), the flambient method. Windows: pixels more than 2 stops over the median of the darker 80 percent of the room, closed by a square of 1/160 of the long side to bridge mullions, components of 0.2 percent of the frame or more, holes filled; a core (the region eroded twice that size) and a rim (dilated once), both feathered. The pull is the ambient radiance scaled so the window median sits windowEv stops over the room median (default 1) and its 97th percentile no higher than 4.5 times the room median, which keeps it under white when the room is placed at middle grey; it is laid on with min() per channel (darken mode) at full weight in the core and, in the rim, weighted by how far each pixel is over the room (1.5 to 2.5 stops), so walls beside a window are never darkened and window frames, mullions and sills stay as they were while flash reflections on the glass, being brighter, go. Tried and dropped: one feathered mask times a brightness weight everywhere (darker parts of the view, trees, got half weight and came out lighter than the sky, window detail correlation 0.83 instead of 0.95), and a cap on how much cooler the window may be than the room (the article's colour advice); it judged a blue sky as a cast and turned it orange, and since all frames share one white balance the pull already keeps the scene's own colour. Measured on two synthetic brackets built from real interior photos (a window lit 4 stops over a room under a tungsten cast with a falloff across it, three ambient frames at 0, -2 and -4 EV, a flash frame with its own falloff, some ambient spill and a reflection blob on the glass, noise): interior colour error (median log chroma against the original) 0.38 and 0.35 for the ambient frame, 0.06 and 0.07 for the blend; window detail (log luminance correlation with the original) 0.74 and 0.76 in the clipped frame, 0.95 and 0.97 blended, no window pixel clipped; brightness of a 6 px ring of wall beside the window over the far room 1.07 in both (1.06 and 1.12 in the flash frame alone, 1.28 and 1.05 in the ambient). Through the engine: 1600 x 1200 brackets of four frames in 4 s. With no flash frame named and none tagged Flash fired, every frame is treated as ambient and only the window pull runs.

### Batch skin retouching (v0.32.0)
- refers-to: app/ai/skin.py :: protect, blemishes; app/engine/cmd_retouch.py :: retouch_one, retouch.skin; app/engine/boot.py :: COMMAND_MODULES; app/routers/mcp.py :: retouch_skin
- kind: rationale
- logged: v0.32.0 · 2026-10-14
- source: S39 (Photofocus, smoothing a large portrait session in Luminar 4: a skin slider plus "AI Skin Defects Removal", about 3.5 s a photo, unattended)

Phase 3 item 4. What the evidence asks for is two things at once on a whole session: softer skin and spots gone, without opening each photo. formlit already had the parts (face and body skin from the parts model, heal spots, an adaptive Smooth Skin preset); what was missing was finding the spots and doing it per photo in one job. `retouch.skin` does, for each photo: the develop view at 2048 px without its own earlier spots (so a rerun finds the same spots), faces and skin at half that size (YuNet missed every face at 2048 on 2000 px portraits, where faces are 800 px and more), then a mask named Skin Retouch over faceSkin and bodySkin (bitmaps saved straight from the maps it already made, under the adaptive keys) with texture -0.7 x smooth, clarity -0.25 x smooth and highlights -0.6 x shine, and one heal spot per blemish with its source found now (`auto_source`) so rendering does not search. Spots carry `"auto": "skin"`; a rerun drops its own mask and spots first, so amounts can be changed and hand-made spots stay. All photos are written in one undo step; photos without a face are counted and left alone. Detection (`skin.blemishes`): Lab at the working size, skin eroded by the largest blemish radius, eyes, nose tip and mouth kept out with ellipses from the face landmarks; background lightness and redness by masked Gaussian (1.5 x the largest radius), fine values at half the smallest radius; a score of darkness and redness over their robust spread, cut at 7 - 4 x sensitivity/100; components kept between 0.6 x the smallest radius (0.4 percent of face width, at least 1.2 px) and the largest (3 percent), not elongated over 6:1 (lines, hairs), with a peak of at least 3 Lab units. Freckles were the problem: on the first pass a freckled face got 66 heals. Measured per spot, freckles are dark more than red (redness over darkness 0.47 to 0.75, median 0.56) while acne is red more than dark (median 1.07), and both had hue shifts too close to use; so with Keep Freckles on, a spot must be at least 3 units redder and its redness at least 0.8 of its darkness. Results on six Unsplash portraits (three with heavy freckles, one with acne, two with clear skin): red spots counted by the same detector fell from 35 to 5 on the acne portrait and from 26 to 9 on a clear-skinned one; the freckled faces kept their freckles (all dark spots 51 to 48 and 28 to 27, 0 or 1 heal each); fine skin texture (std of lightness minus a 2 px blur) fell 5 to 10 percent at smooth 40, so pores stay. Known limits: lesions bigger than 3 percent of face width are left (one large mark on the acne portrait's neck); faces YuNet cannot find (rotated 90 degrees, very tight crops) are skipped. Time: about 5 s a photo on the 2-core test machine, most of it the people and parts models.

### Search by description and Find Similar (v0.31.0)
- refers-to: app/ai/semantic.py :: tokens, embed_images, embed_text, probability, stored, save, forget, matrix, rank, matches; app/ai/models.py :: MODELS search; app/engine/cmd_search.py :: search.status, search.index, search.describe, search.similar; app/engine/query.py :: filter_clause (describe), _described, query (relevance), source_clause (ids order); app/engine/boot.py :: COMMAND_MODULES; app/routers/mcp.py :: _describe, search_photos_by_description, find_similar_photos
- kind: rationale
- logged: v0.31.0 · 2026-10-14
- sources: Hugging Face model card google/siglip-base-patch16-224 ("License: apache-2.0", "image-text retrieval"); github.com/google-research/big_vision README ("everything in the big_vision codebase (including models and colabs) is released under the Apache2 license")

Phase 3 item 3 (licence checked). OpenAI's CLIP was the first candidate and was dropped: its model card says "Any deployed use case of the model - whether commercial or not - is currently out of scope" and also advises against image search in a constrained environment. Google's SigLIP base (patch 16, 224 px) is Apache-2.0 on both its model card and the big_vision repository it was released from, and its card names image-text retrieval as the intended use. The ONNX export is Xenova's at a pinned commit; the int8 vision and text models (99 + 111 MB) ranked the twelve test queries exactly as fp32 did (11 of 12 top-1, the twelfth a tie between two photos that both fit), with text at 29 ms against 83. The tokenizer is SentencePiece unigram, done here from tokenizer.json with a Viterbi pass so there is no new dependency: NFKC, lowercase and punctuation removed as SiglipTokenizer canonicalises (the fast tokenizer.json alone does neither, and the model was trained on canonical text), U+2581 for spaces with one in front, unknown characters as id 2, then </s> and padding with id 1 to 64 tokens, which SigLIP requires. Images: the photo's 512 px thumbnail (rendered if missing) resized to 224, scaled to -1..1. Vectors are pooled outputs normalised, stored as float16 in Catalog/search.sqlite keyed by photo id with the content hash (size and time when there is none), so edits do not trigger re-reading and changed files do. Scores: SigLIP's own logit scale 117.33 and bias -12.93, read from the published safetensors, turn a cosine into a match probability. The match line is 0.0003 (cosine 0.041): over twelve unrelated queries on the test catalog the best wrong photo reached 0.042 once (an airplane query against the synthetic night frame with a satellite trail) and otherwise stayed under 0.025, while wanted photos sat at 0.043 to 0.075 at the median; 0.001 had dropped nine of ten La Silla frames for "night sky with stars". Strict is 0.01. The Library filter's describe key keeps photos over the line (`json_each` so tens of thousands of ids fit in one parameter) and sorts by score when the sort is relevance; the last full ranking is cached until the vectors change, so the list and its relevance pass rank once. A search over 50,000 vectors takes about 85 ms on the 2-core test machine, almost all of it the float16 to float32 conversion, done in chunks of 8,192 so memory stays flat (a float32 copy would be 6 ms but 154 MB). Indexing runs as one background job with progress, four images per batch under the shared model lock, skipping videos; 50 photos took 10.5 s. Indexing starts from the window's Describe field, Index Now, `search.index`, or `search_photos_by_description` (which indexes up to 500 missing photos first and otherwise searches what is ready and says how many are not). Removed photos' vectors are dropped at the next full index. ids sources now keep the given order under Custom Order, which Find Similar uses. Checked: "a footballer kicking a ball" found messi5 and its three enhanced copies, "beach at sunset" u5, "smiling woman in red" u2 and its session copy, "a dog" nothing; similar to u1 gave its copies (0.98) then the other portraits.

### Astro skyline and a landscape that moved (v0.30.2)
- refers-to: app/ai/astro.py :: stack (guided sky mask, groundMoved, frame_ground), _small8, ground_flow; app/develop/planes.py :: guided (reused); app/engine/cmd_ai.py :: ai.astroStack description
- kind: rationale, removed-bug
- logged: v0.30.2 · 2026-10-14

The owner saw the ridge in the v0.30.1 La Silla stack come out bumpy where one frame showed a straight line. A red overlay of where the stack differs from the middle frame (luminance after a 1.5 px blur, red from 3 to 15 noise sigmas) showed two separate faults. First, the sky model runs at 320 x 320, so at 3840 px its edge moves in 12 px steps; where a step dipped below the real ridge, the blend took aligned sky there, which on that spot is sky from 80 px away. The mask is now refined at full size with the guided filter from `planes.py`, guided by the reference's luminance (median-filtered, stretched to its 99th percentile, square root), sigma 1/240 of the long side, eps 1e-4; the edge then sits on the visible ridge and the bumps are gone. Second, the camera in that time-lapse moves: the dome drifts 7 px over the ten frames and the nearer building 3 px further sideways (parallax), so the unaligned landscape stack doubled every edge (13 percent of the slatted building differed). Each frame's landscape is now aligned to the reference with DIS optical flow (medium preset) at half size, smoothed with a 3 px Gaussian, and remapped with cubic interpolation; the frame's own ground mask moves with it, so the dropped ground in the aligned sky follows too. The flow is only used when the median flow vector over the most textured fifth of the landscape (eroded 4 px from the sky line) is at least 0.5 px: on the static Pexels set raw flow magnitude reads 0.7 px from noise alone while that median vector stays under 0.1 px, and La Silla reads 1.6 to 5.1 px. `groundMoved` in the report lists each frame's move. Results on La Silla, pixels differing from the middle frame: landscape 0.83 to 0.17 percent, the slatted building 13.5 to 0.3 percent, the 20 px band either side of the sky line 4.9 to 1.7 percent; the window light at the right, which looked like flicker, was the same motion and now matches. Star widths are unchanged from v0.30.1. The synthetic set is unchanged (ground 0.00099). On the Pexels set the band above the tree line now reads 0.0188 instead of 0.0130, but that set was built by blending moved sky and still ground with the model's own soft mask, so its truth has the 12 px steps in it and any sharper mask is marked down there by construction; its ground and sky are unchanged. Still differing on La Silla: the dish's reflections (they move with the sky but are stacked as landscape, so the stack averages them) and one spot on the dish's upper rim.

### Astro alignment for wide lenses, checked on a real time-lapse (v0.30.1)
- refers-to: app/ai/astro.py :: stars (cells), match (homography), _terms, _fit, model, maps, stack (top-connected sky, scaled ground dilation, remap)
- kind: rationale, removed-bug
- logged: v0.30.1 · 2026-10-14
- source: the owner's 4K La Silla time-lapse (SEST dish and the 3.6 m telescope dome), VP9 3840 x 2160 at 25 fps; ten frames taken every third frame from 8 s

The v0.29.0 similarity fit (shift, rotation, scale) held on the synthetic and Pexels sets but not on a real wide lens: on La Silla it matched about 55 of 400 stars and reported a 1 percent scale change that is not physical. Fitting each third of the frame alone showed why: each region's motion was consistent (0.2 to 0.4 px), but the shift between the end and middle frames ran from (79, -33) px at the top left to (61, 12) px at the bottom right, a pattern lens distortion bends beyond one projective transform. A homography after the similarity fit raised the match to 160 stars but only on the right, where the sky is darkest and most stars were found; the left third had no star within 2 px of its prediction (median miss 9 to 41 px), and stars there smeared in the stack (major FWHM 6.0 px single, 7.5 stacked). Three changes. Star selection takes the brightest in each cell of an 8 x 5 grid in turn, so every region is represented. `model` matches each of six tiles on its own (the global homography only narrows which stars a tile considers), pools the pairs, fits a cubic polynomial from the reference to each frame with 3-sigma clipping, then re-matches every star against that fit at 3 and 1.5 px and refits; `maps` adds a smooth correction from the leftover offsets (Gaussian weighted, sigma a tenth of the long side, pulled to zero where no stars are) and evaluates both on a 16 px grid placed on the pixel centres `cv2.resize` samples, so the bicubic upscale is exact at the grid points, then `cv2.remap` with Lanczos. `match` stays as the guide and for the checks. The sky mask is also cut to the regions touching the top edge (the dish's reflection of the sky was counted as sky, so stars in it were aligned with the real sky), and the ground mask grows with the frame (0.75 px per 320 px of long side) so the dome's edge left no ghost. Results on La Silla: 236 to 316 stars matched per frame (rms 0.32 to 0.75 px); median major FWHM per third of the frame, single frame against stack: 4.78/4.58, 4.64/4.36, 4.69/4.53 across the top, 4.91/4.68, 5.03/4.87, 4.48/4.27 in the middle, 6.02/5.89, 5.02/4.76, 4.90/4.73 at the bottom, so no region trails any more; fine-grain sky noise fell by 1.82 times against the ideal 3.16, because VP9's compression noise is correlated between frames and not random; the dish interior and its reflections are stacked as landscape, unaligned. The synthetic and Pexels sets still align within 0.025 to 0.039 px and 0.061 to 0.100 px of the true motion, measured on the remap itself at five points from the centre to 200 px from the corners. Through the engine: ten 8.3 MP frames in 67 s on the 2-core test machine.

### Client proofing without accounts, and astro stacking on a real photo (v0.30.0)
- refers-to: app/output/proof.py :: key_of, PAGE, write, parse, apply, comment_threads; app/engine/cmd_output.py :: proof.export, proof.import, publish.comments (client threads first); app/routers/mcp.py :: proofing_gallery, import_client_selections
- kind: rationale
- logged: v0.30.0 · 2026-10-14

Phase 3 item 2 (S10: Lightroom shares albums for comments through Adobe's cloud, so client and photographer need its accounts). formlit writes a folder: index.html with its styles, script and data inline, and images/thumb (480 px) and images/large (1200, 1600 or 2048 px) rendered through the export path with no metadata. The page works from file:// or any web host and needs nothing else: a grid, a large view with Pick, Reject, stars and a comment, keys (arrows, P, X, U, 0 to 5, Esc), a filter, and choices kept in localStorage under the proof's id (wrapped so the page still works where storage throws). Send my selections asks the client's name and saves selections-<title>-<name>.json, with the same text to copy when downloads are blocked. Each photo has a key, its id plus 8 hex of a SHA-1 of its id and content hash, so a file only lands on the photos it was made from. proof.import sets picks and rejects as flags and stars as ratings (each can be turned off), stores comments in the photo's meta as clientComments (one per proof and client, replaced on re-import), makes "Proof: <title> (<client>)" from the picks, and refuses files that are not selections files or match no photo. The Comments panel shows client comments as a thread before any publish service's. Checked: a five-photo gallery, a client in Chromium from file:// under 4x CPU (two picks, a reject, stars, a comment, all kept across a reload, the file downloaded), phone width 390 px in two columns with no sideways scroll, a fresh load with no layout shift; the import set flags 1, 1 and -1, ratings 4 and 5, the comment, and collection 30.

Astro stacking was also run on a real photo the owner provided (a 5414 x 3609 Pexels night sky, used at 60 percent): eight frames made from it with the sky turned 0.15 degrees per frame about a pole above the frame by the sky model's mask, fresh photon and read noise per frame, 80 hot pixels, and a satellite in frame 2. Alignment held within 0.023 px of the true motion with about 380 real stars matched (star residuals 0.15 px); sky error 0.0145 to 0.0076, ground 0.0050 to 0.0017, the band above the tree line 0.0184 to 0.0124; the added satellite left less residue (mean 0.007) than the sky's baseline (0.009). Sky gains are smaller than on the synthetic set because the reference is the original photo, its own grain included, and each frame was resampled twice; the horizon split used the same sky model as the stack, so that figure flatters it.

### Astro stacking (v0.29.0)
- refers-to: app/ai/astro.py :: stars, cosmetic, match, _combine, stack; app/engine/cmd_ai.py :: ai.astroStack, ai.mergePreview kind astro; app/routers/mcp.py :: merge_astro_stack
- kind: rationale
- logged: v0.29.0 · 2026-10-14

Phase 3 item 1 (S38; single source, counter-view S45). Frames are aligned to the middle one on their stars. Stars: luminance, a 3x3 median first (hot pixels are single pixels and fooled the first version: fixed in sensor space, they matched perfectly with no motion), working at 2000 px on the long side, background removed with a blurred median, peaks over 6 noise sigmas, kept only if round (second moments' axis ratio under 3, which drops satellite trails: one test frame had 394 of 400 detections on its trail), brightest 400 with weighted centroids. Matching: a vote over displacements between the 80 brightest stars of each frame (phase correlation on rendered star maps lost an 84 px shift), then nearest neighbours within a shrinking radius (1 percent of the long side plus 6, then 4, then 2 px) and a RANSAC similarity (shift, rotation, scale). Each frame then has hot pixels removed (more than twice their 3x3 median and over 8 noise sigmas; stars spread over several pixels never meet both) and is warped with Lanczos. Frames go to float16 memory-mapped files in a temporary folder, so memory stays flat with the frame count, and are combined in strips: Reject Outliers keeps samples within 2.5 robust sigmas of the median and averages them, or Median, or Average. Keep the Landscape Sharp stacks the frames a second time unaligned and blends the two with the sky model's mask; in the aligned stack, pixels that were ground in that frame (the ground mask warped like the frame, dilated) are dropped, which removed a ghost of the ridge above the horizon. Measured on eight synthetic 2400 x 1600 frames with a known truth (a star field turning 0.25 degrees per frame about a pole above the frame, a fixed ridge, photon and read noise, 60 hot pixels, a satellite trail): alignment within 0.016 px of the true rotation in every frame (star residuals 0.15 px, 360 to 381 stars matched); sky error 0.00392 for one frame, 0.00450 for a plain average (trail and hot pixels kept), 0.00126 with Reject Outliers and the landscape kept; ground 0.00338 to 0.00099; the 40 px above the horizon 0.00414 to 0.00162; star width 3.15 px against 3.06 in the truth (no trailing); the trail's largest residue 0.006 of its 0.5. Through the engine with the sky model, 8 frames of 3.8 MP took 46 s on the 2-core test machine.

### Sessions (v0.28.0)
- refers-to: app/engine/cmd_sessions.py :: FOLDERS, active_root, output_folder, save, _loop, _register, _restore, _activate, session.*; app/engine/boot.py :: COMMAND_MODULES; app/engine/cmd_library.py :: tether_start (session Capture); app/output/export.py :: settings (session Output), meta_rec (no develop); app/routers/mcp.py :: session, session_move
- kind: rationale, removed-bug
- logged: v0.28.0 · 2026-10-14

Phase 2's last item, from the research (S24, S25, S28, S40, S44; Capture One's Sessions 101 read for the model): a session is a folder with Capture, Selects, Output and Trash and a `<name>.flsession` manifest (format, version, name, created, folder names). formlit stays one catalog: a session's folders are catalog folders, and what makes the folder portable is `.formlit/settings/<path inside the session>.json` per photo (develop settings, rating, flag, label, captions). A daemon thread writes changed files every 5 seconds while a session is open (changes found by comparing the stored develop, rating, flag, label and meta, not a revision), and close, open of another session and every move write them at once. Open imports Capture, Selects and Output in add mode (Trash stays out of the grid) and restores saved settings only onto photos with no develop settings yet, so reopening never overwrites newer edits. Moves use photo.move (file and XMP sidecar) and move the settings file too. Tethering with no destination given captures into the open session's Capture folder; export with no folder writes to its Output. AI mask bitmaps are not copied into the folder: on another machine they are recomputed when first needed, and an edge-point edit on such a mask is then inert (its signature no longer matches). Checked: three shots into Capture, an edit and a rating written within 5 s, Selects and Trash moves took their settings files, export went to Output, and a second engine with an empty catalog opened the folder and got the exposure, contrast and rating back.

Found on the way and fixed: rendered exports (JPEG, PNG, TIFF, WebP, AVIF, HEIC) embedded the edit recipe (fl:develop and crs: settings), so re-importing an export applied the edits a second time; the session's Output made it visible. Only originals and DNG exports carry the recipe now, which their branches add themselves.

### The learned denoiser (v0.27.0)
- refers-to: app/ai/models.py :: denoise; app/ai/nets.py :: scunet; app/ai/enhance.py :: _to_srgb, _from_srgb, denoise (learned path)
- kind: rationale
- logged: v0.27.0 · 2026-10-14

Phase 2's denoiser. Two exports of Kai Zhang's networks were tried: DRUNet colour (MIT, ONNX by synthscript, takes a noise level) and SCUNet real-world PSNR (Apache-2.0 upstream, MIT weights text, ONNX by Heliosoph, blind). PyTorch could not be installed here to compare against the original .pth files, so each export was checked against the papers' behaviour: on six clean 256 px crops with added Gaussian noise (sigma 25) the noisy input scored 20.55 dB, a blur 28.74, DRUNet 32.79 and SCUNet 33.15, which a broken export (random biases, for example) would not reach. On real noise, eight 384 px crops of four SIDD-CC pairs (smartphones at ISO 3200 to 10000; research terms, test only, nothing shipped): noisy 18.21 dB, the old non-local means at 50 26.80 and at 100 27.81, DRUNet 18.45 to 20.97 at sigma 5 to 25 (trained on white noise, it barely touches demosaiced, correlated noise), SCUNet 29.99, best on every crop. So `denoise` is SCUNet (two files, the graph and its external weights, kept side by side under `scunet/`, both hash pinned, 77 MB). The engine divides the linear photo by its 99.98th percentile, applies the sRGB curve (the network was trained on display images), denoises in 256 px tiles with 32 px of context padded to multiples of 64, and undoes both; values above the percentile are kept. Tiles against one pass: mean difference 0.0013, 0.0019 at a seam. Amount keeps (1 minus amount/100) cubed of the removed noise as grain: 0 changes nothing (checked identical), 50 keeps 12.5 percent (28.79 dB on four 800 x 600 crops, against 26.80 for the old default), 100 keeps none (29.73). Without the model the old non-local means runs as before. Time on the 2-core test machine: 30 s for 0.48 MP, 99 s for 1.6 MP, so about 17 minutes for 16 MP; it runs as a background task with progress and Cancel, and on machines with CoreML, DirectML or CUDA onnxruntime uses them.

### Edge points on AI masks (v0.26.3)
- refers-to: app/develop/masks.py :: outline_fill, _outlined, _bitmap (outline), load_bitmap, _coverage; app/engine/cmd_ai.py :: develop.maskOutline
- kind: rationale
- logged: v0.26.3 · 2026-10-14

The owner asked for a dot on the edge of each mask segment so a wrong AI edge can be fixed by hand. A bitmap component may carry `outline`: `orig` (the polygons the dots started from), `edit` (where the dots are now) and `sig` (the bitmap file's size when the outline was made). Polygons are in the bitmap's own space, the full oriented frame from 0 to 1, the same as brush points. When the bitmap is read, both are filled at twice the bitmap size with anti-aliasing and averaged down; the result is max(bitmap times (1 minus where orig exceeds edit), where edit exceeds orig). So the edit adds solid area where dots moved out, cuts where they moved in, and keeps the model's soft edge (hair, fur) wherever the two outlines agree. Refine, Shift and Feather then apply on top. The signature makes an outline inert when the bitmap is recomputed for another photo (sync, paste, presets) or replaced, since a fresh bitmap has another size; virtual copies share the file and keep it. `develop.maskOutline` thresholds the bitmap at 0.5, takes outer contours and holes (RETR_CCOMP; cv2.fillPoly fills them even-odd, so a hole stays a hole), drops pieces under 0.15 percent of the frame, keeps up to 12, and simplifies each with approxPolyDP until it has at most 64 dots (fewer for short outlines, at least 8). Checked: an unchanged outline leaves the bitmap identical (difference 0); growing the outline 6 percent raised coverage 0.572 to 0.616, shrinking it lowered it to 0.510; a ring's hole stayed empty.

### Hair and skin parts, each person apart, fills on a crop (v0.26.2)
- refers-to: app/ai/models.py :: parts, instances; app/ai/nets.py :: person_classes, instances, _iou, sam_prompts, lama (crop); app/ai/parts.py :: people_parts (classes); app/ai/people.py :: from_instances, refine; app/engine/cmd_ai.py :: _people, _part_maps, remove_people (people found at view size)
- kind: rationale, removed-bug, known-limit
- logged: v0.26.2 · 2026-10-14

The owner reviewed v0.26.1: the hair mask was poor and removing one man from a group left his arm and leg because his person mask missed them. Hair: the old rule took the head ellipse above 62 percent of the face height, so long hair below it could never be selected. A colour rule sampled at the crown was tried and failed on a hood (it sampled the hood). Now the `parts` model (Google's MediaPipe selfie multiclass, Apache-2.0, 16 MB, ONNX conversion by senty-au pinned by hash) gives hair, face skin, body skin and clothes; its probabilities (softmax over six classes, 256 px, stretched not letterboxed) times 1.25, clipped, times the full-resolution people matte for the outer edge. The conversion was checked against Google's own TFLite file from storage.googleapis.com with LiteRT on four photos: largest difference 6.4e-5 in logits, every pixel's class the same. Without the model the old rules still run. People: the colour watershed gave the man's far leg and his hand to his neighbour. SAM with points chose shirts, not whole people, and with boxes it speckled where arms overlap (kept as `refine`, used only when `instances` is missing). Now the `instances` model (torchvision Mask R-CNN ResNet-50 FPN v2, weights BSD-3, ONNX Model Zoo export Apache-2.0, 186 MB, pinned by hash) finds each person: 4 of 4 in the sunset group (the backlit one the head split missed), 8 of 8 on the bench, none from the crowd behind Messi. The export has a fixed 224 px input and its masks are pasted on a 224 canvas, so each person is run again on a crop around its box (25 percent wider, 10 percent taller) and that finer mask replaces the first inside the crop, with the first kept outside it (zeroing outside gave straight seams). Pixels go to the highest mask times detector score (score squared took every pixel from the backlit 0.68 person). Remove People now finds people at the same 1024 view as Detect People and scales the masks up, so person numbers match (they differed between 1024 and full size). Fills: LaMa is 512 px and the whole photo was squeezed to it, so a person-sized hole on a 2400 px photo was filled at a fifth of its resolution; above 768 px the fill now runs on a square crop 2.2 times the hole's size (at least 512) and pastes back. Result on the sunset group: the man's head, both legs, his arm and the towel are in his mask and all are removed; a soft smear stays beside his friend where the fill invents what was behind two overlapping people. The ball removal is unchanged and clean. Cost: Detect People takes 15 s on the four-person photo and about 30 s on eight on the 2-core test machine (one crop pass per person).

### The model features on their real models (v0.26.1)
- refers-to: app/ai/nets.py :: sam_box (box optional); app/engine/cmd_ai.py :: ai_mask, _render_bitmap object, _people, hdr writers ("raw": True); app/ai/people.py :: _heads, persons; app/ai/cull.py :: scores (exposure judged on the largest face); app/ai/dng.py :: write_linear_dng (display); app/services/decode.py :: DNG private info (display)
- kind: rationale, removed-bug, known-limit
- logged: v0.26.1 · 2026-10-14

Hugging Face became reachable from the build machine on 2026-10-14, so all eight models were installed through `ai.download` (hashes checked) and every model feature was run on real photos for the first time: three portraits, two groups, three landscapes with sky (Unsplash, test only, not shipped) and OpenCV's messi5 sample. My v0.26.0 note that GitHub downloads were refused was wrong: only browsing repositories not attached to the session is refused; release files and raw files download. Working as built: sky on clear skies (0.44 and 0.39 coverage, clean horizons), people, subject, face skin, hair, lips, teeth, depth range, faces (4 of 4 found, a reframed second shot of one person suggested as that person, three other people kept apart), generative remove of a ball (three clean variants), super resolution (sharper than bicubic). Four bugs fixed. (1) A click with no box was sent to SAM together with an invented centre box (25 to 75 percent), so a click outside the centre selected whatever the box held (a wall click returned the subject's hood); the box is now sent only when there is one (the decoder takes zero boxes) and a click alone selects what is under it. (2) With the faces model installed, Detect People turned off its split by connected regions, so people facing away were never found (0 of 8 in a group seen from behind); the split now runs for any region with no face seed, and a region that holds several people is split at the bumps of its top outline (`_heads`: blurred top profile, a bump at least 0.35 of a head higher than both sides within 2.5 heads, head taken as 0.14 of the region height): 7 of 8 and 3 of 4 found, no false split on a single portrait (lower thresholds split one man into three). Head seeds now reach the region's bottom, so legs stay with their person. (3) Culling judged exposure over the whole frame, so a low-key portrait on black scored 0; with faces it judges the largest face (now 93.4). (4) Enhanced DNGs made from JPEG, PNG, WebP or TIFF were decoded as raw and got the raw base curve and saturation lift: mean brightness 100 became 161 out of 255. The writer now records `display` for a non-raw source and the decoder treats such a DNG as display-referred (raw false, relative white balance): 100.6 and 99.9 against the source's 100.4. HDR and HDR panorama merges keep the raw path on purpose, since their range exceeds the sources'. The v0.25.0 focus stack of a TIFF bracket had this bug too and is fixed by the same change. Known limits, not bugs: the sky model rates a fog-filled valley as sky (0.65) above the real hazy sky (0.38) on one photo; landscape water covers only the breaking waves on a beach; removing one person from an interlocked group leaves a hand and a leg; eyes on a laughing face read as closed (29); super resolution takes 56 s for 0.19 megapixels on the 2-core test machine.

### app/develop/skin.py and app/engine/cmd_color.py · skin-tone uniformity (v0.26.0)
- refers-to: app/develop/skin.py :: to_ycc, from_ycc, hue_of, weight, apply; app/develop/render.py :: _skin, render, render_region; shared/controls.json :: skin.hue, skin.range, skin.hueUniformity, skin.satUniformity, skin.lumUniformity, panel mixer section skin; app/engine/cmd_color.py :: develop.skinPick
- kind: rationale
- logged: v0.26.0 · 2026-10-14

Phase 2 reordered: the learned raw denoiser (item 2) needs model weights downloaded, hash-pinned and run, and from the build machine both Hugging Face and GitHub downloads are refused (connection refused and 403 on 2026-10-14). So it waits, and the colour-editor item moved up (S24, S28, S40, S41, S42: Capture One's colour editing and skin tones). formlit already had Point Color for shifting a picked colour; the new part is uniformity. It works after the finish, in YCbCr (BT.601) on the output values, which is exactly invertible and needs no assumption about the output space's primaries or curve. It is skipped for linear and HDR outputs. Selection is a soft band of chroma angle around `skin.hue` (`skin.range` wide, fading over half that again), times a chroma floor (near-greys untouched) and a luma window (deep shadows and clipped highlights untouched). Uniformity pulls each pixel toward the local average within the selection: hue by rotating toward the circular mean of the chroma vectors, saturation toward the mean chroma length (both over 1 percent of the long side), and lightness toward a 0.5 percent blur. So blotches even out while the face's modelling stays. Averages are local, not of the whole frame, so a 1:1 region renders the same as the full view (mean difference 0.004 in a test overlap, the blur near the tile edge). It belongs to the Color Mixer panel and its on/off switch, sliders come from the control table (so sync, presets, layers and `develop_set` reach it), and it is not written to Camera Raw XMP. On photo 5's face with all three at 100: hue spread 20.0 to 14.6 degrees, saturation spread 0.0186 to 0.0164, lightness detail 0.0535 to 0.0245; pixels outside the selection changed by exactly 0. Default hue 131: eight sample skin colours I chose from very light to very deep all measure 126 to 137, so the default with a 30 degree range covers them; these samples are my own picks, not measured skin data. `develop.skinPick` renders the photo without skin uniformity, averages a small patch at the click, and returns the hue, the chroma and whether it lies in 95 to 165 (skin-like). The test illustration's lavender skin read 42 to 43 and was flagged as not skin-like.

### app/ai/merge.py and app/engine/cmd_ai.py · focus stacking (v0.25.0)
- refers-to: app/ai/merge.py :: FOCUS_POWER, FOCUS_SIGMA, _pyramid, focus_stack; app/engine/cmd_ai.py :: ai.focusStack, ai.mergePreview kind focus; app/routers/mcp.py :: merge_focus_stack
- kind: rationale
- logged: v0.25.0 · 2026-10-14

Phase 2 item 1 (S8, S31, S36, S46: focus stacking is the top missing feature, done in Photoshop today, and absent from Lightroom's merge). Frames are ordered by capture time and aligned to the middle one with an affine ECC fit on a 1600 px sqrt-encoded grey proxy. Affine rather than translation, because focus breathing changes the image scale between frames. Translation is scaled back to full size and the warp is bicubic. On a synthetic stack the fit was within 0.006 px of the true transform including a 0.5 percent scale; bicubic halved the error of bilinear and kept the sharpness bilinear lost. A failed fit falls back to no shift for that frame. Sharpness per frame is the Laplacian energy of the sqrt-encoded luminance at half size, blurred over 0.3 percent of the long side. Weights are that energy to the 4th power, normalized across frames, then applied through a Laplacian pyramid blend (up to 7 levels) in sqrt space and squared back, so transitions between frames leave no seams and highlights are not dulled. Frames are held in memory as the HDR merge does. The result is cropped to the largest rectangle every frame covers. The DNG takes the middle frame's settings minus crop, masks, spots, red eye, lens blur and layers, and is stacked with the frames when asked. `ai.mergePreview` gained kind `focus` for the dialog at 900 px. Measured: a synthetic three-frame stack with one sharp third each came out at least as sharp as the best frame in every third (3.15, 4.15, 3.20 against 3.15, 4.14, 3.04), with a depth map choosing the right frame per third. A real 16-bit TIFF bracket made from a test photo, imported and merged through the command, gave 10.4, 46.0 and 15.4 against the best frames' 12.3, 45.8 and 16.7, cropped from 1536 x 1024 to 1519 x 1016. The outer thirds keep 84 to 92 percent, the cost of resampling the moved frames. A depth map is computed on request but not yet shown.

### app/develop/layers.py and app/engine/cmd_layers.py · adjustment layers (v0.24.0)
- refers-to: app/develop/layers.py :: PHOTO_ONLY, layerable, active, merged, alpha, composite; app/develop/render.py :: render, render_region; app/develop/settings.py :: LISTS, GROUPS layers, UNPICKED, UNSYNCED_GROUPS, sanitize layers; app/engine/cmd_layers.py :: develop.addLayer, develop.setLayer; app/routers/mcp.py :: add_layer, set_layer
- kind: rationale
- logged: v0.24.0 · 2026-10-14

The best-corroborated wish in the research (S23 to S28, S31): layers that reach the whole toolset, where Lightroom's masks reach a subset. A layer is `{id, name, visible, opacity 0 to 100, settings, mask {components, invert, source}}`, at most 8 per photo. `settings` holds the photo's own groups, copied when the layer is made, deep-merged over the photo at render, so anything a layer does not hold comes from the photo. Groups that change the linear image or the frame stay with the photo (`PHOTO_ONLY`: crop, orientation, geometry, optics, spots, redEye, lensBlur, masks, layers, wb, profile, disabled, hdr, and the `nr*` keys of detail). So every layer shares the cached linear image, the sampled frame and the evaluated masks, and only the finish stage reruns. Compositing happens after the finish, in output values: `out + (layer - out) * alpha * opacity`, the way an adjustment layer blends in an editor. The planes cache is passed as a copy, because planes depend only on the scale and a layer may need a plane the base did not. The mask uses the same format and evaluator as a local mask, so AI kinds, brushes, gradients, ranges and the v0.23 edges all work. An empty mask means the whole photo, and an inverted empty mask means nothing. Measured on photo 5 through `render` and `render_region`: a layer at 0 percent is pixel-identical to no layer; 50 percent gives exactly half the change (0.042 against 0.0835 / 2); the subject layer plus the same layer inverted equals the whole-photo layer (0.0835 + 0.2382 = 0.3217); the 1:1 region path composites too. `develop.addLayer` copies the photo's layerable groups, applies `values` by control id (photo-only ids such as `wb.temp` are refused and listed as `skipped`), and takes its mask from an AI kind, the whole photo or an existing mask's components. `develop.setLayer` finds a layer by id, name or position. Layers are left out of default sync and paste (like masks, their bitmaps are per photo) and are not written to Camera Raw XMP, which has no such thing. Known limit: treatment (colour or black and white) is read from the photo in the window, so a black-and-white layer can be made through `values` or agents but not from the Treatment buttons yet.

### app/develop/masks.py · per-component edges and the refine brush (v0.23.0)
- refers-to: app/develop/masks.py :: EDGE_SHIFT_MAX, EDGE_FEATHER_MAX, EDGE_WORK_RADIUS, _scaled, _edges, _coverage (bitmap kinds), _alpha (op refine); app/services/xmp_presets.py :: refine components skipped; app/routers/mcp.py :: _add_mask, add_ai_mask refine, shift, feather
- kind: rationale
- logged: v0.23.0 · 2026-10-14

Phase 1 item 3 in the chosen order (S12, S17, S18: AI masks that grab too much or too little, or leave a glow, and get fixed by hand). AI (bitmap) components now carry `refine`, `shift` and `feather`, applied in that order where the bitmap is read. Refine reuses the mask-level guided snap. Shift is a grey-level dilate or erode with an elliptical element of up to 2 percent of the long side, and feather a Gaussian of up to 3 percent. Both scale with `frame.px_per_long`, so the 1:1 view, the fit view and a full-size export agree. Radii above 16 px are worked on a copy scaled down to bring the radius to 16 and then scaled back, which keeps a 6000 px export from running a 240 px kernel. Measured on a half-filled test mask: shift 50 moved the edge exactly 1 percent and 100 moved it 2 percent at 600, 2400 and 6000 px; feather 100 gave a 10 percent soft band at 600 and 2400; refine 100 snapped the edge to the guide's edge at both sizes; all three at 0 return the coverage untouched (same array). The mask-level `refine` stays as it was. A component with op `refine` (the Refine Edge brush) applies a full-strength snap of the mask built so far, only where its strokes cover. It is skipped as a first component, and it is not written to Camera Raw XMP, because Lightroom would read a paint component as additive. Edge keys are formlit's own; Lightroom ignores them in XMP, so a mask round-tripped through Lightroom loses them. Masks are evaluated in numpy only, so the numba kernel and its reference are unchanged. `add_ai_mask` takes `refine`, `shift` and `feather` for AI kinds (not depth, whose feather means the depth band). Verified through `/mcp`: a subject mask with refine 40, shift -20, feather 15 stored those values, rendered through `get_preview` with no "mask skipped" warning in the log, and undo removed it.

### app/services/codes.py and app/engine/cmd_captions.py · code replacements, caption variables, required fields (v0.22.0)
- refers-to: app/services/codes.py :: settings, parse, expand_codes, expand_tokens, expand_fields, missing; app/engine/cmd_captions.py :: codes.*, metadata.checkRequired, require_for_export; app/engine/cmd_library.py :: set_meta; app/engine/cmd_output.py :: export_run; app/routers/mcp.py :: set_metadata, set_code_replacements, check_required_metadata
- kind: rationale
- logged: v0.22.0 · 2026-10-14

Phase 1 item 3 of the research plan (news and sports: S11, S35, S49). Expansion lives in `photo.setMeta` because every metadata write passes through it: the Metadata panel, metadata presets, `template.applyMetadata`, Sync Metadata and agents' `set_metadata`. So a code typed anywhere expands the same way, and undo restores the text from before. Codes sit between delimiter marks (`=` by default; `\`, `#`, `~` and `|` offered) and are 1 to 40 letters, digits, `_`, `.` or `-`, so a sentence with an equals sign and spaces is not mistaken for a code. Lookup is exact first, then case-insensitive. Codes not in the set are left as typed and returned as `unknownCodes`, so a typo is visible instead of silently dropped. Sets are plain text, one code per line (a tab, or the first comma, separates code from text), in Photo Mechanic's single-column style; multi-column codes (one code filling several fields) are not supported yet. They live in preferences (`codes`) beside the delimiter, the on switch, the required fields and `enforce`. Files are read as UTF-8, UTF-16 or Windows-1252. Caption variables (`{date}`, `{time}`, `{year}`, `{month}`, `{day}`, `{camera}`, `{lens}`, `{focal}`, `{filename}`, `{name}` and the photo's own `{city}`, `{state}`, `{country}`, `{location}`, `{sublocation}`, `{event}`, `{creator}`, `{credit}`, `{headline}`, `{jobId}`, `{personShown}`) are filled per photo after codes. A known variable with no value becomes empty rather than leaving `{camera}` in a delivered caption; unknown brace text is untouched. `template.applyMetadata` fills its own placeholders before dispatching, so the two never compete. Required fields: `metadata.checkRequired` reports per photo and per field; `export.run` (and so Export with Previous) refuses only when `enforce` is on, with the counts per field in the message. Publish services are not checked yet. Verified through the API on the test catalog: a set of three then four codes; `=23=` and `=crypto=` expanded, `=bos=` reported unknown before it was added; `{date}` filled; required caption, headline and city reported for photos 1 and 5; export refused with enforce on; test values cleared afterwards.

### app/engine/claude_code.py · settings from Preferences
- refers-to: app/engine/claude_code.py :: _pref, _runnable, cli, workdir, status, open_; app/core/prefs.py :: DEFAULTS claudeFolder, claudeBin, claudeFirstMessage
- kind: rationale
- logged: v0.14.0 · 2026-10-13

Order of choice: the preference, then the environment variable, then the default (the `Agent` folder; `claude` on the PATH, the usual install folders, the login shell). A preferred program that is not an executable file is skipped rather than failing the tab, and `claudecode.status` says so in `binNote`, so a typo never leaves the person without Claude Code. A folder that cannot be created raises a CommandError naming it instead of an OSError. The first message is only used when a tab is started, never typed into a running one, and an explicit `prompt` wins; it is passed as one argument through `shlex.join`, so quotes in it are safe (checked with an apostrophe).

### app/routers/mcp.py · show_in_window reference
- refers-to: app/routers/mcp.py :: _show, show_in_window; frontend/src/app.ts :: agent.show
- kind: explainer
- logged: v0.12.0 · 2026-10-13

`reference` rides on the existing `agent.show` event; the window opens Develop's Reference View with it. The engine keeps no reference state: Reference View is a view, not a catalog change, so nothing is undoable or stored.

### app/services/importer.py · {shoot} at import
- refers-to: app/services/importer.py :: _destination
- kind: warning-context
- logged: v0.11.0 · 2026-10-13

The window's import naming list offers "Shoot Name - Filename" (`{shoot}-{name}`) but `_destination` never passed a shoot, so files came out as `-IMG_0001`. The custom text now fills both `{custom}` and `{shoot}` at import.

### app/engine/cmd_develop.py · match_exposure reference
- refers-to: app/engine/cmd_develop.py :: match_exposure
- kind: warning-context
- logged: v0.10.0 · 2026-10-13

The reference was `SESSION.active or pids[0]`: the window's active photo even when an agent passed other ids, so an agent's call matched against whatever the person had open. It is now the active photo only when it is among the ids, as in the window's own use.

### app/routers/mcp.py · add_ai_mask parts
- refers-to: app/routers/mcp.py :: _add_mask; app/engine/cmd_ai.py :: ai_parts
- kind: explainer
- logged: v0.9.0 · 2026-10-13

The engine could mask people and landscape parts (the adaptive presets used them) but the tool could not ask for them, so agents reached for an object box. `parts` with kind people or landscape goes through `develop.aiParts` and puts every requested part in one mask as added components.

### app/routers/mcp.py · LIST_CACHE, ttlMs and cacheScope
- refers-to: app/routers/mcp.py :: LIST_CACHE, mcp (tools/list, prompts/list)
- kind: warning-context
- logged: v0.7.0 · 2026-10-12

On protocol 2026-07-28 a list result must carry `ttlMs` (a number) and `cacheScope` (public or private). Without them Claude Code 2.1 rejects `tools/list` and `prompts/list`, retries, and keeps the server connected with no tools, which looked like formlit not connecting at all. 60 seconds and private: the list only changes with a new engine build, and it belongs to this computer. The 2025-11-25 replies stay as they were.

---

## app/engine/cmd_style.py and v0.36.0 follow-ups {#cmd-style}

- `develop.applyStyle` (Apply My Style, MCP `apply_my_style`): a kNN over the search model's SigLIP image vectors of the person's edited photos (edited=1, at least one of the eleven tone and presence controls non-zero). The k nearest (default 5) are weighted by exp(20 · (sim - best sim)) so the closest photo dominates when it is clearly closer; exposure is shifted by the weighted log2 difference in median luminance (Rec. 2020 luma on the preview source, every fourth pixel), so a darker photo gets more exposure than its neighbour had. amount blends with the current values; one change, one undo step. Fewer than three examples is refused rather than guessing.
- Validation (scratchpad style_eval2.py, leave-one-out over 27 distinct photos, a synthetic consistent photographer: per-scene target brightness and slider offsets from SigLIP text-prompt scenes plus noise): style 0.25 EV exposure error and 5.4 points on the other sliders (median 4.4); the mean of all edits 1.46 EV and 8.6; no edit 1.41 EV and 12.7. The first draft (five real edits) did worse than no edit on exposure, which is why it waited for this check.
- query.py: a collapsed stack now shows its first matching member when the top does not match the filter (lead stack_pos per stack among the matching rows), so a text or describe filter no longer hides matches inside collapsed stacks. Verified: a stack of photos 4, 5, 6 collapsed, filter "camera-2" returns 6; no filter returns only 4.
- query.py: smart collection rule field `describe` (contains is "looks like", notContains the opposite) through the search model's matches, as a json_each id list like the describe filter.
- skin.py `max_size` (retouch.skin `maxSize`, percent of the face width, 0.5 to 8, default 3): only the size cutoff moves; erosion and the background blur stay at 3 percent so the score scale is the same for every setting and the found set grows monotonically with the size (69 photos: 70 spots at 1, 84 at 3, 84 at 6). Letting the blur follow the size dropped detections at 6 (41) because the wider background raised the noise floor.

---

## v0.37.0 follow-ups {#v0-37-0}

- cmd_output.py PRINTERS kdp `gutter`: KDP's minimum inside margin by page count (24 to 150 pages 0.375 in, 151 to 300 0.5, 301 to 500 0.625, 501 to 700 0.75, 701 to 828 0.875; KDP Help "Set trim size, bleed, and margins", corroborated by ScribeCount's print formatting requirements). `_printer_checks` notes text closer than that to the binding: the left edge on odd (right-hand) pages, the right edge on even pages, measured from the trim (bleed taken off). Checked: 200 pages with text 0.45 in from the binding is reported, 0.55 in is not; 400 pages reports 0.55 in.
- proof.py `limit` (proof.export `limit`, MCP proofing_gallery `limit`): the gallery shows "N of LIMIT picked" and refuses another pick at the limit with a line in the header, so the client unpicks first. 0 means no limit. Checked in Chromium: limit 2, third pick refused.
- Export post action `ftp` (After export, Send by FTP): the exported files are sent with `web.send_files` (FTPS by default, plain FTP when tls is false) into the remote folder, made if missing. The exported copies carry the export's metadata; originals are untouched. `export.scrub` blanks the FTP password before the settings are kept as lastExport or saved in a preset, so it is typed per session. A failed send raises after the export, naming how many files were exported. Checked against a local FTP server: 2 files in /incoming/today; lastExport holds no password. SFTP is not built: it needs paramiko, a new dependency.

---

## v0.38.0 close-out {#v0-38-0}

- flash.py `per_window` (ai.flashBlend `perWindow`, default on): each connected window region (win > 0.05) gets its own gain from its own median and 97th percentile, so a sunlit and a shaded window both land windowEv stops above the room. Off keeps one gain for all. Checked on a synthetic room with windows 3 and 6 stops over the room: one gain left the dimmer window 1.5 stops below the room; per window both read +1.5. The report gives `windowGains`; `windowGain` is the smallest.
- web.py `_sftp_send` (post.ftp.protocol `sftp`): paramiko 4.0.0, password or key file. Unknown host keys are refused (paramiko's default reject policy) unless trustNew is on, which accepts and saves the key to ~/.ssh/known_hosts when that folder exists. Checked against a local paramiko SFTP server: unknown host refused, 2 files sent with trustNew, wrong password refused.
- Freeze: `--collect-submodules app` and `--collect-submodules paramiko` in setup/freeze_backend and the .bat. The hidden-import list had fallen behind boot.py (cmd_search, cmd_style, cmd_retouch, cmd_sessions, cmd_captions, cmd_layers, cmd_color were missing), so the frozen engine's selfcheck would have failed; collecting the whole package keeps it in step. The selfcheck lists paramiko. Not frozen this turn.
- cmd_ai.py Remove `spot.sampleFrom` [x0, y0, x1, y1] (MCP remove_object `sample_from`; window: Sample from Above, Below, Left, Right, a box of about six brush sizes beside the spot): the crop LaMa sees keeps only a thin ring around the hole (0.15 brush radii) and the rest is replaced by the sample area, mirrored and tiled with a seeded offset, so the fill borrows that texture; the result is composited through the hole's alpha only. Masking the non-sample context instead (first try) made LaMa produce flat fills. Checked on stripes over plain red: row-to-row variation in the fill 10.6 sampling the plain area, 22.9 sampling the stripes, 25.1 with no area.
- shadows.py: the search region reaches 4 object sizes to each side and 1.5 above (was 2.5 and none above); a shadow must touch the object's lowest 30 percent (its feet), not any part of it; the size cap is 6 times the object (was 3). Synthetic scenes, IoU old to new: very long low-sun shadow 0.00 to 0.77, shadow cast away from the camera 0.19 to 0.71, a dark object beside the subject at mid-height no longer taken (0.64 to 0.78), short and medium shadows unchanged (0.78, 0.79). Not handled: a shadow fully hidden behind the subject that appears only above its head.
- pages.py CMYK (book job.cmykProfile, MCP make_book cmyk_profile, Book Colour select listing the CMYK profiles found): images go through Little CMS (sRGB to the profile, perceptual) and are written as CMYK JPEGs; text, strokes, crop marks and backgrounds use the profile's CMYK values, with pure black as K only. Checked: a 14-page IngramSpark export with FOGRA39L had 24 of 24 images CMYK (pdfimages), and poppler renders them with the right colours. Not done: PDF/X. A PDF/X-1a or X-4 file needs an OutputIntent with the profile embedded, every font embedded (the standard PDF fonts are not), TrimBox and BleedBox, and a preflight check (Acrobat or callas pdfToolbox) that is not available here.

---

## v0.39.0 close-out {#v0-39-0}

- pdfx.py, PDF/X-1a:2003 (book job.pdfx with a CMYK profile; MCP make_book pdfx): reportlab writes the pages with the Liberation fonts (shared/fonts/liberation, SIL OFL 1.1, metric-compatible with Helvetica, Times and Courier, so wrapping does not move) embedded as subsets, including the canvas's initial font (initialFontName; without it every page carried an unembedded Helvetica); pikepdf then adds the GTS_PDFX output intent with the CMYK profile embedded, TrimBox (bleed taken off, none on the binding side for KDP and IngramSpark interiors) and BleedBox on every page, GTS_PDFXVersion, GTS_PDFXConformance, Trapped False, Title and XMP, and saves as PDF 1.4. `pdfx.check` re-opens each file and tests those requirements plus fonts embedded, images in DeviceCMYK or DeviceGray, no transparency and no RGB operators in the content; book.export returns its findings and adds them to the notes. Checked: IngramSpark and Lulu exports, interior and cover, no findings; pdffonts shows both faces embedded; pdfinfo shows the boxes (interior 10 x 8 in: trim 720 x 576 pt); qpdf --check clean. This is a self-check against the PDF/X-1a requirements; a certified preflight (Acrobat or callas pdfToolbox) is still the final word and is not available here. pikepdf 10.0.2 (MPL-2.0) is a new dependency.
- shadows.py: a component that does not touch the feet but touches the subject's outline, lies above the feet, is elongated (variance ratio over 9) and whose axis, extended, reaches the feet (within 0.15 sizes) is taken as a shadow passing behind the subject. Synthetic: hidden shadow 0.00 to 0.45 IoU (the truth includes the part hidden behind the subject, which cannot be seen), a pole above the head not taken, every earlier case unchanged.
- i18n keys8 and locales8: a machine review of 173 Develop panel strings: 104 corrections in 22 languages (Hue and Tint swapped or merged in tr, uk, nb, ko, pt-BR; Focal Range and Focal Distance in Lens Blur translated as focal length in 16 languages, now focus range and distance; Luminance and Saturation inconsistent in cs, ko, fi; Aqua the same as Cyan in tr), plus Ukrainian Develop strings from розробка to обробка (same fault as Russian). Loaded with keys7 in `fixes()`.

---

## v0.40.0 close-out {#v0-40-0}

- pdfx.py now writes PDF/X-1a:2001 (GTS_PDFXVersion PDF/X-1:2001, conformance PDF/X-1a:2001, PDF 1.3, no object streams, CreationDate and ModDate, a document ID). The 2003 variant allows PDF 1.4, but the independent open-source checker (the Ruby `preflight` gem 0.3.0, profile PDFX1A) holds to 1.3 and wanted the dates; printers that take X-1a:2003 take X-1a:2001. Result: IngramSpark, Lulu and KDP exports, interior and cover, pass both formlit's own check and the gem; a plain CMYK export fails the gem as it should (fonts not embedded, no TrimBox). `./formlit preflight FILE...` (setup/preflight) installs the gem into backend/build on first use and runs it; the gem needs a BigDecimal.new shim on Ruby 3 and the matrix gem, both handled in the script. It is still not Acrobat's or callas's certified preflight.
- cmd_style.py `develop.styleCheck` (Photo, Check My Style; MCP check_my_style): leave-one-out over the person's own edited photos, the same prediction as Apply My Style, against the average edit and no edit, so the learned style can be judged on a real catalog by its owner. On the 9 edited photos of the test catalog: exposure 0.78 stops (average edit 0.74, no edit 0.80), other sliders 5.4 points (13.3, 11.4). A public dataset of real expert edits (MIT-Adobe FiveK on Hugging Face) was looked at and not used: its licence allows research use only, not work directed toward a product.
- setup/i18n_review.py (`./formlit i18n export|import LANG FILE.csv`): exports the strings a language actually shows (the catalogs resolved in the window's order: fixes win, templates first match, plain strings last write) with an empty corrected column; import checks that each corrected string is an app string and keeps its placeholders (plural suffix placeholders may be dropped or written as {N:one=...;other=...}), then writes keys9.json and locales9/LANG.json, which load last. Tested on Swedish: two corrections in, one with a missing placeholder refused.

---

## v0.41.0 the learned style calibrates itself {#v0-41-0}

- Check My Style on the test catalog showed the exposure part no better than no edit (0.78 vs 0.80 stops), because brightness matching assumes a photographer who edits to a target brightness. cmd_style.py now has three predictors per control: `knn` (the likeness-weighted values of the nearest edited photos), `match` (knn plus the brightness difference, exposure only) and `average` (the mean of all edits). `calibrate` runs leave-one-out on the person's edits (vectorised: one similarity matrix, `_weights` keeps the k best per row) and switches a control from the default (match for exposure, knn for the rest) only when another predictor's error is at least 15 percent lower, and only with 24 or more edited photos; below that the default stays, because with 9 photos the choice was noise (nested check: 1.02 stops calibrated against 0.78 fixed). Apply My Style uses the calibrated choice and reports it (`methods`); Check My Style reports it and measures the calibrated predictor honestly, choosing it on the other photos for each held-out one (nested leave-one-out), beside the fixed default, the average and no edit.
- Synthetic photographers on the 30 distinct test photos (scratchpad style_eval3.py), nested calibrated / fixed / average / no edit, exposure in stops: A edits to a target brightness per scene 0.20 / 0.20 / 1.36 / 1.34 (match kept); B a fixed exposure per scene regardless of brightness 0.24 / 1.09 / 0.43 / 0.44 (knn chosen); C one look for everything 0.10 / 1.15 / 0.09 / 0.51 (average chosen). Other sliders unchanged or better in each.

---

## v0.42.0 presets times three, preset packs, edge range masks, same-depth remove {#v0-42-0}

- preset_library_1.py, _2.py, _3.py: 678 new built-in presets (301 to 979, 3.25 times), written by three research passes against a spec (scratchpad preset_spec.md): technical and commercial (exposure steps, tone utilities, raw white balance by light source, B&W filters, toning, sharpening by subject and output, noise by sensor and ISO, grain, vignettes, lens fixes, product, food, real estate, architecture, underwater, colour-cast fixes), people (wedding by moment, engagement, portrait by light, six skin-tone families, headshots, newborn and family, boudoir, seniors, fashion and beauty, events, concerts, sports, news and documentary within AP limits, street, pets, adaptive people parts) and places and creative (landscape by condition, snow and fog, seascapes, sunrise and sunset, astro, aurora, wildlife, macro, drone, night city, film looks without brand names, cinematic, adaptive sky and subject). Every group cites at least two sources the pass opened (83 distinct URLs, none from Wikipedia, forums or AI summaries); the notes are in the sidecar's RESEARCH_PRESETS.md and say where values are interpretations rather than published numbers. Absolute white balance appears only in White Balance (Raw). A validator checks every setting path and range against shared/controls.json, unique names against the 301 existing, group sources, and mask keys; all three files pass. The exposure steps were renamed Brighten and Darken because "+1/3" and "-1/3" made the same id.
- presets.py `_unzip`: preset.import takes zip packs (how most Lightroom presets are sold and shared): members with a preset or profile suffix are read into a temp folder (no paths from the archive are used, __MACOSX skipped, 20 MB per member cap), then imported like loose files. `preset.exportGroup` writes a whole group as Lightroom-compatible XMP files in one zip. The upload route and the Develop import picker accept .zip.
- masks.py `edgeRange` (Edge Range in the mask Range menu): edge strength is the Sobel gradient of L after a Gaussian (sigma 0.5 to 2.5 per 1000 px, Fine Detail sets it), normalised by its 99th percentile; the mask is a band on that with a threshold and feather, Invert for flat areas. Use: sharpening, texture or clarity only on edges, noise reduction or smoothing only on flat areas. `edge_strength` is shared for the edge and line work that follows.
- cmd_ai.py Remove `sampleFrom: "sameDepth"` (Sample from Same Depth; MCP sample_same_depth): the Depth Anything map of the view, the median depth of a ring around the hole, and the sample area is everything within 0.06 of it (0.12, then 0.2 when too small), fed through the v0.38.0 sample machinery, so a fill behind a person draws from the wall at that distance, not the floor in front.

---

## v0.43.0 control maps, same-surface remove {#v0-43-0}

- app/ai/control.py and `ai.controlMaps` (View, Show Control Maps...; MCP get_control_maps, which returns the images as image content through a new `__images` result): edges (masks.edge_strength, the same map Edge Range uses), lines (OpenCV's line segment detector, segments at least 4 percent of the long side, drawn over a dimmed photo), depth (Depth Anything V2, viridis, near bright) and subject (U2-Net, tinted). Depth and subject are left out, and listed in `missing`, when their models are not installed. 768 px in about 18 s on the 2-core test machine, most of it the two models. Checked on a portrait: all four maps line up with the photo.
- Remove `sampleFrom: "sameSurface"` (Sample from Same Surface; MCP sample_same_surface): SAM 2.1 tiny with a box five spot sizes wide and up to eight positive points on a ring just outside the hole, so it segments the surface around the object (wall, floor, sky, water); the sample is that segment minus the hole, through the v0.38.0 sample machinery; refused with a clear message when the segment is too small. Ran without error; its fill quality is not yet judged on a real scene (the test image chosen by the script was not the intended stripes image).

---

## v0.44.0 Keep Lines, Edge Snap {#v0-44-0}

- app/ai/lines_fill.py and Remove `keepLines` (Keep Lines beside Sample from; MCP remove_object keep_lines): after the LaMa fill, OpenCV's line segment detector runs on the original crop; a segment is carried only when its end sits just outside the hole, its extension enters the hole, and a collinear partner segment (under 4 degrees, within 2.5 px or 5 percent of the spot) continues on the far side, so lines that belong to the removed object (a diffuser's reed, a lamp's cord) are left out. The cross-line profile is the median of seven samples along the segment (one sample can land on a crossing line), each sample position is weighted by how far it differs from the local background, and the stamp only runs between the near end and the partner, keeping the higher weight where two lines cross.
- Why: the first version stamped from one sample 3 px back and replaced pixels by the larger fade; LSD returns the two sides of a thick line as two edges, so the light half of each edge profile painted diamonds at crossings and a grey ghost beside the diagonal, and its MAE against the true background was worse than plain LaMa (12.1 against 10.5). Measured now on a tiled test with a known background: 9.5 against 10.5; on a real window sill the frame corner stays sharp and the reed is not carried.
- masks.py brush `snap` (Edge Snap beside Auto Mask): the dab buffer's core (at least 0.9 of its peak) and the outside are watershed seeds on the tonemapped crop, so the soft band resolves at the strongest edge; the snapped result is used only near an edge (blurred gradient over 0.01 within the band width, full by 0.04) and the feathered dab stays where the photo is flat. Test: a stroke beside a two-tone edge spills 0.044 past it plain and 0.0 snapped; on a flat photo the two are identical. Snap strokes key the brush memo on exposure like Auto Mask, since both read the image.

---

## v0.45.0 sample windows, depth pick {#v0-45-0}

- cmd_ai.py `_sample_window`: the sample context for Remove was the bounding box of the sample mask, tiled. For a rectangle (Above, Below, Left, Right) that is the rectangle, but Same Surface and Same Depth give irregular masks whose box can cover most of the photo, so a fill on a wall pulled in the bright window beside it (seen on a real photo as window colour smeared onto a sill and a lighter disc on the wall). Now it takes the crop-sized window (or half or a quarter of it) with the most sample coverage, nearest the hole, fills its few non-sample pixels by normalised convolution, and gain-matches the tiled context to the ring kept around the hole (per channel, on sample pixels only).
- Measured on a real wall with an object pasted onto it, truth known: Same Surface's detail error inside the hole 1.37 and Same Depth's 1.14 against 1.46 for the plain fill, which leaves a visible smudge; mean error is higher for both (3.8 and 3.6 against 2.3 on a 0 to 255 scale, a slight tone difference that cannot be seen). Before the fix Same Surface was 4.3 with the visible disc.
- cmd_develop.py `develop.sampleDepth` (id, x, y, bitmap): the median of the mask's depth bitmap in a 7 px square at the point, at the 1024 px plan size, through the same frame transform as sampleColor; refused with a message when the bitmap is missing. The window clicks it on a Depth Range mask.
- Not done, by decision: edge-bounded object masks. SAM's own masks already follow edges, and Refine Edge, Shift Edge and edge points cover the cases where they do not; a watershed pass on top would duplicate those.

## v0.46.3 own template names {#v0-46-3}

- The family IP review's originality check (C5) compared formlit's built-in templates with the other photo library's built-in sets. Exact matches are renamed; every id stays, so saved choices, `template.*` calls by id and `print.*` jobs keep working.
- Print (`output/layout.py PRINT_TEMPLATES`): Gallery Mat, Full Page, One Photo with Keyline, Four Up, Proof Sheet 20 per Page, Proof Sheet 40 per Page, Print Set One 5x7 Two Wallet, Print Set Two 5x7, Print Set Four 4x6, One over Two. Triptych stays (a general art term).
- Filename (`engine/template_library.py FILENAME`, and the fallbacks in the importer and the rename dialog): Name - Sequence, Name - Camera Frame Number, Date - Camera Name.
- Smart collections (`SMART`): the six that matched the other library's default set are Red Label, Top Rated, Taken in the Last 30 Days, Edited in the Last Two Days, No Keywords Yet and Videos. `template.find` matches a name or an id, so a call that used an old name now needs the id (`colored-red`, `five-stars`, `past-month`, `recently-modified`, `without-keywords`, `videos`).
- `template.list`'s description no longer calls the set another product's equivalents.
- Translations: the English keys were renamed in place in keys.json and keys2.json, and each language's new wording went in through `./formlit i18n import` (keys9 and locales9, which win over the older tables).
- Checked and kept: folder, metadata, keyword and shoot templates, the book layouts, and the web gallery settings.
- Not renamed here: "Smart Collection" is also the other library's term for a rule-based collection. It was not on the approved rename list, so it is left for the owner's decision.

## v0.46.4 Intelligent Collection {#v0-46-4}

- The owner chose Intelligent Collection for the rule-based collection. Every label, dialog, undo label, error message, agent tool description, workflow prompt, the README, the wiki, PARITY and the skills now say Intelligent Collection (and Intelligent Published Collection). Kinds, ids and code names keep `smart`: the collection kind `smart`, `template.smart`, `template.smartCollection`, `pub.newSmart`, `lib.colNewSmart`, `openSmartCollection` and the stored rules. Saved catalogs and agent calls are unchanged.
- Translations: 12 English keys renamed in place in keys.json; 14 languages whose wording was the other library's localized term (Smart-Sammlung, collection dynamique, raccolta dinamica, スマートコレクション and the rest) got the new wording through `./formlit i18n import`. The other 11 already said "intelligent" in their own words (colección inteligente, intelligens gyűjtemény, 智能收藏夹 and the rest) and were left as they were.

## v0.46.8 LocalGuard: only this computer's own window and agents reach the engine {#v0-46-8}

- The family stabilization plan's Phase 3a (`FAMILY_DEV_PLAN.md` v0.4.2, formai_dev sidecar; ledger FB-032). The engine answered a request whose Host was a foreign name: `curl -H 'Host: evil.example:8390' http://127.0.0.1:8390/api/health` returned 200. A DNS-rebinding page (a hostile name that resolves to 127.0.0.1) could therefore call every route as if it were the window: the terminal sockets and `terminal.*` commands (which start shells), the Claude Code and chat commands, the agent consent routes, the command route `/api/commands/{id}` with file writes and exports, and `/mcp`. CORS decides whether a page may read a response, not whether a request runs, so it did not help.
- core/local_guard.py `LocalGuard` is a pure ASGI middleware in front of every route and websocket, added right after CORSMiddleware in main.py. It refuses a request whose Host is not 127.0.0.1, localhost or ::1. When an Origin header is present it must be one of `config.cors_origins()` (the dev window on 5390, its preview on 5391, `tauri://localhost`) or exactly the engine's own origin, compared on parsed scheme, host and port, never by prefix, so `http://localhost.evil.com` and `null` fail. The desktop window loads from the engine's own address on a port picked at launch, so its origin is the request's own Host and needs no list entry. Requests with no Origin (the CLI, `setup/mcp_stdio.py`, Claude Code's MCP client) pass once the Host is local. HTTP refusals answer 403 with a JSON detail; websocket refusals close with 4403 before accept. The existing `_local` Origin check in routers/terminal_socket.py stays as it was.
- Checked against the running engine: a foreign Host, `Origin: http://evil.example`, `http://localhost.evil.com` and `null` on `/api/health` answer 403 (4 of 4); no Origin, `http://127.0.0.1:8390`, `http://localhost:5390` and `tauri://localhost` answer 200 (4 of 4). `/mcp` initialize with no Origin answers (serverInfo formlit) and `setup/mcp_stdio.py` initialize answers 0.46.7 through the guard. On `/api/terminal/{sid}`: a foreign Origin and a rebound Host are refused with 403; the own origin, `localhost:5390` and no Origin pass the guard and reach the route (4404, no such session). The built window served by the engine (`FORMLIT_DIST`) in Chromium at 1440 by 900 with 4x CPU and network throttling: layout shift 0 on two shift runs and the throttle run, no page or console error, and no 403 from the window (the 6 in the log are the probes).
- Left for the family standard: a per-launch token on the routes that write files, run processes or answer consent, and a review of GET routes with side effects, which a cross-site page can still trigger without an Origin. `http://tauri.localhost` is not in `cors_origins()` for formlit and was not added.

## v0.46.9 LocalGuard refuses cross-site requests that carry no Origin {#v0-46-9}

- The family agent-stack standard, rule G4 (`AGENT_STACK_STANDARD.md` v0.2.0, owner decision D4, ledger FB-035, formai_dev sidecar; the design of formpdf 0.56.4). The entry above let a request with no Origin through once its Host was local, so a web page could still make the engine answer a GET by pointing an `<img>` or a link at `http://127.0.0.1:<port>/...`: browsers send no Origin on those, and any GET route with a side effect would run.
- Browsers label every request with `Sec-Fetch-Site`, and only a page on another site gets `cross-site`. So `LocalGuard._permitted` now refuses a request with no Origin when that header says `cross-site` (trimmed, case-insensitive). A request that carries an Origin is still decided by the Origin rule alone, and `same-site` is kept on purpose: a dev window on `localhost:5390` loading straight from `localhost:8390` is same-site, and no outside page can be same-site with localhost. The CLI, `setup/mcp_stdio.py` and Claude Code's MCP client send neither header and pass as before.
- Checked against the running engine: no Origin with `cross-site` 403; `same-site`, `same-origin`, `none`, no header at all, and `cross-site` with the allowed dev Origin 200; foreign Host and an `evil.example` Origin still 403. In Chromium, a page served from `http://127.0.0.2:9901` with an `<img>` and a clicked link pointing at `/api/health` got 403 for both, shown in the engine log. The built window served by the engine (`FORMLIT_DIST`) in Chromium at 4x CPU, 150 ms latency and about 1.6 Mbps, two shift runs and one throttle run: layout shift 0, no errors, 0 refusals from the window in 150 requests. `/mcp` initialize with no Origin 200; `setup/mcp_stdio.py` initializes and lists 80 tools.

---

## engine/cmd_demos.py · demo.open, the browser demos as demo catalogs (v0.51.0) {#demo-open}

- `demo.open {id}` (library, develop, share) reads `<dist>/demos/<id>/demo.json` (the built interface, so the desktop sidecar's frontend_dist works; `frontend/public/demos` in a checkout without a build), copies the photos into a new folder `Formlit/Demos/formlit Demo <Name>[ n]` (never an existing one), switches to a new catalog there without publishing, imports, and applies the demo with the engine's own command functions: collection.create, photo.rate, flag, label, setKeywords, setMeta (title, caption), photo.setGps, location.save, develop.update once per history step with the demo's label, and the share demo's book (cover plus book.autoLayout pages), slideshow (music copied beside the catalog, its path made absolute), print and web collections. Selection bitmaps go to the demo catalog's own Masks/<photo id>/<key>.png, where masks.load_bitmap reads them. Undo and redo are cleared so the first Undo is not the demo's setup. Only then is `catalog.changed` published.
- On any failure it switches back to the catalog that was open and removes the half-made folder.
- `_switch_catalog(path, publish=True)`: the flag is the only change, so Open Catalog and New Catalog behave as before.
- Agents reach it through run_command (not in BLOCKED: it changes no person's data, only which catalog is open, and the person's catalog stays in the recent list). Measured here: library 11.1 s (25 photos, 4 collections), develop 8.5 s (9 photos, 7 with masks), share 18.1 s (19 photos, 4 output collections).

## v0.51.2 review fixes {#v0-51-2}

### app/engine/cmd_library.py · delete, _trash
- refers-to: app/engine/cmd_library.py :: delete, _trash
- kind: fix
- logged: v0.51.2 · 2026-11-10

Delete from Disk removed the photos from the catalog (rows, history, snapshots, keywords, faces, with no undo) before it moved any file, and `send2trash` is in no requirements file, so the fallback always ran: `Path.replace` into `~/.Trash` or `~/.local/share/Trash/files`. For a photo on another volume (a card, an external drive, D: on Windows) the rename raised EXDEV, the request ended in a 500, the file stayed on disk and the photo with all its edits was gone from the catalog; the rest of the batch was neither moved nor reported. Now each file is moved first and only the photos whose file moved (or whose file was already missing, or virtual copies) are removed from the catalog; a photo whose move fails stays in the catalog untouched and the command ends with an error naming up to three of them. The fallback uses `shutil.move`, which copies across drives and removes the source only after the copy. A sidecar that cannot be moved after its photo moved does not stop the removal. `send2trash` was not added (owner decision): without it, files still go to the hidden folder above, not to the Recycle Bin or a Trash the system can put back. Checked: `py_compile`; the engine tests were not run (they import cv2, which is not installed here).

### app/output/encode.py · _tiff; app/ai/dng.py · write tags
- refers-to: app/output/encode.py :: _tiff; app/ai/dng.py :: the 42036 and 50827 tags
- kind: fix
- logged: v0.51.2 · 2026-11-10

tifffile refuses a str in an ASCII tag unless it is 7-bit ("TIFF strings must be 7-bit ASCII"), and `_tiff` passed the copyright (33432), artist (315) and caption (ImageDescription) straight in. A copyright of "© 2026 Ann", a creator "Zoë" or an accented caption made every TIFF export fail: the TIFF presets, Edit In (TIFF by default) and HDR TIFF. Each of the three is now written only when it is ASCII; otherwise it is left out of the TIFF tags, and the XMP packet in tag 700 still carries it in UTF-8. The DNG writer gets the same guard on the lens (42036) and the original file name (50827). Checked with tifffile 2026.11.8 in a scratch venv: the three values with ©, ë and é raised before, `_tiff` now writes the file, and ASCII values still land in their tags.

### app/routers/mcp.py · BLOCKED, PERSON_PREFS, _run_command
- refers-to: app/routers/mcp.py :: BLOCKED, PERSON_PREFS, _run_command
- kind: fix
- logged: v0.51.2 · 2026-11-10

`run_command` refused `agents.respond`, `catalog.open` and `catalog.create`, but an agent (Claude Code in the dock is let through while consent is "ask") could call `prefs.set` with `{"outsideAgents": "allowed"}` and switch the consent gate off for every outside agent, or set `claudeBin`, `claudeFirstMessage`, `claudeFolder` or `editors`, which name programs and input formlit later runs; and `demo.open` switched the open catalog, which Preferences promises stays with the person. `demo.open` is now in `BLOCKED` (so it follows `catalog.open`, including `FORMLIT_MCP_ALLOW_DELETE`), and `prefs.set` through `run_command` is refused whenever its values hold one of `PERSON_PREFS`, checked after `_params` so the forgiving top-level form is caught too; every other preference still goes through. This supersedes "not in BLOCKED" in the demo.open entry above. The window and the extension host are unchanged. Checked in a scratch venv with cv2 and numba stubbed: the three calls from the review are refused with 403 messages.

### app/services/decode.py · TIFF_ORIENT, _tiff16_linear, dimensions
- refers-to: app/services/decode.py :: TIFF_ORIENT, _tiff16_linear, dimensions
- kind: fix
- logged: v0.51.2 · 2026-11-10

TIFF orientation was handled three ways. tifffile does not apply the Orientation tag (274), so 16-bit, float and wide-gamut TIFFs with Orientation 5 to 8 rendered sideways in Develop and export while their thumbnails (Pillow) were upright. Pillow 12 orients a TIFF itself when it opens it (its size is already swapped, `TiffImageFile._setup`) yet `getexif()` still reports the tag, so `dimensions()` swapped a size that was already swapped and the catalog stored landscape width and height for a portrait TIFF. And a planar TIFF (PlanarConfiguration 2) came back from tifffile as (samples, height, width) and was read as a three-pixel-tall image. Now `_tiff16_linear` moves the sample axis last for planar pages and applies the tag with `TIFF_ORIENT`, the same eight cases as `ImageOps.exif_transpose`; `dimensions()` swaps only when Pillow's size still equals the stored ImageWidth and ImageLength, so it is right whether or not the installed Pillow orients TIFFs on open, and JPEG and the rest are unchanged. Checked in a scratch venv (Pillow 12.3.0, tifffile 2026.11.8, cv2 stubbed): `TIFF_ORIENT` equals `exif_transpose` pixel for pixel for orientations 2 to 8; for a stored 60 by 40 TIFF with Orientation 6 `dimensions()` and the tifffile path both give 40 by 60 and the 16-bit pixels equal Pillow's oriented 8-bit ones; a planar 16-bit TIFF decodes as 60 by 40; an unoriented TIFF is unchanged.

### app/engine/cmd_library.py · rename_photos, photo_move
- refers-to: app/engine/cmd_library.py :: rename_photos, photo_move
- kind: fix
- logged: v0.51.2 · 2026-11-10

Rename Photos and Move Photos renamed or moved files inside `with c.change(...)`. When one file in the batch raised (open in another program on Windows, read-only, a full or unplugged destination), the exception rolled the database back while the files before it had already been renamed or moved, so those photos pointed at names that no longer existed and showed as missing (and Move is not undoable). Each file operation now catches `OSError`: that photo is skipped and keeps its catalog entry, the others are committed, and after the commit the command ends with an error saying how many went through and naming up to three that did not. A sidecar that cannot follow its photo puts the photo back first, so a photo and its sidecar never part. Left as it was: `shutil.move` across drives can leave a partial copy in the destination if the copy itself fails, and a copy whose source cannot be removed leaves both files. Checked in a scratch venv with cv2 and numba stubbed, through the booted app: a rename of three photos with the second rename forced to fail renames the first and third on disk and in the catalog and leaves the second as it was; the same for a move; Delete from Disk with the second move to the Trash forced to fail removes the first and third and keeps the second in the catalog and on disk.

### app/output/export.py · run; app/engine/cmd_output.py · export_run job
- refers-to: app/output/export.py :: run (sources); app/engine/cmd_output.py :: export_run, job
- kind: fix
- logged: v0.51.2 · 2026-11-10

With Add to Catalog and Stack, the job stacked `zip(res["imported"], pids)`: imported ids and source ids by position. `paths` holds only the files written, and the importer can skip some of those too, so after one skipped, failed or already-catalogued export every later export was stacked with the wrong original. `export.run` now returns `sources`, the source id of each written path in the same order, and the job looks each imported photo's path up (`photo_path`, resolved on both sides since the importer stores resolved paths) to find its own source; an import with no match is not stacked. Checked in a scratch venv with cv2 and numba stubbed and `export.run` replaced by a fake that skips the second of three photos: the first and third exports are each stacked with their own original and the second original stays unstacked.

### app/output/export.py · export_one (video)
- refers-to: app/output/export.py :: export_one, the video branch; _video
- kind: fix
- logged: v0.51.2 · 2026-11-10

`export_one` checked for a name collision with the source's extension (clip.mov) while `_video` writes `.mp4` with `ffmpeg -y` for every format other than original, so exporting clip.mp4 and clip.mov together overwrote the first export, and "skip" never skipped a re-export. The video branch now picks the extension `_video` will write (`.mp4` when ffmpeg is on PATH and the format is not original, the source's otherwise, the same rule `_video` follows) before `place()`, so the collision check and the written file agree; `_video` is unchanged, and its `with_suffix` keeps the placed name. Checked in a scratch venv with `_video` faked to write `dest.with_suffix(".mp4")`: clip.mp4 and clip.mov exported together give clip.mp4 and clip-1.mp4, and a second run with "skip" writes nothing.

### app/engine/cmd_sessions.py · _session_rows
- refers-to: app/engine/cmd_sessions.py :: _session_rows
- kind: fix
- logged: v0.51.2 · 2026-11-10

`_session_rows` built its folder pattern by hand as `<root>/%`. Folder paths are stored with backslashes on Windows, so no photo matched there: session.save wrote no `.formlit/settings/*.json` and session.open restored nothing. The pattern was also unescaped, so a session `Shoot_1` also took the photos of `ShootX1` on every system. It now uses `query.like_under` with `ESCAPE '^'`, as the folder commands do. Checked in a scratch venv: with the Windows separator the pattern matches `C:\S\Shoot_1\Capture` and not `C:\S\ShootX1\Capture`; on Linux, through the booted app, a session root `Shoot_1` returns only its own Capture folder with a `ShootX1` beside it. Not run on Windows.

### app/engine/cmd_sessions.py · _settings_file
- refers-to: app/engine/cmd_sessions.py :: _settings_file, save, _restore, _move
- kind: fix
- logged: v0.64.2 · 2026-12-25

The catalog stores resolved folders, and `_session_rows` resolves the session's folder to match them, but `_settings_file` measured the photo's path against the folder as it was typed. For a session reached through a link (a linked Work folder, `/tmp` on a Mac, a mapped drive on Windows) that raised ValueError for every photo, which `save` and `_restore` pass over: nothing was written and nothing came back. Both sides are resolved now; the settings still go to the folder as the person named it.

### setup/agents.py · install_codex
- refers-to: setup/agents.py :: install_codex (the `[mcp_servers.formlit]` block)
- kind: fix
- logged: v0.51.2 · 2026-11-10

Setup scripts have no log of their own; their entries live here. `formlit.bat agents install` wrote `command = "C:\Users\...\formlit.bat"` into Codex's config.toml as a TOML basic string, where backslashes are escapes: `\U` followed by non-hex made the whole file unreadable, so Codex lost every MCP server and setting, not only formlit's. The path is now written with `json.dumps`, whose escaping is valid TOML (and turns non-ASCII into `\u` escapes, also valid). An existing block written the old way no longer equals the new one, so the next install replaces it. Checked with Python's tomllib: a block for `C:\Users\Zoë\formlit\formlit.bat` parses back to the same path; the old form fails with "Invalid hex value". Not run on Windows.

### app/services/catalog_io.py · import_catalog (copy mode)
- refers-to: app/services/catalog_io.py :: import_catalog, new_place
- kind: fix
- logged: v0.51.2 · 2026-11-10

Import from Another Catalog in copy mode copied each master's file and pointed it at the destination, but a virtual copy is a row with its own folder and file name, and the copy step ran only for masters, so every virtual copy kept the source catalog's folder (a card, a colleague's drive) and showed "The original is missing" once that was gone, while its master was fine. Masters come first (`ORDER BY p.master_id IS NOT NULL`), so `new_place` remembers each master's folder and file name after the copy and a virtual copy takes its master's. Add mode is unchanged. Checked in a scratch venv with cv2 and numba stubbed, through the booted app: a photo and its virtual copy, saved to another catalog file and imported back with mode copy, both point at the destination folder.

### app/services/catalog_io.py · _landing, import_catalog, export_catalog
- refers-to: app/services/catalog_io.py :: _copy_file, _landing, import_catalog (landed, taken, used, new_place), export_catalog (neg_dirs)
- kind: fix
- logged: v0.64.2 · 2026-12-25

Copy mode puts every source folder with the same last name (`100CANON` on two cards) into one destination folder. A name that was already there was taken for the same file: the second photo's file was never copied, and its row was laid over the first photo's settings. `_landing` finds each file its own name. A name counts as this photo's own only when nothing else in this run took it (`taken`) and it holds the same photo: the catalog's `content_hash` when a photo stands there, because saving metadata changes the file but not that hash, and a full comparison of the two files when it is only a file on disk (an import that broke off). So importing the same catalog again still finds its photos, also the renumbered ones. A photo whose file is gone from the disk keeps its name too, or a new file would slip under its settings. `used` keeps two rows of the other catalog that share one file (copies left after their master was removed) from landing on one photo, in add mode as well. Export as Catalog never copies originals into a folder that is already there, which could hold other files of the same names.

### app/services/catalog_io.py · _same_copies, importedCopies
- refers-to: app/services/catalog_io.py :: _same_copies, _copy_missing, _copy_tree (keep), import_catalog (brought, renewed)
- kind: fix
- logged: v0.64.2 · 2026-12-25

Only masters were matched against the open catalog, so every further import of the same catalog added all its virtual copies again. A copy is now found under its master by name. The name alone is not enough: "Copy 1" is what every catalog calls its first copy, and Replace would write the other person's settings over a copy made here. So the catalog's meta keeps `importedCopies`, the ids of the copies an import brought with their import time (an id can be used again after a delete, the time then differs), and only those take the other catalog's changes. A copy without that mark counts as the same when its settings, metadata and marks are equal, which also covers copies brought in by an earlier version. Where two copies have one name, the one with equal settings comes first, then the one at the same place in the stack. A photo that takes new settings also gets the mask bitmaps it lacks; the ones it has are never replaced.

### app/services/catalog_io.py · _own_fills
- refers-to: app/services/catalog_io.py :: _own_fills, export_catalog, import_catalog (homes); app/develop/retouch.py :: _patch
- kind: fix
- logged: v0.64.2 · 2026-12-25

A fill made by Remove is named in the settings with the number of the photo it was made for (`12/remove-...`), unlike a mask bitmap, which is looked up under the photo that uses it. Export as Catalog and Import from Another Catalog gave the photo a new number and copied the files there, but the settings, history steps and snapshots kept the old one, so the removed object came back. `_own_fills` gives each photo the fills its settings name in its own folder and writes the new number; a virtual copy gets files of its own, so nothing hangs on its master coming along. `homes` finds the fills of a catalog an earlier version exported, where the files lie under the new number and the settings still say the old one.

### app/services/importer.py · import_files start_seq; tether.py · Session._arrived; watch.py · _tick
- refers-to: app/services/importer.py :: import_files (start_seq); app/services/tether.py :: Session._arrived; app/services/watch.py :: _seq, _tick
- kind: fix
- logged: v0.51.2 · 2026-11-10

`{seq}` in a rename template counted from 1 inside one `import_files` call, and tethering imports each shot in its own call (auto import each tick's files), so every shot was number 1 and names came out Shoot-0001, Shoot-0001-1, Shoot-0001-2. `import_files` takes `start_seq` (default 1, so every other caller is unchanged); tethering passes the number of shots already in the session plus one, and auto import keeps a running count per watched folder in `_seq`. The auto-import count lives as long as the engine: after a restart it starts at 1 again, and `rename.unique` keeps the names apart as before. Checked in a scratch venv with cv2 and numba stubbed, through the booted app: two tether-style single-file imports with `{seq:4}` give 0001 and 0002, and two auto-import ticks with `W{seq:3}` give W001 and W002.

### app/services/importer.py · walk report, scan budget · app/engine/cmd_library.py · scan everything, folder_sync
- refers-to: app/services/importer.py :: walk, scan, import_files; app/services/cameras/transfer.py :: scan; app/engine/cmd_library.py :: scan, folder_sync; frontend/src/modules/library/importer.ts :: ImportDialog.scan
- kind: fix
- logged: v0.64.2 · 2026-12-25

`library.scan` stops at 5000 files or after six seconds, so browsing a whole drive stays quick, but it said `truncated` only for the first reason, and the window, which imports exactly the files it was given, never looked. `walk` now notes in `report` that it stopped, checks the time per file and not only per folder, and no longer calls a folder with exactly `limit` files cut. `everything` lists without a limit or a time budget for the dialog's List All. Synchronize Folder used the same six seconds and then imported what it had found; it now lists everything, and so does an import of a folder (it stopped at 200,000 files).

### app/engine/cmd_library.py · _eject
- refers-to: app/engine/cmd_library.py :: _eject
- kind: fix
- logged: v0.51.2 · 2026-11-10

`_eject` walks up to the mount point and refused when that was a filesystem root, to keep `/` from being ejected. On Windows every card is a drive root (the walk from `E:\DCIM\100CANON` stops at `E:\`), so the guard always matched and eject after import never ran. The root guard now applies off Windows only; on Windows it refuses the system drive (`SystemDrive`, `C:` when unset) and lets the Shell's Eject verb handle any other drive. Checked with `PureWindowsPath`: `E:\` passes, `C:\` and `c:\` are refused. Not run on Windows.

### app/output/web.py · _mkdirs
- refers-to: app/output/web.py :: _mkdirs (used by send_files and upload)
- kind: fix
- logged: v0.51.2 · 2026-11-10

`_mkdirs` always built absolute folder names (`/public_html`, `/public_html/gallery`), so for a relative remote folder on a server whose login folder is not `/` (most shared hosts) it tried to make folders at the server root, which was refused and ignored, and the following `STOR public_html/gallery/x.jpg` failed with 553 because the relative folder never existed. A relative path now builds relative names, the rule `_sftp_send` already used; an absolute path is unchanged. Checked by replaying the loop: `public_html/gallery` makes `public_html` then `public_html/gallery`, and `/srv/a/b` makes `/srv`, `/srv/a`, `/srv/a/b`. Not run against an FTP server.

### app/engine/cmd_chat.py · _argv; app/engine/claude_code.py · argv
- refers-to: app/engine/cmd_chat.py :: _argv; app/engine/claude_code.py :: argv
- kind: fix
- logged: v0.51.2 · 2026-11-10

The chat message (`claude -p <text> ...`; `-p` is a flag, the text is the positional prompt) and the dock's first message were passed as bare arguments, so a message starting with a dash (a pasted list, "- brighten 3 and 5") was read by the CLI's option parser as an unknown option and the turn ended in an error. Both now end the argument list with `--` and the text after it, which ends option parsing; every option, `--resume` included, stays before it. On macOS and Linux the list still goes through `shlex.join` into the login shell, so `--` and the text are quoted as before. The reviewer marked this likely; the cause is plain from the argument lists. Not run: a real `claude` turn (it would call the service).

### app/routers/mcp.py · status
- refers-to: app/routers/mcp.py :: status (`/api/mcp/status`)
- kind: fix
- logged: v0.51.2 · 2026-11-10

The status route named `config.BACKEND_PORT` (8390) as the MCP endpoint, but the desktop sidecar moves to a free port when 8390 is taken and writes it to `FORMLIT_PORT`, and development honours `FORMLIT_PORT` too, so Preferences could show an endpoint that was not formlit. It now uses `config.engine_url()`, which reads the port the engine runs on. Checked in a scratch venv with cv2 and numba stubbed: with `FORMLIT_PORT=8391` the route answers `http://127.0.0.1:8391/mcp`.

### setup/clean.bat · --all
- refers-to: setup/clean.bat :: the `--all` line
- kind: fix
- logged: v0.51.2 · 2026-11-10

`if exist A rmdir A & if exist B rmdir B` inside the `--all` block: in cmd an IF takes everything after its condition on the line, `&` included, as its command, so the venv was removed only when `frontend\node_modules` existed, and `formlit.bat clean --all` after node_modules was gone left `backend\venv` while printing "clean". Each IF is now in its own parentheses, which ends its command at the closing parenthesis, on the same single line, so the file keeps its CRLF endings (checked with `file` and `git ls-files --eol` before and after). Reasoned from cmd's parsing rules; not run on Windows.

### setup/i18n_review.py · PLAIN
- refers-to: setup/i18n_review.py :: PLAIN
- kind: fix
- logged: v0.51.2 · 2026-11-10

`./formlit i18n` lists the key tables it exports and imports in `PLAIN`, and it stopped at keys15.json while the window (frontend/src/i18n/index.ts) also loads keys16.json, the 0.51.0 demo strings. Those 14 strings were missing from every export, and a correction to one was skipped as "not an app string". keys16.json is now in the list; it has the same shape as keys15 (a list of English strings, with `locales16/<lang>.json` keyed by index). Checked: `export de` writes 4752 strings and the CSV holds "Each demo opens as a new demo catalog". Not run: an import (it would rewrite the locale files).

## v0.51.3 QA fixes {#v0-51-3}

### app/engine/cmd_library.py · _trash
- refers-to: app/engine/cmd_library.py :: _trash
- kind: fix
- logged: v0.51.3 · 2026-11-11

The 0.51.2 fallback used `shutil.move`, which on EXDEV copies the file into the Trash folder and then unlinks the source. When the unlink failed (a read-only card, a file held open on Windows) the copy stayed in the Trash and the photo stayed in the catalog, so each retry of Delete from Disk left one more copy (`IMG_0001.jpg`, `IMG_0001-1.jpg`, ...). Now the move is all or nothing: `os.rename` first; only on EXDEV `shutil.copy2` then `os.unlink`, and when either fails the copy is removed before the error goes back. Any other rename error is raised as it is, with nothing copied. Tests: `tests/test_trash_and_thumbs.py` (the failing cross-drive move leaves the Trash empty after two tries; a cross-drive move and a same-drive move still move the file).

### app/engine/cmd_library.py · _trash, the original gone after its copy
- refers-to: app/engine/cmd_library.py :: _trash
- kind: fix
- logged: v0.51.3 · 2026-11-11

The entry above removed the Trash copy on any failure of `copy2` or `unlink`, FileNotFoundError included. When the original vanished between the copy and the unlink (another program deleted it, the card was pulled), that removed the only copy left. The copy and the unlink now fail separately: a failed `copy2` still removes its partial copy; an unlink that raises FileNotFoundError counts as the move done and keeps the copy; any other unlink error removes the copy only while the original still exists, then raises. Tests: `tests/test_trash_and_thumbs.py::test_a_photo_that_vanishes_after_its_copy_keeps_the_copy_in_the_trash` and `::test_a_failed_unlink_after_the_original_vanished_keeps_the_copy` (both failed on the code above: the Trash was empty and the first raised FileNotFoundError).

### app/engine/cmd_library.py · _remove, delete, one owner for a file
- refers-to: app/engine/cmd_library.py :: _remove, delete; frontend/src/modules/shared/actions.ts :: removePhotos
- kind: fix
- logged: v0.64.2 · 2026-12-25

A photo without `master_id` owns its file, and removing a master used to clear `master_id` on every virtual copy that stayed, so each of them owned it: Delete from Disk on one trashed the file the others still used. The first copy in the stack is now the master and the others point at it. `delete` also leaves a file alone while any photo that stays uses it (`staying`, one query for the whole selection), which covers catalogs that already hold several owners and a master deleted without its copies; the photo leaves the catalog, `kept` names the file and the window says so. The file goes to the trash with the last photo that uses it.

### app/services/previews.py · _newest, best_thumb, best_preview; app/routers/photos.py · thumb
- refers-to: app/services/previews.py :: _newest, best_thumb, best_preview; app/routers/photos.py :: thumb
- kind: fix
- logged: v0.51.3 · 2026-11-11

`best_thumb` and `best_preview` sorted the cached `{pid}-*-t.jpg` (or `-p.jpg`) files by `stat().st_mtime`; a file removed between the glob and the stat (a new render replacing an older revision, `previews.clear`) raised FileNotFoundError, so `/thumb` answered 500 and `/preview` 404 although an image was available. `_newest` skips files that vanish and returns the newest of the rest, and the `/thumb` route retries `best_thumb` on FileNotFoundError like `/preview` does, then answers 404 if nothing is left. Tests: `tests/test_trash_and_thumbs.py::test_a_cached_image_removed_before_its_read_does_not_fail_the_request` (thumb and preview).

### setup/lib.sh · fl_python_arch, fl_apple_silicon, fl_python_ok, fl_python
- refers-to: setup/lib.sh :: fl_python_arch, fl_apple_silicon, fl_python_ok, fl_python
- kind: fix
- logged: v0.51.3 · 2026-11-11

`fl_python_ok` capped Python at 3.13 by the shell's `uname -m`, not by the interpreter. On Apple silicon an x86_64 Python (uv's build can come first on PATH) passed as 3.14 and the install failed on rawpy, which has no x86_64 macOS wheel for 3.14; a Rosetta shell capped a native arm64 Python at 3.13. Now the cap follows the interpreter's own `platform.machine()` (3.13 for an x86_64 Python on a Mac), and on Apple silicon (`uname -m` arm64, or `sysctl -n hw.optional.arm64` 1 under Rosetta) `fl_python` takes a native arm64 Python first and an x86_64 one only when no native one is supported. Tests: `tests/test_setup_python_pick.py` (the fake Pythons report their own `platform.machine()`; four new cases).

## Review gaps (unreleased, after v0.51.3) {#review-gaps}

Four gaps found while preparing a press review (Windows, Canon R5 CR3 files). The version is not bumped; the frontend log has the window half of each.

### app/develop/finish.py · sharpen_overlay, SHARP_VIEWS; app/develop/render.py · render, render_region
- refers-to: app/develop/finish.py :: sharpen_overlay, SHARP_VIEWS, SHARP_VIEW_GAIN, LUMA_709; app/develop/render.py :: render, render_region (overlay.sharpen)
- kind: feature
- logged: unreleased · 2026-11-17

A render's `overlay` takes `sharpen`: `mask`, `amount`, `radius` or `detail`, the four Sharpening sliders. The view is drawn after the finish and the other overlays, from the same planes the finish used, so the numba kernel and the numpy reference need no change and still agree. `mask` is the edge mask exactly as `pixels` applies it (`_smooth(0.5 thr, 1.5 thr, edge * scale)` with `thr = SHARP_MASK[0] + SHARP_MASK[1] * masking^2`), white where sharpening lands; Masking 0 is all white because nothing is held back. `amount` is the finished, sharpened image as Rec. 709 luma of the encoded values, so colour does not distract from the halo. `radius` shows the raw detail band at the slider's sigma and `detail` the same band after the core suppression and clamp, both as mid grey plus `SHARP_VIEW_GAIN` (4) times the signal: 0.5 is untouched, brighter and darker are the halos. Radius under the kernel's 0.12 sigma floor is drawn at the floor so the view never blanks. The scale (`ppl / full long side`, at most 4) is computed as `prepare` does, so a region render at 1:1 matches the fit view. An unknown mode leaves the render alone. Tests: `tests/test_review_gaps.py` (mask white on edges and dark on a flat area, Masking 0 all white, amount equal to the luma of the normal render, radius and detail mid grey away from edges, unknown mode unchanged, the render route answering a grey JPEG); each failed before, when `sharpen` was ignored.

### app/routers/commands.py · _missing, _run
- refers-to: app/routers/commands.py :: _missing, _run
- kind: feature
- logged: unreleased · 2026-11-17

A command that fails because an AI model is not installed now answers 409 with `missingModel: {model, name, sizeMB, license}` beside the error text, so the window can offer the download (the same `ai.download` and SHA-256 pins as Preferences) and run the action again. It reads `ModelMissing` from the exception or its `__cause__`: `cmd_ai._need` wraps it in a CommandError `from exc`, and the commands that call `models.require` directly raised it bare and answered 500; those now answer 409 too. The error text is unchanged, so agents over MCP still get the `ai.download` hint. Tests: `tests/test_review_gaps.py` (subject, sky and object masks name their model and size; another command error carries no `missingModel`).

### removed: develop.lensProfileInfo askDownload, the askLensProfiles preference, lensdb.DOWNLOAD_MB
- refers-to: app/engine/cmd_develop.py :: lens_profile_info; app/core/prefs.py :: DEFAULTS; app/services/lensdb.py
- kind: removed-code
- logged: unreleased · 2026-11-17

The first pass of this branch answered `askDownload` (a raw, no embedded profile, no Lensfun data, the `askLensProfiles` preference on) with `downloadMB` 3 (the lensfun master tarball measured 2,938,584 bytes), and the window showed a once-per-session prompt from it. The camera-import branch merged here bundles the Lensfun database in `shared/lensfun`, so `database` is always true and the prompt could never fire; all three are gone and nothing else used them. The window's Update Lens Profiles action replaces it, on the existing `lens.database` download and the `databaseSource` the merged branch added. Tests: `tests/test_review_gaps.py::test_lens_profile_info_names_the_database_in_use` (bundled, with the snapshot date, and no `askDownload`) and `::test_the_lens_prompt_preference_is_gone`.

### app/routers/files.py · _roots, camera roots
- refers-to: app/routers/files.py :: _roots (the cameras.roots() entries)
- kind: feature
- logged: unreleased · 2026-11-17

The merged camera roots carry `removable: false` and `card: true`. Not removable, because Eject after import walks a filesystem path to its mount point and a `camera://` path (or a gvfs MTP mount) has none; the camera is let go by unplugging it. A card, because a connected camera is the same "photos to import now" signal as a memory card, so the Import dialog opens on it (a drive or volume card comes first, being listed first). Test: `tests/test_camera_import.py::test_a_connected_camera_is_a_source_beside_the_drives` (the flags added to the expected root).

### app/ai/models.py · CHOICES, best, usable, require, subjectHq, objectsHq, cpuOnly; app/ai/nets.py · birefnet, subject, _sam; app/routers/commands.py · _missing choices
- refers-to: app/ai/models.py :: MODELS (subjectHq, objectsHq), BIREFNET_FILE, SAM_BASE, CHOICES, FAMILY, SAM_DIRS, ModelMissing, best, usable, require, _role, catalogue, session (cpuOnly); app/ai/nets.py :: birefnet, subject, _sam, sam_box, sam_prompts, u2net; app/engine/cmd_ai.py :: _people, ai_mask, compute_shape, control_maps, the Remove detect paths; app/routers/commands.py :: _missing
- kind: feature
- logged: unreleased · 2026-11-17

Subject and Background now prefer BiRefNet and Objects prefer SAM 2.1 base plus; U2-Net and SAM 2.1 tiny stay as the small and fast choice. `CHOICES` lists each family recommended first; `best` returns the first installed, `usable` says whether any is, and `require(family)` returns the one to use or raises `ModelMissing` for the recommended one with `choices` (the router passes them on as `missingModel.choices`). `ready` stays strict per model, so downloads, the catalogue and Preferences are unchanged; `u2net` and `birefnet` check their own file, so neither ever opens the other's. `catalogue` adds `for` and `recommended`. The SAM sessions are keyed per model (`sam-enc-objectsHq`), so switching after an install opens the new files.

Choice of weights. BiRefNet: the author's own ONNX exports on the GitHub release v1 (ZhengPeng7/BiRefNet, MIT, Copyright (c) 2024 ZhengPeng); there is no SHA-256 published, so the pin is the hash of the file downloaded on 2026-11-17, and its MD5 matches rembg's independent pin for the same file (4fab47ad... for the Swin-T export, 7a35a014... for the full one). SAM 2.1 base plus: Meta publishes no ONNX, so this is the onnx-community export at revision bab18593, the same exporter and layout as the tiny model already pinned; every SHA-256 matches the Hub's LFS record. Licences: Meta's SAM 2 is Apache-2.0; the onnx-community repository carries no licence tag of its own (the tiny one has the same gap).

Measured on this Mac (Apple silicon, 18 GB, onnxruntime 1.30, CPU provider), `nets.subject` and `nets.sam_box` on the demo photo autumn-03-red-maple scaled to 8192 x 5464 (45 MP), second run: U2-Net 1.3 s with CoreML, 2.7 s on CPU, peak 1.0 GB; BiRefNet Swin-T 8.5 s, peak 5.9 GB; BiRefNet full (Swin-L, 973 MB) 13.3 s, peak 6.8 GB; SAM 2.1 tiny 1.2 s, peak 2.6 GB; SAM 2.1 base plus 2.7 s, peak 3.8 GB. On the 1024 px view the masks use, about 1 s less each. The full BiRefNet is 4.3 times the download for a mask that looked no better on the test photo, so the Swin-T export ("lite") is the one pinned. Its trunk and branches come out crisp where U2-Net gave a soft blob.

`cpuOnly` on subjectHq: with the CoreML provider first, the first BiRefNet session kept Apple's ANECompilerService busy for over 20 minutes without finishing, and CoreML with CPUAndGPU refused the graph (a dilated Conv in the ASPP block has no pad parameter in ML Program). The session now opens with the CPU provider only. SAM base plus is `cpuOnly` too (`session` takes the model id, since its sessions are keyed `sam-enc-objectsHq`): its CoreML behaviour could not be measured here because the compiler service was still busy with the abandoned BiRefNet compile, and a first Objects mask that might sit compiling for minutes is worse than a measured 2.7 s on the CPU. The small models keep the default providers, so the numbers above are CPU numbers for the two recommended models. End to end through the engine: Install from the window downloaded the BiRefNet file from the GitHub release, passed its SHA-256 and reported ready; the first Subject mask after that took 9.2 s including the session load. That single-stream release download ran at about 100 KB/s here (about 38 minutes for 224 MB) while Hugging Face files came at full speed. Test: `tests/test_selection_models.py` (pins and licences, the best installed model for each mix, the error naming both choices, a model outside the choices, catalogue roles, BiRefNet on the CPU provider only, BiRefNet and U2-Net and both SAMs on a fixture image with the ONNX session mocked: mask shape equals the image, float32, inside 0 to 1, the fallback opens only the small model's files, the command runs on the small model).

### app/routers/files.py · _drive, _drive_type, _volume, _has_dcim
- refers-to: app/routers/files.py :: _roots, _drive, _drive_type, _volume, _has_dcim, DRIVE_REMOVABLE, DRIVE_FIXED
- kind: fix
- logged: unreleased · 2026-11-17

`/api/files/roots` gives every drive and volume `removable` and `card`. The window counted only kind `volume` as removable, so on Windows (kind `drive`) Eject after import never showed. On Windows `_drive_type` calls kernel32 `GetDriveTypeW` through ctypes (no new dependency): DRIVE_REMOVABLE (2) is removable. Many CFexpress and fast SD readers report DRIVE_FIXED (3), so a fixed drive that is not the system drive (`SystemDrive`, C: when unset) and has a DCIM folder at its root is a `card`: the Import dialog opens on it. Since the review fix it is not `removable`, so no Eject is offered for a drive Windows calls fixed (an internal second disk with a DCIM folder would otherwise have offered one); network (4), optical (5) and unknown drives are neither. psutil was not added: its `disk_partitions` opts come from the same GetDriveType call, so it would add a dependency and a NOTICE row for nothing. Off Windows a volume under /Volumes, /media, /mnt or /run/media stays removable as before, except one that resolves to `/` (the boot volume's link in /Volumes); `card` is a DCIM folder at its root. `_eject` is unchanged (0.51.2 already refuses the system drive and ejects others through the Shell's Eject verb). Tests: `tests/test_review_gaps.py` (seven drive cases with GetDriveTypeW stubbed, SystemDrive from the environment, `_drive_type` answering 0 off Windows, a card and a plain volume, the boot volume link, the route carrying the flag). Not run on Windows.

## Unreleased: import from a camera, bundled lens profiles, DCP checks {#camera-import-profiles}

### app/services/cameras · Device, devices, path_for, parse, listing, walk, roots, gvfs_mounts
- refers-to: app/services/cameras/__init__.py
- kind: feature
- logged: unreleased · 2026-11-17

A camera on USB in PTP or MTP mode has no drive letter on Windows and no mount point on macOS, so the importer could only see a card in a reader. A camera is now an import source reached through one small interface (`Device`: `list_dir`, `fetch`, `delete`, `thumbnail`) with one provider per platform: WPD through the Windows Shell on Windows, gphoto2 on macOS and Linux. A camera's files have virtual paths, `camera://<id>/<folder>/<name>`, that `/api/files/roots`, `/api/files/list`, `/api/files/thumb`, `library.scan` and `library.import` accept beside ordinary paths, so the window's Import dialog, the CLI and agents use the same commands with no new tool. The id is a short hash of the backend and its device key (gphoto2 model and port, or the Shell item path), so it changes when a camera is plugged into another port; the dialog lists sources afresh on each open. `parse` refuses `.` and `..` parts so a camera path cannot name a file outside the camera. The device list is cached for 5 seconds because the Import dialog asks for roots and lists folders in quick succession and each answer starts a process. On Linux a camera the desktop has mounted through GVFS (`$XDG_RUNTIME_DIR/gvfs/mtp:host=...` or `gphoto2:host=...`) is a plain folder, so it is listed as a camera source with its real path and needs nothing else; while GVFS holds a camera, gphoto2 cannot claim it, and that error says to unmount it. macOS ImageCaptureCore was not used: it needs pyobjc, which formlit does not depend on, and an asynchronous delegate run loop the engine does not have; gphoto2 is already the tethering dependency. Tests: `tests/test_camera_import.py` (a fake camera through every route and command).

### app/services/cameras/transfer.py · scan, import_paths, _batches, _fetch, _settle
- refers-to: app/services/cameras/transfer.py
- kind: feature
- logged: unreleased · 2026-11-17

Camera files are copied into a staging folder under the temp folder and then imported by `importer.import_files` exactly as files from a card, so the folder and rename templates, `{seq}`, metadata presets, keywords, the collection, duplicate skipping, Copy as DNG and the backup copy all behave as they do for a drive. The modes map as: Copy and Move import with copy; Copy as DNG imports with dng; Add has no files on a drive to add in place, so it copies into the destination, or into the library folder when none is given. Move deletes from the camera only after the catalog has the photo: a file skipped as a duplicate, a file that failed, and every file after a cancel stay on the camera. Which staged files were processed comes from the import's own order (it walks the given files in order and breaks on cancel), so the first `ids + skipped + failed` files are the processed ones. Staging is done in batches of at most 4 GB so a large card does not need its whole size free twice; each batch is one undo step, and `start_seq` carries the sequence on so `{seq}` keeps counting. Skipped and failed paths are reported as camera paths. A file that arrives short of the size the camera reported is refused; gphoto2 reports sizes in KB, so its entries are marked inexact and only the scan's duplicate check uses them, within 1 KB. The staging folder is removed after each batch and again on any exit. Tests: `tests/test_camera_import.py` (copy, move with a duplicate and a broken file, add, dng, staging cleanup, batches).

### app/services/cameras/gphoto.py · parse_listing, GphotoCamera
- refers-to: app/services/cameras/gphoto.py
- kind: feature
- logged: unreleased · 2026-11-17

gphoto2 is GPL, so it is run only as a separate process, the user's installed command found by `tether.binary()`, never linked. One recursive `--list-files` gives the whole tree (folders without files are printed too) and is cached for 15 seconds; a fetch uses `--folder F --no-recurse --get-file N` with `--filename <dest>/%f.%C`, so the camera's own name is kept, and the file is accepted only if a file of the expected name arrived (a file number that pointed at another file is refused). Before a delete the folder is listed again, because deleting renumbers the files after it. The number field, name, `rd` permissions, KB size, optional dimensions, MIME type and optional time are parsed as gphoto2's `print_file_action` prints them, with the name directly against the permissions when it is 27 characters or longer. A "Could not claim the USB device" error names the programs that hold the camera. Not run against a real camera or a real gphoto2 here; the tests replay recorded output.

### app/services/cameras/wpd.py · SCRIPT, WpdCamera, decode_reply
- refers-to: app/services/cameras/wpd.py
- kind: feature
- logged: unreleased · 2026-11-17

WPD is reached through `Shell.Application` from Windows PowerShell rather than through comtypes: the Shell is part of Windows and walks portable devices with the same folder model as Explorer, so no package is added and no type library has to be generated at run time. The script is held in the module and passed with `-EncodedCommand` (so it needs no file in the frozen bundle and no quoting), and its request is passed in the `FORMLIT_WPD_REQUEST` environment variable as JSON. Devices are the items of "This PC" that are not file system items and whose path holds a `\\?\` device path, which leaves out drives and card readers (those have letters and are already sources). File names come from `System.FileName` because the Shell's `Name` drops the extension when Explorer hides extensions. `CopyHere` returns before the copy ends on a portable device, so the script waits until the file has the size the device reported (or a stable size when it reported none) and can be opened exclusively. Delete moves the item into a scratch folder with `MoveHere` and removes the local copy, because the Shell's delete verb asks for confirmation on portable devices. A single-item list can arrive as a scalar, so lists are normalised. The camera gives no thumbnail through this route, so camera thumbnails on Windows are blank. Not run on Windows, and the script was not parsed by PowerShell here.

### app/services/cameras · safe_name, inside, arrived; transfer._fetch, imported_set, _settle; importer.import_files imported; wpd SCRIPT; gphoto fetch
- refers-to: app/services/cameras/__init__.py :: safe_name, inside, arrived, walk; app/services/cameras/transfer.py :: _fetch, imported_set, _settle; app/services/importer.py :: import_files; app/services/cameras/wpd.py :: SCRIPT, WpdCamera.fetch, delete; app/services/cameras/gphoto.py :: GphotoCamera.fetch, delete
- kind: security, fix
- logged: unreleased · 2026-11-17

Review findings on the first version. Path traversal: the names a camera reports and the path the Windows helper answered were trusted, so a device naming a file `..\..\x.CR3` or `a/b.CR3` could have had a file written, waited on or removed outside the staging folder, and gphoto2's `%f.%C` filename let the camera choose the written name. Now every name is checked by `safe_name` (no empty name, no `\`, `/`, `:`, NUL or `..`) before any process is asked for the file, the file is expected only at `<slot>/<name>`, resolved and required to be a regular file directly in the slot that was empty before, and the slot must hold only that file; the helper's returned path is ignored. In the PowerShell helper, `Safe-Name` reduces the name with `[IO.Path]::GetFileName` and refuses it if it changed or holds those characters, the name the Shell reports must equal the one asked for, and `Inside-Path` resolves the full path and requires it to start with the resolved destination before `CopyHere`, `MoveHere`, `Wait-File` or `Remove-Item`; an existing file there is refused rather than overwritten. gphoto2 is given the full target path chosen by formlit, the folder is listed afresh before each copy so the file number is current, and a copy whose size is more than 1 KB from the size the camera listed is removed and refused. A hostile name is not dropped as a hidden file by `walk`, so the import reports it as failed. Data loss: Move worked out what to delete from counts, the first `ids + skipped + failed` staged files minus the skipped and failed ones. `import_files` now returns `imported`, the source path of each file it added, in order with `ids`, and Move deletes only staged files in that list. When the list is missing, a different length from `ids`, repeats a path, names a file that was not staged, or also lists a skipped or failed file, nothing is deleted and every file of the batch is reported in `notDeleted`. Tests: `tests/test_camera_import_safety.py` (20 of its 21 cases failed on the first version; the exact-set case passes on both because counts happen to agree there).

### app/services/cameras/gphoto.py · fetch, folder_key, _plain_path, PART; cameras.safe_name (%)
- refers-to: app/services/cameras/gphoto.py :: GphotoCamera.fetch, _number, thumbnail, folder_key, _plain_path; app/services/cameras/__init__.py :: safe_name; wpd.py :: Safe-Name
- kind: security
- logged: unreleased · 2026-11-17

gphoto2 expands format codes (`%f`, `%n`, `%C`, `%:`, `%Y` and the rest) in `--filename`, so the checked target path still carried the camera's name into a pattern, and a name such as `IMG_%n.CR3` could have sent the download somewhere other than the path formlit checked. The download now always goes to the fixed `<slot>/download.part`, a path refused if it holds `%` anywhere (the temp folder included), and is renamed in Python to the checked name inside the slot only after the regular-file, inside-slot and size checks. `safe_name` now refuses `%` for every backend (the PowerShell `Safe-Name` too); DCF names on a camera card are letters, digits and underscores, so no real camera file is turned away. Folder keys built from camera data pass `folder_key`, which refuses `%`, `\`, `:`, NUL, line breaks, `.` and `..` parts before any gphoto2 command line is built; `--folder` is not a pattern in gphoto2, but a refusal costs nothing. The thumbnail goes to a fixed name in a fresh temp folder and is skipped if that path holds `%`. The test double now expands `%f`, `%C`, `%n` and `%:` as gphoto2 does. Tests: `tests/test_camera_import_safety.py` (10 of the new cases failed on the previous commit; `%:.CR3` was already refused for its colon).

### app/engine/cmd_library.py · scan, do_import (camera paths; dng in the schema)
- refers-to: app/engine/cmd_library.py :: scan, do_import
- kind: fix, feature
- logged: unreleased · 2026-11-17

`library.import` declared its mode as one of add, copy and move, while the function and the Import dialog also use dng (Copy as DNG); the dispatcher checks the enum, so Copy as DNG was refused with "mode must be one of add, copy, move" from the window, the CLI and agents. dng is now in the enum. Camera paths are split off and imported through `transfer.import_paths`, after the drive paths; `notDeleted` lists camera files that Move imported but could not delete. Tests: `tests/test_camera_import.py::test_copy_as_dng_is_accepted_for_files_on_a_drive` (failed on the code above with that message).

### app/routers/files.py · _roots, listing, thumb, _camera_thumb
- refers-to: app/routers/files.py
- kind: feature
- logged: unreleased · 2026-11-17

Cameras are appended to the roots with kind `camera`. A camera listing answers the same shape as a folder plus `crumbs`, because a `camera://` path split on slashes does not give usable breadcrumbs. A camera thumbnail is the camera's own thumbnail (gphoto2 `--get-thumbnail`), scaled to the requested size; when there is none the route answers 404 as it does for a file with no preview.

### app/services/lensdb.py · bundled, available, source, index, _parse, _tokens, _max_aperture, match, FILES
- refers-to: app/services/lensdb.py
- kind: feature, fix
- logged: unreleased · 2026-11-17

Lens corrections needed a download before they did anything, so a first run offline had none. The Lensfun XML now ships unmodified in `shared/lensfun/db` (CC BY-SA 3.0 allows redistribution with credit, the licence and no changes, and the law here allows CC BY-SA only unmodified), and `shared/` is already copied into the frozen engine. The index is built from those files in memory on first use (about a second); the download stays as the updater, and a downloaded index is used only when its `downloaded` date is not older than the bundle's snapshot date from `SOURCE.txt` (an index from before this change has no date, so its file time stands in). The fallback file list named neither `om-system` nor `slr-soligor`, which Lensfun has added. Three matching faults showed with the RF lenses: most Lensfun lens entries have no `<focal>` element, so the focal filter was skipped for them and a lens Lensfun lacks (RF 20mm F1.4, RF 100-300mm F2.8) was matched to a different one (EF 20mm f/2.8, EF 100-300mm) on the mount and maker bonuses alone; the range now comes from the model name when the element is missing. A different maximum aperture is refused (RF 24-105mm F2.8 Z is not the F4L), and the version marks II, III, IV and Z must agree (RF 24-70mm F2.8 L IS USM Z is not the first RF 24-70mm). Tokens split letters from digits ("RF24-105mm" against "RF 24-105mm") and drop a bare "f" so "F4" and "f/4L" compare; a candidate sharing fewer than half of the Exif tokens is not a match. Over every Lensfun lens matched by its own name, exact matches stay 1370 while wrong matches fall from 99 to 49. Tests: `tests/test_lens_profiles_bundled.py`.

### app/develop/dcp.py · read, TEXT
- refers-to: app/develop/dcp.py :: read
- kind: fix
- logged: unreleased · 2026-11-17

The DNG specification allows ProfileName, ProfileCopyright and UniqueCameraModel as BYTE (UTF-8) as well as ASCII; a profile written with BYTE came back as a tuple of numbers, and `import_dcp` named it with that tuple's text. Those three tags are now decoded as text for BYTE and UNDEFINED too. The rest of the DCP path was checked against a synthetic dual-illuminant profile written to the DNG 1.6 layout in both byte orders (inverse-CCT weighting, forward and colour matrices, HueSatMap with two tables, LookTable with sRGB value encoding, the baseline exposure offset and the tone curve, the numba table kernel against the numpy reference) and against RawTherapee's public-domain Canon EOS R5 profile; no other fault showed. Not handled: DNG 1.6 third illuminants and illuminant 255 with IlluminantData (the first table is then used at every temperature). RawTherapee's profiles carry a linear tone curve, so with one chosen the photo is as flat as that tool's profile intends. Tests: `tests/test_camera_profiles_dcp.py`.

## Review fixes on fix/review-gaps (unreleased) {#review-fixes}

Fixes from the code review of 531abeb, one commit each.

### app/ai/models.py · download, _fetch, _fetch_file, _file_ok, ready; app/engine/cmd_ai.py · ai_download
- refers-to: app/ai/models.py :: _sidecar, _file_ok, ready, _model_lock, _download_locks, download, _fetch, _fetch_file; app/engine/cmd_ai.py :: _download_lock, _download_tasks, ai_download
- kind: fix
- logged: unreleased · 2026-11-17

The same model could download twice at once (Preferences and an Install Now, or two clicks): both tasks wrote `<file>.download` with "wb", each checked the hash of its own stream, and the first replace won with interleaved bytes, which `ready` (file exists and is over 1 KB) then counted as installed. On Windows the second replace failed and its `finally` took the model out of `_downloading` while the first was still running. Now: `ai.download` hands back the task already running for that model, so every caller (Preferences, Install Now, the Enhance row) waits on the one download; `download` holds a per-model lock, so a second direct call waits and then finds the files done; each attempt writes a temporary file with a random name; the old sidecar is removed before the verified file replaces the target and written after it; and a file counts only when its sidecar's `sha256` equals the pin in `MODELS`, so a file from the old race, a manual copy or a pin changed in a later version is fetched again. `ready` reads the small sidecar, never hashes the model. Every install since the pins were added wrote the sidecar, so existing installs stay installed. Tests: `tests/test_model_downloads.py` (two threads downloading one model at once leave one correct file with one fetch and no temporary files; a file with no sidecar or a wrong one is not installed; a wrong sidecar is downloaded again; `ai.download` twice while running answers the same task, a second model gets its own, and after it ends a new one starts).

### app/services/cameras · devices, importing, busy, thumbnail, walk; gphoto.py · parse_listing; transfer.py · _folder_name, _fetch, _run_batches, scan
- refers-to: app/services/cameras/__init__.py :: _known, devices, set_providers, importing, busy, thumbnail, walk, WALK_DEPTH, WALK_SECONDS; app/services/cameras/gphoto.py :: parse_listing; app/services/cameras/transfer.py :: _folder_name, _fetch, import_paths, _run_batches, scan
- kind: fix
- logged: unreleased · 2026-11-17

One camera, one object. `devices()` rebuilt the camera objects on every refresh (every 5 s), each with its own `_lock`, so thumbnails asked for during a Move import ran gphoto2 next to the import's own gphoto2 and failed with "Could not claim the USB device". The first object made for an id is now kept (`_known`, filled under the module lock with `setdefault`, so two refreshes at once still agree) and every later refresh hands it back; `set_providers` clears it. A camera import also marks its devices busy (`importing`, counted so two imports on one camera nest), and `thumbnail` answers nothing for a busy camera, so the grid shows no thumbnail for those cells rather than a second process on the USB device.

gphoto2 numbers. The tree came from one recursive `--list-files`, whose `#N` keeps counting across folders: `print_file_action` in gphoto2/actions.c keeps `static int x` and prints `x+1` for every file in the process (gphoto2 master 70e83ed). `--folder F --no-recurse --get-thumbnail N` takes the Nth file of F alone (`get_path_for_id` in gphoto2/foreach.c, the no-recursion branch lists F and indexes into it). So a thumbnail in a second folder asked for the wrong file. That commit numbered each folder's files by counting parsed rows; the entry below replaces it, because counting rows turns one unparsed line into a wrong file. The test fixture's second folder now prints `#4`, as real gphoto2 does.

The `{folder}` token. Each file was staged in `staging/000123/`, so a folder template with `{folder}` named the destination 000123. The slot is now `staging/000123/<camera folder>/` (the camera's own folder name, for example 100CANON, or `camera` when it is unsafe or the file sits at the root).

Listing and budgets. `walk` listed a file's folder once per selected file; on Windows each listing is a PowerShell process. Listings are now kept for the length of the walk, so five files from 100CANON list it once. A walk from a device root (a phone's storage) stops at `WALK_DEPTH` 6 folders down and after `WALK_SECONDS` 120 s; when either cuts it short, `library.scan` says `truncated` and the import result carries `truncated`. Tests: `tests/test_camera_review_fixes.py` (a refresh returns the same object and lock; thumbnails answer nothing during the camera's import and work after; `{folder}` gives 100CANON and 101CANON; five selected files list their folder once; a nine-deep tree stops at depth 6 and an expired budget stops at once, both reported; the scan route reports it) and `tests/test_camera_import.py::test_gphoto2_file_numbers_count_within_each_folder` (failed before: the thumbnail asked for file 4 of 101CANON).

### app/services/cameras/gphoto.py · Listing, parse_listing, _number, _confirm_locked, fetch, delete, thumbnail, _error; transfer.py · _settle expected
- refers-to: app/services/cameras/gphoto.py :: Listing, parse_listing (rebase, untrusted), GphotoCamera._number, _confirm_locked, fetch, delete, thumbnail, _error; app/services/cameras/transfer.py :: _settle (entries), _run_batches; app/services/cameras/__init__.py :: Device.delete (expected); wpd.py :: WpdCamera.delete (expected)
- kind: fix (security: wrong-file copy or delete)
- logged: unreleased · 2026-11-17

gphoto2 copies and deletes by number, so a number that points at another file copies the wrong photo or, in a Move, deletes a photo that was never imported. Numbers now come only from what gphoto2 printed, and are checked before they are used.

- A single-folder listing (`--folder F --no-recurse --list-files`) is used as printed: `#5` is file 5, gaps included. These are the numbers `--get-file` and `--delete-file` index (foreach.c `get_path_for_id`, no-recursion branch).
- The recursive tree (for browsing and thumbnails) is rebased per folder by subtracting the folder's first printed number, since `print_file_action`'s static counter runs on across folders. Rows are never counted.
- A folder is untrusted when a line inside it starts with `#` but does not parse, when it has a different number of rows than its header says ("There are 3 files"), or when its numbers do not rise. Nothing in an untrusted folder is copied or deleted by number; the import reports those files as failed, and their thumbnails are left blank.
- `fetch` finds the number in a fresh single-folder listing, then, holding the camera's lock, lists the folder again, checks that number N is still that name and size, downloads N to formlit's own temporary name, and lists once more. If N changed during the download, the downloaded file is removed and the photo is reported as failed. The size of what arrived is then checked against the listing as before.
- `delete` takes the entry the import walked (`expected`, passed by `transfer._settle`). It refuses when the camera's file of that name no longer has that size. Holding the lock, it lists the folder again and runs `--delete-file N` only if N is still exactly that name and size.
- Thumbnails rely on the cached tree, refusing untrusted folders, without an extra listing per thumbnail: one gphoto2 call per thumbnail is already the cost of the grid, and a wrong thumbnail changes nothing on the card.
- `_error` reports the busy hint only for "Could not claim the USB device", "(-53:" and "Device Busy", not for any text holding "-53" or "busy".

Tests: `tests/test_gphoto_numbering.py`:
- a garbled line in the middle refuses copy and delete in that folder and blanks its thumbnails;
- a header that disagrees with the rows is refused;
- printed numbers from 5 with a gap are used as printed;
- a recursive listing whose numbers run on across folders, with a gap, is rebased, and one whose numbers fall is untrusted;
- delete refuses when number 1 changed between the listings, or when the size is not the imported one;
- a copy whose number changed during the download is dropped and leaves nothing;
- the happy path copies and deletes by the checked number, with five single-folder listings in all.

### app/routers/files.py · _drive removable; app/develop/finish.py · sharpen_overlay below the smallest sigma; app/services/lensdb.py · _parse mounts; render.py formatting
- refers-to: app/routers/files.py :: _drive; app/develop/finish.py :: sharpen_overlay, SHARP_SIG_MIN; app/services/lensdb.py :: _parse, _bundled_index, download; app/develop/render.py :: render_region
- kind: fix
- logged: unreleased · 2026-11-17

`removable` is now only a drive Windows reports as DRIVE_REMOVABLE; a fixed drive with DCIM stays a `card` (the Import dialog opens on it) without an Eject offer, so an internal disk is never offered for ejecting. When the radius at the preview's scale is under 0.12 sigma, the finish does not sharpen at all, but the Radius and Detail views drew the band at 0.12 and Masking drew an edge mask; they now show flat mid grey and an all-black mask, matching the pass. `_parse` collected Lensfun mounts into a module global that `download` and `_bundled_index` reset outside the lock, so a download during a bundled index build could mix or lose mounts; each build now passes its own dict. `crop =out` in `render_region` gets its space. Tests: `tests/test_review_gaps.py` (the fixed-drive case expects a card and no Eject; below the smallest sigma the normal render equals Amount 0, Radius and Detail are 0.5 and Masking 0) and `tests/test_camera_review_fixes.py` (mounts kept per call; the busy hint only for the three busy errors).

### app/services/lensdb.py · match, sigma_line, _line_conflict, _series, _same_lens, _core (from the Windows run of 0.51.2)
- refers-to: app/services/lensdb.py :: SIGMA_LINES, TIE, CANON_SERIES, sigma_line, _core, _same_lens, _series, _line_conflict, match
- kind: fix
- logged: unreleased · 2026-11-17

The Windows run of the released 0.51.2 put another lens's profile on both test raws: the R5 with LensModel "50mm F1.4 DG HSM | Art 014" got "Sigma 105mm F1.4 DG HSM | Art 018", and the R5 Mark II with "RF135mm F1.8 L IS USM" got "Canon RF 14-35mm F4 L IS USM". With the merged matcher, the focal length and aperture already disqualified both. The RF 135 came out right, but the Sigma still matched "Sigma 50mm f/1.4 EX DG HSM", the older non-Art lens, because the name check ignored Sigma's product line. `match` now also refuses:
- a Sigma candidate whose line (Art, Contemporary or Sports, written "Art", "| A", "[A]", "Contemporary", "| C" and so on) differs from the Exif's, including a candidate with no line against an Exif name with one;
- a Sigma candidate whose three-digit version code (014, 018) differs from the Exif's, when both carry one;
- a non-Sigma candidate when the Exif name is a Sigma "| line" name;
- a Canon series mismatch (RF, RF-S, EF, EF-S, EF-M; an "RF135mm F2" was matched to the EF 135mm f/2L).

When two different lenses score within `TIE` (0.05), nothing is matched. Two Lensfun entries count as one lens when they have the same focal range, line and words apart from the line letters ("Contemporary 017" and "Contemporary C 017"). An unmatched lens gets no profile: `develop.lensProfile` lists the photo in `noProfile`, and Lens Corrections says "No profile found; choose the lens". The R5's LensInfo "50mm f/0" means no aperture is recorded; formlit reads LensModel and FocalLength, never LensInfo, so f/0 is never taken as an aperture.

Checked against the four CC0 kit raws (raw.pixls.us) through `metadata.read_exif`: the three R5 files match "Sigma 50mm f/1.4 DG HSM [A]" and the R5 Mark II file matches "Canon RF 135mm F1.8L IS USM". Their Exif strings, not the raws, are in `tests/test_lens_matching_regressions.py`, which covers:
- both kit matches;
- focal lengths 85 and 105, aperture F1.2 and an F2 RF 135, all matching nothing;
- an EX-only database refusing the Art, and EX against Art picking right;
- the version code telling Art 018 from Art 006 and refusing Art 021;
- two different RF 50 F1.8 lenses tying and matching neither;
- the two Lensfun entries of the Sigma 16 DN still matching;
- an unmatched lens getting no profile and reported in `noProfile`;
- the Art profile applying, and Auto CA then deferring to its TCA.

### app/ai/enhance.py · denoiser; app/engine/cmd_ai.py · ai_denoise, DENOISE_LABELS
- refers-to: app/ai/enhance.py :: denoiser, denoise (kind); app/engine/cmd_ai.py :: ai_denoise, DENOISE_LABELS
- kind: fix
- logged: unreleased · 2026-11-17

After an AI Denoise with no model installed, nothing said which denoiser had run, and the model still read not installed. `ai.denoise` now decides once, when it starts (`enhance.denoiser()`, learned when SCUNet is installed, otherwise classic), passes that to every photo, answers `denoiser` with the task and in its result, and names the step "Denoise (learned, SCUNet)" or "Denoise (classic)". The window's toast says which. Auto CA's 0/0 with `fromProfile` is by design when the lens profile carries TCA (it was the wrong 105mm profile on 0.51.2); the window now says "Corrected by the lens profile" instead of "None found", and no longer copies `fromProfile` into the optics settings. Tests: `tests/test_review_gaps.py::test_ai_denoise_says_which_denoiser_ran` and the Auto CA check above.

### app/services/cameras/wpd.py · powershell, _run, SCRIPT (output encoding, delete)
- refers-to: app/services/cameras/wpd.py :: powershell, _run, SCRIPT ('delete' and the OutputEncoding line), WpdCamera.delete
- kind: fix
- logged: unreleased · 2026-11-17

Three Windows details. `[System.Text.Encoding]::UTF8` is the BOM-writing encoder, so a reply could start with U+FEFF and `json.loads` called it unreadable; the script now sets `New-Object System.Text.UTF8Encoding $false` and Python decodes with `utf-8-sig` in case another layer adds one. PowerShell runs as `%SystemRoot%\System32\WindowsPowerShell\v1.0\powershell.exe`, so a `powershell.exe` earlier on PATH (or in the current folder) is never the one started. Delete moves the item into a scratch folder with the Shell's MoveHere, whose flags include FOF_NOERRORUI; a device that refuses the move can leave the Shell copying instead, and delete reported success with the photo still on the card. After the move the script now lists the item's folder (`folder`, sent by Python) and throws "The camera kept <name>: it was copied, not moved" if the name is still there, so the photo lands in the import's `notDeleted`. Not run on Windows. Tests: `tests/test_camera_review_fixes.py` (the full path from SystemRoot and a reply with a BOM read; the delete request carries the folder and the script checks it after the move).

## The window key (unreleased, after v0.51.3) {#window-key}

### app/core/window_key.py (new); app/main.py; app/routers/system.py; app/routers/commands.py; app/engine/commands.py · dispatch; app/routers/terminal_socket.py; formlit_engine.py
- refers-to: app/core/window_key.py :: KEY, OPEN, WindowKeyGuard, claim, ticket, spend, require; app/main.py :: app.add_middleware(WindowKeyGuard); app/routers/system.py :: claim_window_key, window_ticket, window_state; app/routers/commands.py :: run, batch; app/engine/commands.py :: FROM_WINDOW, WINDOW_GROUPS, WINDOW_IDS, WINDOW_PREFS, window_only, dispatch; app/routers/terminal_socket.py :: attach; formlit_engine.py :: main
- kind: explainer
- logged: unreleased · 2026-11-19

The engine makes a per-launch key (`secrets.token_urlsafe(32)`), kept in memory only and compared with `hmac.compare_digest`. `WindowKeyGuard` is the one place it is checked: every request whose method is not GET, HEAD or OPTIONS needs header `X-Formlit-Window-Key` unless its path is in `OPEN`, which holds `/mcp` (outside agents, the stdio bridge and the command line come in there and pass `agents.require`) and `/api/window/key` (the development bootstrap). Anything else answers 403 `{"detail": "Only the formlit window can do this"}`. The guard is added before CORS and `LocalGuard`, so it runs after them; the Host and Origin checks stay as they were.

The window gets the key two ways. The desktop shell starts the sidecar with `FORMLIT_WINDOW_KEY_STDOUT=1`; `formlit_engine.py` then prints `formlit-window-key: <key>` (flushed) before `uvicorn.run`, and the bootstrap answers 404. From source (variable unset) `POST /api/window/key` gives the key once per launch and 409 afterwards, and records the second try in `STATE["secondClaim"]` (`GET /api/window/state`).

`/api/commands/{cid}` and `/api/batch` also call `window_key.require` themselves and run `dispatch` with the context variable `FROM_WINDOW` set. `dispatch` refuses (403) the window-only commands for every caller that did not set it, so a route added later cannot reach them by accident: the `terminal`, `claudecode` and `chat` groups, `agents.respond`, and `prefs.set` when it names `outsideAgents`, `claudeBin`, `claudeFirstMessage`, `claudeFolder` or `editors`. `extensions` stays out of that list because the MCP tools `extensions_list` and `extension_command` call `extensions.agentList` and `extensions.run` in-process; `mcp.WINDOW_ONLY` still keeps the whole group out of `run_command`. Threads started by a window command do not inherit `FROM_WINDOW`; none of them dispatch a window-only command.

The terminal socket takes a one-time ticket (`?ticket=`), minted by `POST /api/window/ticket` with the key, valid 30 s and spent on first use, and checked before the socket is accepted, so a client without one never sees scrollback or reaches input. `/api/events` stays open: its events carry no token or approval id (consent is answered by choice, not by id).

### app/engine/claude_code.py · issue, revoke, is_inapp, argv, open_; app/engine/cmd_chat.py · _argv, _run; app/engine/terminal.py · Session.on_close, close; app/engine/agents.py; app/routers/mcp.py · _caller
- refers-to: app/engine/claude_code.py :: TOKENS, issue, revoke, is_inapp, argv, open_; app/engine/cmd_chat.py :: _argv, _run; app/engine/terminal.py :: Session.on_close, close; app/engine/agents.py :: INAPP_TOKEN (removed); app/routers/mcp.py :: _caller
- kind: fix
- logged: unreleased · 2026-11-19

The in-app token was one value for the whole engine run (`agents.INAPP_TOKEN`), passed to `claude` inside the `--mcp-config` JSON on its command line. Now each Claude Code tab and each Chat run gets its own token from `issue()`, written into an MCP config file made with `O_EXCL` and mode 0600 under `<data>/AgentTokens/` (folder 0700), and `--mcp-config` names that file. A tab's token is revoked and its file removed when the tab closes (`Session.on_close`, run by `terminal.close`, which `close_all` calls at shutdown); a Chat run's when the run ends. Restart keeps the tab's token, because it re-runs the same argv. Plain terminal tabs never get a token: `base_env` exports only the MCP address. `_caller` compares with `is_inapp` (constant time against every live token).

### app/core/seal.py (new); app/core/prefs.py · _stored, load, update
- refers-to: app/core/seal.py :: SERVICE, SEALED, effective, sign, reset; app/core/prefs.py :: _stored, load, update
- kind: explainer
- logged: unreleased · 2026-11-19

`preferences.json` carries `seal`, HMAC-SHA256 over the canonical JSON of `outsideAgents` and `claudeBin`, with a random 32-byte key kept by `keyring` (service `formlit`, account `settings-seal`, made on first use). `prefs.update` signs only when the patch names a sealed field; the window-only `prefs.set` and `agents.respond` are the only callers that do. `prefs.load` reports `seal` (`ok`, `unsealed`, `broken` or `unavailable`) and `sealBroken`. When the seal is missing or wrong while either field is looser than the default (`outsideAgents` allowed, or a `claudeBin`), the engine acts as `ask` with no custom program until the window writes them again; that includes the first launch after this change for a person who had allowed agents. `keyring` is imported inside a try in `_load`, so a missing package, no backend (the Linux sandbox has only the fail backend) or a locked keychain gives `unavailable` and the stored values stand.

### app/core/seal.py · PATHS, LATER, SEALED, digest, loosened, effective; app/core/prefs.py · DEFAULTS; app/engine/claude_code.py · setting; app/engine/commands.py · WINDOW_PREFS; app/routers/mcp.py · PERSON_PREFS
- refers-to: the names above; tests/test_window_key.py :: test_the_other_programs_paths_are_sealed_and_given_to_the_finder_first; tests/test_dock_contract.py :: the two "looked" assertions
- kind: decision
- logged: v0.55.0 · 2026-11-20

The stored path for Claude Code (`claudeBin`) now has three siblings, `codexBin`, `cursorBin` and `antigravityBin`, the setting names the family's finder (`agent_lookup.PROGRAMS`) already reads. They are stored the same way: in `preferences.json`, under the same seal, window-only (`WINDOW_PREFS`), and refused to an agent's `prefs.set` (`PERSON_PREFS`). A hand edit of any of the four reads as empty with `sealBroken`, as `claudeBin` did. `claude_code.setting(kind)` gives the finder the stored path for every program, so the finder looks there first ("your setting (empty)" is now the first place it names for Codex, Cursor and Antigravity too; the two dock contract tests that named PATH first now name the setting first).

`digest` leaves a `LATER` field out of the sealed text while it is empty. So a `preferences.json` sealed by 0.54.0 or older still reads as `ok` (the test checks the stored seal against a digest of the two old fields); without that, a person who had allowed agents would have been put back to "Ask me" by the update. A non-empty `LATER` field is in the sealed text, so writing one by hand breaks the seal.

Held: the three fields are not in the Preferences window yet; each would need its label in all 25 language tables. `otherwise` still offers "give its path in Preferences" for Claude Code only, so no sentence points to a field that is not there.

This entry came one commit after the code (4a2f257): the edit that wrote it failed and the commit went ahead without it.

### tests/test_window_key.py · test_a_choice_sealed_by_0_54_0_stays_whole_and_keeps_the_claude_code_path
- refers-to: tests/test_window_key.py :: test_a_choice_sealed_by_0_54_0_stays_whole_and_keeps_the_claude_code_path; app/core/seal.py :: digest, LATER
- kind: test
- logged: v0.55.0 · 2026-11-20

The update from 0.54.0 was proved before the release with real files: origin/main's backend (0.54.0) wrote `preferences.json` with agents allowed and a Claude Code path, its seal made with a key kept in a file-backed stand-in keyring; the tip's backend then read the same folder with the same key. It read `seal` `ok`, `sealBroken` false, `outsideAgents` `allowed`, the Claude Code path kept and given to the finder, the three new paths empty; setting a Codex path afterwards signed again with all of it kept. So no migration is needed. The test writes a file of 0.54.0's shape (no new fields, the seal over `outsideAgents` and `claudeBin` only, by 0.54.0's own formula) and checks the same, then that a later write of an unsealed field and of a new path keep the choice and the path, so a change to `digest` that would put people back to "Ask me" on update fails here.

### setup/cli.py · rpc, run_command, main
- refers-to: ../setup/cli.py :: rpc, run_command, main
- kind: fix
- logged: unreleased · 2026-11-19

`./formlit cli <id>` ran commands through `POST /api/commands/{id}`; it now calls the MCP `run_command` tool (header `x-formlit-agent: formlit cli`), so it follows the AI agents setting like any outside agent and cannot reach the window-only commands or change the setting. `list` and `describe` still read `GET /api/commands`.

### Verified (unreleased · 2026-11-19)

A sweep of `app.openapi()` write operations with no key: before, 6 operations and 0 refused (all 289 commands reachable through `/api/commands/{cid}`); after, 8 operations, 6 refused, open only `POST /api/window/key` and `POST /mcp`. A live engine: every command and batch call 403 with no key and with a wrong key, 200 with it; bootstrap 200 then 409, 404 in stdout mode, where the key line was the first output line and the address came after it; the terminal socket refused with no ticket, a made-up one and a spent one, and echoed typed input with a fresh one; MCP and the command line refused under ask (after the 120 s wait), ran under allowed while `prefs.set outsideAgents` and `agents.respond` stayed refused, and refused under blocked. With a stand-in keyring a hand edit of `claudeBin` read as `ask` with `sealBroken`; with the fail backend and with `keyring` unimportable the engine started and reported `unavailable`. Tests: `tests/test_window_key.py`.

### app/ffmpeg_fetch.py · SOURCES, sources, fetch
- refers-to: app/ffmpeg_fetch.py :: SOURCES, sources, fetch
- kind: explainer
- logged: unreleased · 2026-11-19

The binaries repository is being renamed to `nodemode-dev/formai-binaries`. `SOURCES` lists the new address first and `formcut-binaries` second; `sources()` builds the archive address for each, or only `FORMCUT_FFMPEG_RELEASE` when that is set; `fetch()` tries them in order and moves to the next on any failure, including an archive whose files do not match `ffmpeg_record.FILES`, so nothing that fails the record is installed. The tag, the asset names, the install folder (`formcut-binaries/ffmpeg-7.1.5-2`, shared with formcut and the other apps) and the variable names did not change. Same shape as formDAM's. Verified against two local servers: new address missing or with wrong bytes then old good installs from the old one; new good installs without touching the old; both wrong installs nothing; an override with wrong bytes is the only address tried.

### app/engine/commands.py · WINDOW_IDS; app/engine/cmd_extensions.py · STAYS_WITH_PERSON
- refers-to: app/engine/commands.py :: WINDOW_IDS, window_only, dispatch; app/engine/cmd_extensions.py :: STAYS_WITH_PERSON, allowed
- kind: fix
- logged: unreleased · 2026-11-19

`editIn.addApp` stores the path of a program to open photos with and `photo.editIn` starts it, so both are now window-only: `dispatch` refuses them (403, "Only the formlit window can do this") for every caller that is not the window, whatever the AI agents setting says, which covers `run_command` over MCP, `./formlit cli` and the in-app Claude Code token. They are listed in `WINDOW_IDS` beside `agents.respond`, the existing per-id list, so there is one place for it. `STAYS_WITH_PERSON` in the extension host gets the same two ids, so an extension's ops cannot run them on an agent's behalf either. `editIn.apps` (read) stays open. The window's Edit In dialog runs both through the keyed command route and is unchanged. Verified on a live engine (23700): under allowed, MCP `run_command` of both ids answered 200 with the editor stored and the command accepted before the change; after it both answer 403, the stored editors stay empty, the window with its key still stores and runs them, and no key is 403.

### formlit_engine.py · main; src-tauri/src/main.rs · KEY_WAIT, next_event, setup
- refers-to: formlit_engine.py :: main; src-tauri/src/main.rs :: KEY_WAIT, next_event, the sidecar reading loop in setup
- kind: fix
- logged: unreleased · 2026-11-19

The shell's loop over the engine's first lines waited with no limit. It now gives the engine 10 seconds (`KEY_WAIT`) to print the key line; `next_event` polls the receiver with `try_recv` every 20 ms until that deadline (tokio's receiver has no timeout call and `tokio` is not a direct dependency) and answers nothing when it runs out. Once the key is in, the loop waits for the address as before. When the loop ends without a key, the port is dropped, so the existing "formlit engine failed to start" dialog, kill and exit run and a window that cannot write is never opened. The Terminated event still ends the loop at once. `tauri_plugin_shell` 2.4.1 (Cargo.lock) `Command::spawn` returns `tauri::async_runtime::Receiver<CommandEvent>`, which is tokio's mpsc receiver in tauri 2.12.1 (`recv`, `try_recv`).

`formlit_engine.py` now prints the key line before `import uvicorn` and `from app.main import app`, so the 10 seconds count only the interpreter and bundle start and not the import of the whole engine, which on a first launch of the frozen engine can take longer. The line is still printed once, flushed, before the address, and only when the shell asked for it. Run from source in stdout mode: key line at 0.4 s and address at 1.1 s (before the change the key came with the address), the printed key accepted by a write, the bootstrap 404. The shell cannot be compiled here (no WebKit libraries); the loop logic was run in a scratch crate outside the repo against tokio with a stand-in event type and the same polling code: key then address returns both, a silent engine with the sender alive gives up at the deadline (1.5 s in the check), an address with no key gives no window, a key 0.6 s late is taken.

### src-tauri/src/main.rs · KEY_WAIT, next_event, the sidecar reading loop in setup
- refers-to: src-tauri/src/main.rs :: KEY_WAIT, next_event, the sidecar reading loop in setup
- kind: fix
- logged: unreleased · 2026-11-19

Correction to the entry above. It counted the 10 seconds from the moment the engine process is spawned, but on origin/main the shell waited for the engine's address with no limit, and a first launch of the packaged engine (cold disk, a virus scan, unpacking) can take longer than 10 seconds before any of the engine's own code runs; a healthy app would have shown "engine failed to start". The family rule now holds here: no limit before the address line (the loop reads with `recv` as on origin/main); the 10 seconds (`KEY_WAIT`) start when the address line arrives (`address_at`) and cover only a key that has not been read by then, which means a line read out of order or an engine too old to print a key. The loop ends as soon as it has both the address and the key, so it no longer stops at the address alone. When the 10 seconds run out with no key, the loop ends, the port is dropped and the existing "formlit engine failed to start" dialog, kill and exit run with no window opened. An engine that exits before its address, or before the key arrives, ends the loop at once through the Terminated event, and a channel that closes before the address ends it at once through `recv`. The first address line is kept; later lines with a loopback address are ignored.

The engine prints the key line first: run from source with `FORMLIT_WINDOW_KEY_STDOUT=1` the key line came at 0 s, `Started server process` at 1.0 s and `Uvicorn running on http://127.0.0.1:26410` at 1.4 s, each flushed, so in practice the key is already read when the address arrives and the 10 seconds never run. The print stays before the heavy imports in `formlit_engine.py`, so an old shell that reads the key late still finds it in the pipe.

The shell cannot be compiled here. `rustfmt --check` parses the file (it reports only the layout of lines that were already there, which is not reformatted). The loop and `next_event` were copied unchanged into a scratch crate outside the repo (tokio 1.53.2 as pinned in Cargo.lock, a stand-in event type, real time, 10 s `KEY_WAIT`) and run against nine fake streams: key then address at once, a window opens at once; address then nothing for 11 s with the sender alive, no window, given up 10.0 s after the address; nothing for 25 s then key and address, window opens after 25.0 s (no start limit); address then the key 3 s later, window opens at 3.0 s; key and address in one chunk; exit before any address, no window after 0.3 s (the time of the fake exit); key then exit; address then exit with no key; channel closed with nothing, no window at once.

### setup/agents.py · manifest_reference, DOCK, sync
- refers-to: setup/agents.py :: manifest_reference, DOCK, APP, MANIFEST, sync; agents/manifest.json; backend/tests/test_f3_mcp.py :: test_agent_manifest_is_current_and_lists_the_servers_tools
- kind: feat
- logged: unreleased · 2026-11-18

The family spec reads `agents/manifest.json` (schema `spec/agent-manifest.schema.json` in formadaptor) at each released tag instead of hand-typed counts. `./formlit agents sync` now writes it with the three reference files, and `sync --check` fails naming `agents/manifest.json` when the committed file is not what sync would write. Every field is read from the source: `mcp.tools` and `mcp.read_only` from `app.routers.mcp.TOOLS` (the list `tools/list` answers from; the `readOnlyHint` annotation), `mcp.transports` from the `/mcp` route on the router (http) and `setup/mcp_stdio.py` (stdio), `skills` from `.claude/skills` (each folder with a SKILL.md, sub-skills from `sub-skills/*/SUB-SKILL.md`, folder order), `extensions.host_api` from `app.services.formext_host.API`. `app` is the registry name `formlit` (formcompiler apps/formlit.json).

`mcp.approval_gated` is every tool. The consent gate is one app-wide setting, not a per-tool list: `call_tool` awaits `agents.require` before any tool runs, read-only ones included, so while Preferences, AI agents is Ask (the default) the first call of any tool waits for Allow in the window. The field is therefore the whole `tools` list; it is not a subset of the tools that change something. Under Allowed nothing waits and under Blocked everything is refused, and the in-app Claude Code channel is not asked unless blocked; the field describes the default state.

The manifest cannot carry the 289 engine commands that `run_command` reaches, the 18 that are window-only (the terminal, Claude Code and Chat groups, `agents.respond`, `editIn.addApp`, `photo.editIn`, and `prefs.set` for the agent, editor and Claude settings) or the 116 that change nothing; the schema has no field for them and none was invented.

`dock` is the one declared value, `DOCK` in setup/agents.py, because the window's code cannot be read reliably by a Python script. Today's truth is in `frontend/src/ui/terminal-dock.ts` and `frontend/src/ui/shell.ts` (the `.fl-dock` section under the main area, height set by `--fl-dock-open-h`, no other edge or floating mode): position bottom only; tabs are the fixed Chat tab, shell tabs titled "Terminal N" and the "Claude Code" tab, named `chat`, `terminal` and `claude-code`. A change to the dock edits `DOCK` and runs sync.

Run: sync wrote the file; formadaptor's `scripts/manifest.py check` accepted it; `sync --check` exited 0; in a copy outside the tree a renamed manifest entry and a removed `readOnlyHint` each made `--check` exit 1 naming `agents/manifest.json`; an engine started from source on port 29200 answered `tools/list` with the same 82 names in the same order and the same 16 read-only tools.

## The shared dock's engine contract (unreleased, after v0.51.3) {#dock-contract}

The family is moving every app to one dock module that talks to each engine through one contract (who asks, what for, which answers, when it ends; agent programs; typed terminal notices). These entries close the engine side before the window is ported, so everything here is additive: the present window's calls and events keep their names and meanings.

### app/engine/agents.py · require, respond, changed, ANSWERS, ALWAYS_COVERS, _answers; app/routers/mcp.py · _asked, call_tool
- refers-to: app/engine/agents.py :: require, respond, changed, status, ANSWERS, ALWAYS_COVERS, GONE, ONCE_NEEDS, _answers, _waiting; app/routers/mcp.py :: _asked, call_tool
- kind: feat
- logged: unreleased · 2026-11-19

The question. Each waiting call is one item in `_waiting`, and the same item is the `agents.consent` event and an entry of `agents.status` `pending`. It keeps `client`, `channel` and `since` and gains: `request` (the id, `r` and the call's number for this run of the engine), `agent` (the same text as `client`: the name announced at `initialize`, the bridge's header, or "an outside agent"), `tool` (the MCP tool), `command` (the command id when the tool is `run_command`, else empty), `what` (plain words that finish "It asked to ...": "use the tool get_catalog", "run the command Catalog Panels"), `label` (the first sentence of the tool's description, the same text `agent.activity` carries), `answers` (`deny`, `once`, `always`), `alwaysCovers` (`all`: formlit has one setting for every agent on the computer, nothing per agent, so "always" is Allowed for all of them), `expiresIn` (seconds, `WAIT_SECONDS`) and `expiresAt` (Unix time). `_asked` in mcp.py builds the tool part, because only `call_tool` knows the tool and its arguments.

Allow once. `agents.respond` takes `choice: "once"` with `request`: that one call runs, the setting stays Ask and the next call asks again. `once` without `request` is refused (400, `ONCE_NEEDS`) so that an answer never reaches a question the person has not seen. `later` with `request` refuses that one call and leaves any other waiting call alone; `later` without it refuses every call waiting now, as before; `allow` and `block` set the setting, as before. A `request` that is no longer waiting answers 409 (`GONE`), which tells a dialog to close. The answers sit in `_answers` (key to choice) and the waiting loop reads them at its next poll, so an answer takes up to `POLL_SECONDS` to act, like every other answer here.

Withdrawal. When a waiting call ends, for any reason, the `finally` of `require` publishes `agents.withdrawn {request, reason}`: `answered` (an answer from a window, or the setting became Allowed or Blocked), `expired` (nobody answered within `WAIT_SECONDS`) or `closed` (the waiting call was cancelled). Every window on the event stream gets it. `agents.changed` gains `request` (the id when the answer named one, else null) beside `outsideAgents` and `choice`; its `choice` can now be `once`.

Blocked needed nothing: `require` already refuses the in-app channel when the setting is Blocked, so the dock's own tabs and Chat stop too.

Not changed, on purpose: the present window answers without an id, shows one dialog for all waiting calls and closes it on `agents.changed`; all of that still works because nothing it reads was renamed. The Block button's `block` choice stays.

Run on an engine from source (port 33301, a fresh data folder, a stand-in keyring, the limit set to 4 s by the launcher) through `/mcp` as an outside client with the event stream open: the event and `pending` carried every field above; `later` with the id refused that call ("Not now"); `once` ran the call, left the setting at Ask, and the next call asked again under a new id; `once` without an id 400, on an ended id 409; with two calls waiting, `once` on the first ran it and left the second waiting until an old-style `later` refused it; an unanswered call was refused after 4 s with `agents.withdrawn` reason `expired`; each answered call got reason `answered`; old-style `allow` set Allowed (seal ok) and the next call ran unasked; old-style `block` refused outside calls; `agents.respond` without the window key 403 and through `run_command` refused.

### app/engine/agent_programs.py (new); app/engine/claude_code.py · issue_env, INAPP_HEADER, INAPP_VAR, INSTALL_LINE, TOKENS; app/engine/boot.py · COMMAND_MODULES
- refers-to: app/engine/agent_programs.py :: PROGRAMS, TAB_SERVER, find, report, tab_command, cursor_config, agents_ (terminal.agents), open_agent (terminal.openAgent); app/engine/claude_code.py :: issue_env, revoke, TOKENS, INAPP_HEADER, INAPP_VAR, INSTALL_LINE; app/engine/boot.py :: COMMAND_MODULES
- kind: feat
- logged: unreleased · 2026-11-19

Launch approach read from formvis 365d62b2 (`services/agent_programs.py`) and formcel 35318a3; written here as engine commands because formlit's window talks to the engine through `/api/commands/{id}`.

`terminal.agents {fresh?}` is the one status call: `{claude, codex, cursor}`, each `{installed, path, version, signedIn, install, title}`. `install` is always a line to paste (Claude Code's is `claude_code.INSTALL_LINE`; the sentence `claude_code.INSTALL` that `claudecode.open` raises is unchanged). `signedIn` is true, false, or null when formlit cannot tell: true when the program's key variable is in the engine's environment, else from the program's own status command (`claude auth status` printing JSON with `loggedIn`, `codex login status`, `cursor-agent status`), none of which is a model call. Versions come from `--version` (the first word that starts with a digit). The answer is cached for a minute unless `fresh` is true. Nothing calls it at engine start; `claudecode.status` is unchanged for the present window.

`terminal.openAgent {kind: codex | cursor, cols?, rows?}` starts the found program in a dock tab of that kind, in the folder Claude Code tabs start in (`claude_code.workdir`). The tab gets a token of its own from `claude_code.issue_env()` in the child's environment as `FORMLIT_INAPP_TOKEN` (`FORMLIT_MCP_URL` is already there from `terminal.base_env`). The token is never on the command line, a plain `terminal.open` tab gets none, and `revoke` ends it when the tab closes (`Session.on_close`); a restart keeps the tab's token. `TOKENS` now maps a token to its private file or to None for a token that has no file. A missing program answers 400 with "... is not installed. Install it with: ..." and any other kind is refused by the enum.

So that the program can reach formlit with that token: Codex is started with two `-c` overrides, `mcp_servers.formlit_tab.url` and `mcp_servers.formlit_tab.env_http_headers = {"x-formlit-inapp" = "FORMLIT_INAPP_TOKEN"}` (the variable's name, not its value; no file is written, because a `CODEX_HOME` per tab would lose the person's sign-in). For Cursor, `cursor_config` writes `.cursor/mcp.json` in the tab's folder, mode 0600, with `mcpServers.formlit_tab = {url, headers: {"x-formlit-inapp": "${env:FORMLIT_INAPP_TOKEN}"}}`; other entries of an existing file are kept and a file that does not parse is left alone. The server is named `formlit_tab` so it cannot collide with the `formlit` entry `./formlit agents install` writes for the same programs.

Both commands are in the `terminal` group, which is window-only twice over (`commands.WINDOW_GROUPS` and `mcp.WINDOW_ONLY`), and they go through `POST /api/commands/{id}`, so the window key guards them. No REST route was added: formlit's guard lets every GET through without the key, and a GET status route would have been readable by any local caller. The registry is now 291 commands (README and the wiki's Agents page said 289).

A Codex or Cursor tab's calls show in `agents.status` `clients` under `INAPP_CLIENT` ("Claude Code in formlit") like every in-app token; naming them apart is left for the port.

Run on the same engine with stand-in `claude`, `codex` and `cursor-agent` scripts on its PATH: `terminal.agents` reported all three found, version 9.9.9, signed in true, true and false as the stand-ins said; each `terminal.openAgent` tab printed the stand-in's line, its token was in `/proc/<pid>/environ` and not in `ps -eo args` or `/proc/<pid>/cmdline`; the Codex stand-in received both overrides intact through the login shell; the Cursor file was 0600 and held the placeholder, not the token; a call to `/mcp` with the token ran unasked under Ask and was refused under Blocked; after `terminal.close` the same token was asked like any outside agent; a plain shell tab's environment had no token; restart 200. On a second engine without the stand-ins (port 33302, `PATH=/usr/bin:/bin`): Codex and Cursor not installed with their install lines, `terminal.openAgent` 400, and both commands refused through `run_command` under Allowed and without the window key. The real Claude Code on this machine (2.1.328) answered `auth status` with `loggedIn`. Not verified: the real Codex and Cursor programs, so their reading of the overrides and of `.cursor/mcp.json`, and the real wording of their status commands.

### app/routers/terminal_socket.py · attach, notice, outbound; app/engine/cmd_terminal.py · list_
- refers-to: app/routers/terminal_socket.py :: attach (control), notice, outbound; app/engine/cmd_terminal.py :: list_ (description)
- kind: feat
- logged: unreleased · 2026-11-19

The present window tells the exit notice from output by comparing a text frame with the exact string `{"type": "exit"}` (`frontend/src/ui/terminal-dock.ts`, `attach`) and writes every other frame into the terminal, a binary one included (it would print as "[object Blob]"). So the notice could not simply become a binary frame, and a second frame beside the text one would have been printed. Instead the socket takes an optional query value: `/api/terminal/{id}?ticket=...&control=binary`. With it, control messages are binary frames holding JSON with `type`, and program output stays in text frames: `{"type": "hello"}` is sent first on every attach (so a window always gets one frame, even from a live tab with nothing to replay), then the scrollback, then `{"type": "exit"}` when the program has ended or ends. Without it every frame is what it was.

`terminal.list` says in its description that the kinds are now shell, claude, codex and cursor and that the list is oldest first (`SESSIONS` is a dict filled in opening order; nothing changed in the code).

Run on the same engine: without `control` a shell tab's output and the text frame `{"type": "exit"}` arrived as before, on a live tab and on attach to a dead one; with `control=binary` the first frame was binary `hello`, output was text, and `exit` was binary, on a live tab that then exited and on attach to a dead one. `terminal.list`, `open`, `resize`, `restart` and `close`, `POST /api/window/ticket` (403 without the key) and `GET /api/mcp/status` answered as before.

Left as it is, for the port: `terminal.close` and `terminal.restart` answer 404 for an id the engine does not know (the contract asks for a 2xx on close), and `cols` and `rows` have a lower limit only.

### tests/test_dock_contract.py (new)
- refers-to: tests/test_dock_contract.py; app/engine/agents.py :: require, respond; app/engine/agent_programs.py; app/routers/terminal_socket.py :: attach
- kind: test
- logged: unreleased · 2026-11-19

Twelve tests, each written after the behaviour was seen on the engine run from source (the three entries above): the question's fields in the event and in `pending`; once runs one call and the next asks again; once needs its request and an ended request answers 409; an answer with a request leaves the other waiting call alone; `agents.withdrawn` on an answer and on expiry; the status of the three programs with stand-in scripts on PATH, and missing programs with their install lines; a Codex and a Cursor tab's token (in the environment, not in the arguments, let through under Ask, refused under Blocked, ended by close, absent from a shell tab; the Cursor file's mode and placeholder); the two commands refused without the window key and through `run_command`; the typed `hello` and `exit` frames with `control=binary` and the unchanged text notice without it. The stand-in tests are skipped on Windows (shell scripts). The file has its own helpers and its own reset fixture instead of importing another test file's.

Write routes walked by `test_every_write_route_needs_the_window_key`: 8 before and 8 after (no route was added; the two new commands go through `POST /api/commands/{id}`). Whole backend suite: 368 passed and 1 failed before (`test_selection_models.py::test_the_recommended_models_run_on_the_cpu_provider_only`, not touched here), 380 passed and the same 1 failed after.

### app/engine/claude_code.py · issue, argv; app/engine/cmd_chat.py · _argv
- refers-to: app/engine/claude_code.py :: issue, argv; app/engine/cmd_chat.py :: _argv; app/engine/agent_programs.py :: TAB_SERVER; tests/test_window_key.py; tests/test_dock_module.py
- kind: rationale
- logged: unreleased · 2026-11-19

The MCP entry the engine writes for its own Claude Code tabs and for Chat is now named `formlit_tab` (it was `formlit`), the name Codex and Cursor tabs already had, so it cannot be mistaken for the `formlit` entry an outside agent uses after `./formlit agents install` or the plugin; a person who has both sees both. `--allowedTools` follows as `mcp__formlit_tab` in the tab's and Chat's command lines; the two must change together, because Claude Code names tools by the entry. `setup/claude_launch.py` (`./formlit claude` in the person's own terminal) is not a tab and keeps `formlit`. Seen with a stand-in `claude` on the engine run from source: the tab's 0600 config file holds one entry named `formlit_tab`, a call with its token runs unasked under Ask and is refused under Blocked, and after the tab closes the file is gone and the same token is an outside caller that has to be allowed like any other. Not seen: the real Claude Code with the new name.

### app/engine/agents.py · require (gone); app/routers/mcp.py · call_tool, mcp
- refers-to: app/engine/agents.py :: require; app/routers/mcp.py :: call_tool, mcp; tests/test_dock_module.py
- kind: fix
- logged: unreleased · 2026-11-19

A caller that hung up while its question was showing left the question in the window until the time limit (120 s): the waiting loop only looked at the setting and the answers, and nothing told it the connection was gone, so the reason `closed` was never reached. `require` takes an optional `gone` (an awaitable test) and asks it at every poll; `mcp` passes the request's `is_disconnected`. A caller that is gone ends the wait at the next poll, the call is refused with the usual sentence (nobody reads it), and `agents.withdrawn` goes out with reason `closed`, so the dock's dialog closes unanswered and the setting stays as it was. Seen on the engine run from source: a socket closed one second into the wait, `pending` was empty at the next look and the stream carried `{"type":"agents.withdrawn","request":"r1","reason":"closed"}`; before the change the same dialog stayed until the limit.

### setup/agents.py · dock_module_drift, DOCK, DOCK_MODULE; tests/test_dock_module.py (new)
- refers-to: setup/agents.py :: dock_module_drift, sync, DOCK; tests/test_dock_module.py; frontend/src/dock/MANIFEST.json; agents/manifest.json
- kind: feature
- logged: unreleased · 2026-11-19

`frontend/src/dock/` is the family's shared dock module and is never edited or generated here (frontend log, #family-dock). `dock_module_drift` compares every file in the folder with the SHA-256 in the folder's own `MANIFEST.json`, names a file that is missing, extra or changed, and names a `.ts` file that imports anything other than `./...` or `@xterm/...` (the isolation rule: the module knows nothing of formlit). `sync --check` reports those names as drift; the plain sync stops with a sentence saying the folder is never written here. `DOCK` is the declared truth for `agents/manifest.json` and now says bottom and right, and chat, terminal, claude-code, codex, cursor: the truth lives in `frontend/src/dock-adapter.ts` (`tabs()` and the module's side switch). Five tests, written after each was seen: the folder matches and is 2.0.1; a changed, a foreign and a missing file are each named, in a temp copy; the manifest's dock block; a caller that is gone ends its question with reason `closed`; a Claude Code tab's entry name, mode, token while open, under Blocked and after close. Ran with the files they touch (`test_dock_module`, `test_window_key`, `test_dock_contract`, `test_f3_mcp`, `test_f2_consent`, `test_f1_guard`): 119 passed.

### tests/test_dock_module.py · the dock folder is module 2.1.0
- refers-to: tests/test_dock_module.py :: test_the_shared_dock_folder_is_the_one_its_manifest_describes; frontend/src/dock/MANIFEST.json
- kind: change
- logged: unreleased · 2026-11-19

`frontend/src/dock/` was replaced whole by module 2.1.0 (formvis commit 8bbdf61b; frontend log, #family-dock). `dock_module_drift` needed no change: it reads the folder's own `MANIFEST.json`, and `./formlit agents sync --check` is in step against the new one. The one test that states the version now expects it. Removed, for the record: `assert held["module"] == "dock" and held["version"] == "2.0.1"`.

## The family's agent finder (unreleased, after v0.52.0) {#agent-finder}

People start formlit from the Dock, the Finder or the Start menu, where a program gets the system's short program path and not the one a Terminal has. Claude Code, Codex and Cursor installed by Homebrew, npm or a version manager were then reported as not installed, and tabs and Chat failed to start. The family has one finder for this, written in FormVis as a file every Python engine copies unchanged.

### app/engine/agent_lookup.py (new, copied) · setup/agents.py · LOOKUP, LOOKUP_HASHES, lookup_problems, lookup, sync, install_claude
- refers-to: app/engine/agent_lookup.py (new, copied unchanged); setup/agents.py :: LOOKUP, LOOKUP_HASHES, lookup_problems, lookup, sync, install_claude; tests/test_dock_module.py :: test_the_shared_finder_matches_the_hash_recorded_for_its_version, test_the_check_names_the_shared_finder_edited_in_place_or_missing, test_the_shared_finder_imports_nothing_from_the_app
- kind: feat
- logged: unreleased · 2026-11-19

`agent_lookup.py` is FormVis's `backend/app/services/agent_lookup.py` at formvis commit 146dddd1, VERSION 1.0.0, 443 lines, SHA-256 `252ea9bb9419d4990f174f91914f09800497bc69e98f849f5643bbf4217cc3f3`, written out with `git show` and never edited here. It uses the standard library only and imports nothing from the app; everything of formlit's is passed in as arguments. It sits in `app/engine/` beside `agent_programs.py`, because that is where formlit keeps the code that finds and starts agent programs (FormVis keeps it in `app/services/`). It changes only as a whole new version with a new recorded hash.

The hash check. `LOOKUP_HASHES` is the family's record, one SHA-256 per VERSION of the file. `lookup_problems` reads the `VERSION = "..."` line, hashes the bytes and answers one sentence naming the file when it is missing or does not match. `sync` asks it first and, with or without `--check`, prints the sentence and exits 1 before it imports the engine: a missing finder would otherwise end in an import error that names nothing. The hash is of the bytes, so the file must be checked out with LF endings; `.gitattributes` already says `* text=auto eol=lf`. The hash is not in `frontend/src/dock/MANIFEST.json`, which belongs to the dock module.

`install_claude` (the `./formlit agents install` connect step) no longer asks `shutil.which("claude")`. `lookup()` loads the finder from its file, so the script still needs no engine; the step finds Claude Code the family's way (override variable `FORMLIT_CLAUDE_BIN`, the PATH, the known install folders, the person's shell PATH), asks `--version`, and runs `claude mcp get`, `remove` and `add` through `finder.run` in the finder's child environment. When Claude Code is not found or does not start, the line it prints is the finder's own sentence with the places it looked, followed by the command to run once it does. Removed, for the record: `claude = shutil.which("claude")`, `have = subprocess.run([claude, "mcp", "get", "formlit"], capture_output=True, text=True)`, `subprocess.run([claude, "mcp", "remove", "formlit", "--scope", "user"], capture_output=True)`, `subprocess.run([claude, "mcp", "add", "--scope", "user", "formlit", "--", LAUNCH, "mcp"], check=True, capture_output=True)`, `said.append(f"  the claude command is not installed here; once it is, run: claude mcp add --scope user formlit -- {LAUNCH} mcp")`, and `import subprocess`.

Seen before the tests were written, with an engine PATH of exactly `/usr/bin:/bin:/usr/sbin:/sbin`, a made-up home and a stand-in shell: `sync --check` in step on the repository; against a copy with one byte added to the finder, `sync` and `sync --check` each print the sentence and return 1, and with the file removed the missing sentence; `install --dry-run claude` with nothing installed prints the finder's sentence, and with a node-style stand-in under `~/.local/bin` it calls `claude mcp get formlit` (recorded by the stand-in) and prints the `mcp add` line. The real Claude Code was never started.

### app/engine/claude_code.py · agent_programs.py · cmd_chat.py · every lookup and every start goes through the finder
- refers-to: app/engine/claude_code.py :: KEEP_ENV, OVERRIDES, SHELL_WAIT, CHECK_WAIT, child_env, setting, otherwise, located, usable, said, cli, info, argv, open_; app/engine/agent_programs.py :: PROGRAMS, TABS, find, _say, _signed_in, report, open_agent; app/engine/cmd_chat.py :: _argv, _run, send; tests/test_dock_contract.py :: STAND_IN_SHELL, stand_ins, own_shell_and_home, none_found and the four tests after them
- kind: feat
- logged: unreleased · 2026-11-19

One helper, `claude_code.located(kind, fresh)`: `agent_lookup.find` with the person's setting, formlit's override variable and a 10 s wait for the shell, then `agent_lookup.check`, which asks `--version` in the child environment the way a tab starts the program. `usable(kind)` asks once more, fresh, when the first answer does not run. `said(found)` is the finder's sentence. Function names and what they return are as before, so nothing else changed shape.

- `setting(kind)` is the stored `claudeBin` for Claude Code (`""` when empty) and `None` for the others: formlit has a path setting for Claude Code only, and no setting or interface was added. For the same reason `otherwise(kind)` is "give its path in Preferences" for Claude Code and empty for Codex, Cursor and Antigravity; one constant for all four, as the family's wiring table has it, would promise a Preferences field formlit does not have.
- `OVERRIDES`: `FORMLIT_CLAUDE_BIN` (as before), and new names of the same kind, `FORMLIT_CODEX_BIN`, `FORMLIT_CURSOR_BIN`, `FORMLIT_ANTIGRAVITY_BIN`. An override must now be a program that can run; before, any text in `FORMLIT_CLAUDE_BIN` was taken.
- `child_env(path)` is `agent_lookup.child_env` over `terminal.base_env()`: the program's own folder first on PATH, then formlit's folder (as `base_env` adds it, not on Windows and not in a frozen engine), the person's shell PATH, the known install folders, the engine's PATH. That is what lets a program whose interpreter sits beside it start (`#!/usr/bin/env node` under nvm). `CLAUDE*` variables other than `KEEP_ENV` are left out as before; Codex and Cursor tabs now get the same environment, where they had `base_env()` whole.
- `cli()` is `located("claude").path`. `info()` is `agent_lookup.answer(...)` under the same 60 s cache: `installed` (true only when `--version` ran), `path`, `version`, and new beside them `finding` (`runs`, `broken`, `missing`), `how`, `looked`, `error`, `said`. A program that is found but does not start keeps its `path` and says why in `error`; before, `path` became null.
- `argv`, `cmd_chat._argv` and the tab line of `open_agent` are `agent_lookup.start_argv(cmd)`: the login shell with `exec` on macOS and Linux, the command itself on Windows with the command interpreter in front of a `.cmd` or `.bat`.
- `claudecode.open`, `chat.send` and `terminal.openAgent` refuse with the finder's sentence (`found["said"]`, `said(found)`), status 400 as before.
- `agent_programs.find(kind)` is `located(kind).path`. `_say` runs through `agent_lookup.run` in `child_env(path)`. `report` gives each program the finder's answer plus `signedIn`, `install` and `title`.
- Antigravity (`agy`) is the fourth row of `PROGRAMS`, so `terminal.agents` reports it like the others. Its `ask` is empty and `_signed_in` answers `None` for an empty `ask`: there is no status command, and `agy` with no arguments would open its interactive session. `TABS` stays `("codex", "cursor")` and `open_agent` refuses anything else: no Antigravity tab, label or MCP file. The command's `enum` already refused it; the description of `terminal.agents` still names three programs and was left, because it feeds generated references.

Removed code, for the record. From `claude_code.py`: `CANDIDATES = (".claude/local/claude", ".local/bin/claude", ".npm-global/bin/claude", ".bun/bin/claude", ".volta/bin/claude")`, `SYSTEM_PATHS = ("/opt/homebrew/bin/claude", "/usr/local/bin/claude", "/usr/bin/claude")`, `INSTALL = "Claude Code is not installed: install it from https://claude.com/claude-code, run claude once in a terminal to sign in, then open it here again"`, the whole of `_from_login_shell` (`subprocess.run(shell + ["-c", "command -v claude"], ...)`), the body of `cli` (`os.environ.get("FORMLIT_CLAUDE_BIN") or shutil.which("claude")`, then the two lists, then the login shell), the `subprocess.run([path, "--version"], ...)` of `info`, and `return terminal.login_shell() + ["-c", "exec " + shlex.join(cmd)]`. From `agent_programs.py`: the body of `find` (`shutil.which(binary, path=terminal.base_env().get("PATH"))`, then `command -v` in the login shell), `_version`, and `raise CommandError(f"{p['title']} is not installed. Install it with: {p['install']}", 400)`. From `cmd_chat.py`: `return cmd if os.name == "nt" else terminal.login_shell() + ["-c", "exec " + shlex.join(cmd)]` and `raise CommandError(claude_code.INSTALL, 400)`.

Seen on an engine of its own (port 4745, its own data folder, PATH exactly `/usr/bin:/bin:/usr/sbin:/sbin`, a made-up home, a stand-in shell, node-style stand-in programs with a stand-in `node` beside them; the real programs were never started): `terminal.agents` with all four under known folders (`how: folder`, version 1.2.3, Antigravity `signedIn: null`); the same four found only through the stand-in shell's PATH (`how: shell`); none anywhere (`finding: missing` with the list of places). `terminal.openAgent` for Codex, `claudecode.open` and `chat.send` each started the stand-in with its own folder first on PATH and the stand-in `node` found; with nothing installed each answered 400 with the sentence.

Tests, changed and added after that. `none_found` used to replace `terminal.login_shell`, which the lookup no longer calls; it and `stand_ins` now set a stand-in shell, a home of their own and an engine PATH of the stand-in folder plus `/usr/bin:/bin`, and replace `agent_lookup.system_folders` so the machine's own folders stay out. `test_one_call_reports_the_three_agent_programs` is now `..._the_four_...` and expects `antigravity` in the answer. `test_a_missing_program_comes_with_its_install_line` expected the words "not installed" in the refusal; it now expects the finder's sentence. Removed, for the record: `assert set(found) == {"claude", "codex", "cursor"}`, `assert reply.status_code == 400 and "not installed" in reply.json()["error"]`, `monkeypatch.setattr(agent_programs.terminal, "login_shell", lambda: ["/bin/sh", "-c", "exit 1", "--"])`, `monkeypatch.setenv("PATH", f"{folder}{os.pathsep}{os.environ.get('PATH', '')}")`. Two tests are new: a program outside the engine's PATH is found in a known folder or on the shell's PATH, and a tab starts a program whose interpreter sits beside it.

Not run by anyone: Windows (the registry read, `.cmd` and `.bat` names, `cmd.exe /c`), macOS, a fish shell, a real bash or zsh with real rc files, a frozen engine, and the real Claude Code, Codex, Cursor and Antigravity. No real install of `agy` has been seen.

### setup/claude_launch.py · lookup, main
- refers-to: setup/claude_launch.py :: lookup, main
- kind: change
- logged: unreleased · 2026-11-19

`formlit.bat claude` asked `shutil.which("claude")`. It now loads the finder from its file (`lookup()`, as `setup/agents.py` does), finds Claude Code with `find` and `check` (override variable `FORMLIT_CLAUDE_BIN`), prints the finder's sentence when it is not found or does not start, and starts it with `finder.start_argv(...)` in `finder.child_env(claude)`. The start had to move with the lookup: the first try kept `subprocess.call([claude, ...])` in the terminal's own environment, and a node-style stand-in found under `~/.local/bin` then passed the check and failed to start (`/usr/bin/env: 'node': No such file or directory`), because only the child environment has the program's folder on PATH. Removed, for the record: `claude = shutil.which("claude")`, `print("[formlit] Claude Code is not installed: https://claude.com/claude-code", file=sys.stderr)`, `return subprocess.call([claude, "--mcp-config", config(), "--allowedTools", "mcp__formlit", *argv])`, and `import shutil`.

Seen on Linux with the stand-ins (PATH `/usr/bin:/bin:/usr/sbin:/sbin`, a made-up home, a stand-in shell): `--print-config` prints the configuration when the stand-in is found; a start runs the stand-in with its folder first on PATH; with nothing installed the sentence goes to stderr and the script returns 1. No test was added: the script has none, and it is the Windows twin, where it was not run (a `claude.cmd` is started through `cmd.exe /c`, and the JSON configuration on that command line is the quoting risk the family's notes name). Left as it was: the `claude` case of the `formlit` shell script still asks `command -v claude`; it runs in the person's own terminal, and it is a shell script that cannot call the finder without starting Python first.

### tests/conftest.py · STAND_IN_SHELL, no_agent_programs_of_this_computer; tests/test_dock_module.py · the Claude Code tab test
- refers-to: tests/conftest.py :: STAND_IN_SHELL, the SHELL line of the sandbox block, no_agent_programs_of_this_computer; tests/test_dock_module.py :: test_a_claude_code_tab_has_its_own_entry_and_its_token_ends_with_the_tab
- kind: test
- logged: unreleased · 2026-11-19

Now that the engine asks the finder, a test that reaches a lookup could read the PATH of the login shell of whoever runs the suite and start that person's own agent program for its version. The suite must only ever start its stand-ins. Three things in `conftest.py` and one in the tab test see to it for a plain `pytest` on any computer: `SHELL` is a stand-in shell written into the sandbox when the suite starts (it adds only what `$HOME/.zprofile-path` and `$HOME/.zshrc-path` name, so no real profile is read; not on Windows, where the finder reads the registry and no test reaches it); `HOME` was already the sandbox; a session fixture replaces `agent_lookup.system_folders` with an empty list for the whole run; and the Claude Code tab test, the one lookup outside `test_dock_contract.py`, sets its engine PATH to `/usr/bin:/bin` and forgets kept answers. The fixtures of `test_dock_contract.py` already set their own PATH, shell and home. The stand-in shell's text is in both files; the copy in `test_dock_contract.py` was left in place.

Seen: the whole suite run with logging decoys named `claude`, `codex`, `cursor-agent` and `agy` first on the starting PATH, on the PATH of the starting shell and under the starting home's `~/.local/bin`: 390 passed and 1 failed as before, and the decoys' log had no line (one line in a control call made by hand). Every run of the suite and of the engine after the engine first called the finder was made with a made-up home, a stand-in shell and PATH `/usr/bin:/bin:/usr/sbin:/sbin`.

## Four agent programs (unreleased, after v0.52.0) {#four-agent-programs}

### app/engine/agent_lookup.py at 1.0.1 · setup/agents.py · LOOKUP_HASHES
- refers-to: app/engine/agent_lookup.py (copied unchanged, VERSION 1.0.1); setup/agents.py :: LOOKUP_HASHES; tests/test_dock_module.py :: test_the_check_names_the_shared_finder_edited_in_place_or_missing; tests/conftest.py :: the sandbox block; tests/test_dock_contract.py :: own_shell_and_home
- kind: change
- logged: unreleased · 2026-11-19

`agent_lookup.py` is now FormVis's file at formvis commit ddc893ae, VERSION 1.0.1, SHA-256 `62667f9b68b7d101e1896ce617240424e33b7e498c560bc79d45f0ab26c77d51`, written out with `git show` and never edited here. Against 1.0.0 two lines differ: the VERSION line, and `_last_line`, which leaves out a line holding "use -[v]S to pass options" when it picks the sentence a program that does not start said. `LOOKUP_HASHES` keeps the family's whole record, 1.0.0 and 1.0.1, so `lookup_problems` accepts either file as a whole and refuses anything else.

The test of the changed-in-place sentence named the version in its sentence; it reads `VERSION` from the file now, as the hash test beside it does, so the next version of the file changes no test.

The finder also reads `NPM_CONFIG_PREFIX`, `npm_config_prefix`, `PNPM_HOME`, `VOLTA_HOME`, `BUN_INSTALL` and `NVM_SYMLINK` as places where a program may be installed. A test that gives the finder a made-up home must not carry these in from the computer that runs the suite (the build machine sets `BUN_INSTALL`), so `conftest.py` drops them for the whole run beside the `FORMLIT_` variables, and `own_shell_and_home` drops them per test.

Seen: `setup/agents.py sync --check` answers "in step"; `test_dock_contract.py`, `test_dock_module.py` and `test_window_key.py`: 45 passed, run with logging decoys first on PATH.

### app/engine/agent_programs.py · the Antigravity tab
- refers-to: app/engine/agent_programs.py :: TABS, tab_folder, _tab_file, _tab_servers, _tab_replace, write_tab_entry, remove_tab_entry, agents_, open_agent; tests/test_dock_contract.py :: test_an_antigravity_tab_gets_its_entry_in_its_own_folder_and_loses_it_when_it_closes, test_a_tab_entry_that_is_not_this_tabs_is_left_alone; tests/test_dock_module.py :: test_the_shared_dock_folder_is_the_one_its_manifest_describes, test_the_manifest_says_where_the_dock_sits_and_what_it_offers
- kind: feat
- logged: unreleased · 2026-11-19

`terminal.openAgent` takes kind `antigravity` and starts `agy` the way it starts Codex and Cursor: found by the finder (`claude_code.usable`), started through `agent_lookup.start_argv` in `claude_code.child_env(path)` with the tab's own token in `FORMLIT_INAPP_TOKEN`. Antigravity reads its MCP servers from a file and not from its command line or its environment, so before the start `write_tab_entry` puts the entry `formlit_tab` (`serverUrl` and the header `x-formlit-inapp` with the tab's token) into `.agents/mcp_config.json` of the tab's working folder. Every other entry and key in that file is kept, the file is written beside itself and moved into place, and its mode is 0600. `remove_tab_entry` runs when the tab closes, or when the start fails, and takes the entry out only while it still carries this tab's token; the token is revoked as for the other kinds.

Decision, the working folder: formlit's Codex and Cursor tabs run in `claude_code.workdir()`, which is the folder the person chose in Preferences when they chose one, and the Cursor tab's file there names the token's variable and never the token. Antigravity's file has to hold the token itself, so the Antigravity tab runs in a folder of formlit's own, `agent-tabs/antigravity` under the data folder (`tab_folder`), as FormVis does. A token is never written into a folder of the person's. Two Antigravity tabs at once share that folder and the later one's entry wins; closing the earlier one leaves it. Blocked, Ask and Allowed mean for this tab what they mean for a Codex tab.

An `mcp_config.json` there that is not a JSON object with an object under `mcpServers` is left alone and the tab is not opened; the route answers with the engine's general failure and not with a sentence of its own. Not seen, so not tested.

Seen on an engine of its own through the real entry (`formlit_engine.py`, a data folder and a home under /tmp, logging stand-ins first on PATH, a stand-in shell): `terminal.agents` reports `antigravity` as `runs`, version 9.9.9, `signedIn` null; `terminal.openAgent {kind: antigravity}` answers kind `antigravity`, title Antigravity, cwd the tab folder; `terminal.read` shows the stand-in's banner with the token variable set; the file holds its seeded server and key beside `formlit_tab` at mode 0600; a call with the tab's token is served without a question under Ask; after `terminal.close` the file is exactly as seeded and a call with the dead token is asked about in the window like any outside agent's. Without `agy`: `missing` with the places looked in, and the open is refused with that sentence. The stand-in's own log: `agy --version` and one start. The real `agy` was never started and nobody has seen a real install.

Tests changed, and why: the dock folder test expected module 2.1.0 and now 2.2.0; the manifest test listed five tabs and now six.

### setup/agents.py · install_antigravity, _ours, DOCK
- refers-to: setup/agents.py :: the module text, DOCK, _ours, install_antigravity, main; agents/manifest.json (regenerated by `setup/agents.py sync`)
- kind: feat
- logged: unreleased · 2026-11-19

`./formlit agents install` takes `antigravity` as a fourth client and, with no client named, does all four. It writes the server `formlit` (`command` this folder's `formlit`, `args` `["mcp"]`) into `~/.gemini/config/mcp_config.json`, the file Google documents for the Antigravity IDE and CLI. Everything else in the file is kept; the file is backed up first and replaced whole. A server named `formlit` that formlit did not write (`_ours`: another program name or other arguments) is left alone and said. An unreadable file is left alone and said. Guides for earlier CLI versions name `~/.gemini/antigravity-cli/mcp_config.json`; when only that one exists it is said and left alone, and the documented path is written. The driving skill is not copied for Antigravity: no skills folder of its is documented.

Seen in a made-up home: the dry run; a write beside another server and another key, with a backup; "already in" on the second run; a foreign `formlit` entry left alone; the older file named; an unknown client refused with the four names and exit 2. `DOCK.tabs` gained `antigravity` and `sync` rewrote `agents/manifest.json`; `sync --check` answers "in step". No test was added for the install: the script's other install steps have none.

Correction to the body of commit dfe248e: it says 25 passed for `test_dock_contract.py` and `test_dock_module.py`; the run showed 24 passed.

### formlit_engine.py · the engine starts without output streams
- refers-to: formlit_engine.py :: the three lines after the imports
- kind: fix
- logged: unreleased · 2026-11-19

A Windows program built without a console starts with `sys.stdin`, `sys.stdout` and `sys.stderr` set to `None`. A tester's engine in another app of the family stopped at start for that reason, so every engine's entry now replaces a missing stream with the null device before anything of the app is imported, the way FormWeb's entry does. `formlit_engine.py` is the script the packaging freezes as the engine.

Seen on Linux, where closing the streams (`python formlit_engine.py >&- 2>&-`) also leaves the three as `None`: the entry as it was before this change stopped with exit code 1 and never answered `/api/health`; with the change it answers. Started normally it still prints uvicorn's log, before and after. Not run on Windows and not as a frozen engine. No test added: the suite's engine fixture starts uvicorn directly and not this entry.

### app/engine/claude_code.py · otherwise
- refers-to: app/engine/claude_code.py :: otherwise; tests/test_dock_contract.py :: test_a_missing_program_comes_with_its_install_line
- kind: feat
- logged: unreleased · 2026-11-20

Preferences now has a field for the Codex, Cursor and Antigravity programs beside the Claude Code one (frontend log, #prefs-four-programs), so the sentence for a program that is not found or does not start ends with "give its path in Preferences" for all four, not only for Claude Code. `otherwise` returns the clause for every kind the finder knows (`agent_lookup.PROGRAMS`) and nothing for any other. The test asserts the ending for Codex, Cursor and Antigravity as it did for Claude Code; `test_dock_contract.py` and `test_window_key.py` 43 passed.

### app/engine/agent_lookup.py at 1.0.2 · setup/agents.py · LOOKUP_HASHES
- refers-to: app/engine/agent_lookup.py :: start_argv, shim_target, cmd_words, CommandLineRefused; setup/agents.py :: LOOKUP_HASHES; tests/test_agent_start_windows.py
- kind: fix
- logged: unreleased · 2026-11-29

On Windows a `.cmd` or `.bat` program went through `cmd.exe /c`, which reads percent signs, double quotes, line breaks and its special characters in the words after it, so a Chat prompt or a Codex `-c` value did not arrive as written. `start_argv` now reads an npm style shim (`"%dp0%\...\cli.js" %*`) and starts the node beside it, or on PATH, with that script, or the `.exe` it names, with no command interpreter. Only a file that is not such a shim still goes through `cmd.exe /c`, and `cmd_words` refuses (`CommandLineRefused`, an `OSError`, so every caller's existing handling applies) control characters, `%` and `"` in any word, `&|<>^()!` in a word that will not be quoted, and a program path that would need quotes, since a quoted first word makes `/c` drop the first and last quote of the line. This file is the first 1.0.2; FormVis's copy of the finder needs the same file before the family copies it on; `LOOKUP_HASHES` keeps 1.0.0 and 1.0.1.

### app/output/export.py · app/services/catalog_io.py · owns_sidecar
- refers-to: app/output/export.py :: the original and DNG formats; app/services/catalog_io.py :: _copy_file; tests/test_shared_sidecars.py
- kind: fix
- logged: unreleased · 2026-11-29

Exporting an original, or a DNG whose metadata cannot go into the file, wrote `<stem>.xmp` in the export folder even when a raw file of the same name there owns it. Such a file now takes its metadata in the file (or keeps what it has), and the other sidecar stays. Exporting photos into a new catalog copies a sidecar only beside the photo that owns it, so a JPEG copied without its raw no longer takes the raw's settings with it.

### app/services/metadata.py · owns_sidecar, _sidecar_rank · app/services/xmpwrite.py · write · app/engine/cmd_library.py · save_metadata
- refers-to: app/services/metadata.py :: _sidecar_rank, owns_sidecar, own_sidecar; app/services/xmpwrite.py :: write; app/engine/cmd_library.py :: save_metadata; frontend/src/modules/shared/actions.ts :: act, photo.saveMetadata
- kind: fix
- logged: v0.64.2 · 2026-12-25

Only files that can hold XMP themselves (JPEG, TIFF, DNG) ever gave way to another file of the same name; a HEIC and the MOV of its Live Photo, or a raw and a PNG, both owned `IMG_7.xmp`, and the one saved last wiped the other's rating, title and develop settings. `_sidecar_rank` puts every kind in one order, so exactly one file of a name owns the sidecar: raw, then photos that cannot hold XMP, then video, then DNG, TIFF and JPEG, which have a place of their own. A JPEG still gives way to a video, as before: the video has nowhere else to go, and a sidecar it wrote earlier stays its own. The clip of a Live Photo can no longer save its metadata; `write` says so and suggests a rename. Save Metadata to Files goes on past a photo that cannot be saved and names it at the end, because one such clip in a selection had stopped the rest, and the window no longer says "Metadata saved" after an error.

### app/services/metadata.py · the location in XMP, _place_of, _place_attrs, placed, merge_xmp
- refers-to: app/services/metadata.py :: _GPS, GPS_FIELDS, _degrees, _place_of, _place_attrs, placed, parse_xmp, build_xmp, merge_xmp, probe; app/services/xmpwrite.py :: record_of, WATCH; app/engine/cmd_library.py :: read_metadata; app/output/encode.py :: xmp_packet
- kind: fix
- logged: v0.64.2 · 2026-12-25

A location set in the Map module marked the photo as changed, but `build_xmp` never wrote it and `parse_xmp` never read it, so saving cleared the badge and the place stayed in the catalog alone. Latitude and longitude are now written as XMP wants them (`48,6.000000N`, degrees and minutes), with altitude and direction; `_degrees` also reads seconds and the plain decimals of formlit's own older exports, whose packet now comes from the same place. On import and Read Metadata the XMP location wins over the one in EXIF, because EXIF keeps what the camera wrote; altitude and direction from EXIF stay only when the place is the same.

`fl:location` says whose the location is. `set`: formlit wrote it, so it may replace or remove it later. `removed`: the person took it away, so the camera's EXIF location does not come back on the next import. Without the mark, and with no location in the catalog, a location in an existing sidecar stays: earlier versions never read it, so the catalog cannot know that it was removed. A location the catalog did know (in the photo's `exif`) and that is gone from it counts as removed.

A removed location also leaves the EXIF of a JPEG, TIFF or DNG when its metadata is saved into the file (`output/location.py :: drop_camera_place`), because other programs read it there. Only the GPS directory goes, in place, so nothing else in the file moves. With sidecars chosen, or a sidecar already there, the file is not touched. The catalog keeps the camera's coordinates in `exif`, so Undo brings the place back, and the next save writes it as XMP.

### app/engine/agent_lookup.py at 1.1.0 · setup/agents.py · LOOKUP_HASHES
- refers-to: app/engine/agent_lookup.py :: plain_name, batch_file, shim_target, cmd_safe, start_argv, CommandLineRefused; setup/agents.py :: LOOKUP_HASHES; tests/test_agent_start_windows.py
- kind: fix
- logged: unreleased · 2026-11-29

`agent_lookup.py` is now FormVis's `backend/app/services/agent_lookup.py` at formvis commit 83ea8274, VERSION 1.1.0, SHA-256 `313fcd40541199c920314516026a0b225aeb4915e9a5dc26bf51d1ba05f1da8e`, copied byte for byte and never edited here, so the family has one Windows starter. It is built on 1.0.2: the program name is read the way Windows opens it (any letter case, trailing dots or spaces, a `::$DATA` stream name), pnpm and bun shims are followed as npm shims were, and through `cmd.exe` every word, the program path included, is refused when it holds `& | < > ^ ( ) ! % "` or a control character, as is a spaced program path holding `@` or followed by an empty or spaced word. `cmd_words` is gone; nothing in formlit called it. No formlit wrapper duplicated the hardening, so nothing else changed. `LOOKUP_HASHES` keeps 1.0.0 to 1.0.2 and adds 1.1.0. Three tests are new: a shim named in any letter case, with trailing dots or spaces or a stream name, is followed; a pnpm shim starts its script with the node beside it; a spaced program path followed by an empty or spaced word is refused.

### setup/notices.py, setup/notices_text.py, setup/notices_crates.py · routers/system.py · core/config.py · THIRD-PARTY-NOTICES.txt
- refers-to: setup/notices.py :: generate, check, requirement_roots, root_extras, bootloader_section, data_sections, ffmpeg_section; setup/notices_text.py :: render, parse; setup/notices_crates.py :: locked_crates, describe; app/routers/system.py :: notices; app/core/config.py :: notices_path; setup/freeze_backend, setup/freeze_backend.bat; src-tauri/tauri.conf.json :: bundle.resources; tests/test_notices.py
- kind: feat
- logged: unreleased · 2026-11-29

NOTICE.md says what each component is and why it is there; THIRD-PARTY-NOTICES.txt at the repository root now holds the full licence texts (copyright lines, conditions and disclaimers) of what ships, following FormDAM's generator. `python3 setup/notices.py` writes it. Python: the names in requirements.txt and requirements_macos.txt and everything they require, markers evaluated for macOS, Linux and Windows at Python 3.12 with the union taken, a root's own extras followed (uvicorn[standard] brings uvloop, httptools, websockets, watchfiles, python-dotenv and PyYAML) and other extras left out; pillow-heif is left out because the freeze excludes it. A pin counts only on a line without a marker, so the Intel Mac lines do not override the main pins. Each package carries every licence, copying, notice or authors file its distribution lists, including a licenses folder (rawpy carries LibRaw's that way), and the interpreter's LICENSE.txt is the runtime section. A package needed on another platform and not installed here keeps its section from the previous file and is named on stderr; `--extra-site DIR` reads metadata from unpacked wheels of another platform after this environment (the first file took pywinpty, pywin32-ctypes, jeepney, SecretStorage and PyInstaller that way). PyInstaller 6.22.3, pinned in requirements_desktop.txt, is a bootloader section: only its bootloader and runtime code ship, under its exception. JavaScript: the packages package-lock.json does not mark dev, with the licence files from node_modules. Rust: every crate Cargo.lock reaches from formlit, licence and repository from `cargo metadata --locked` (`--offline` passes it on) or the registry cache, with a note for a crate that carries no licence file or is not in the cache. Data: the Liberation fonts and the Lensfun database in shared/ with their licence files, and the demo credits. Binaries: the ffmpeg build the engine downloads, referenced by its formai-binaries release, which carries its own notices, the LGPL-2.1 text and the source. Identical texts are printed once at the end and referred to by number; bodies are written with one final newline, so the file reads back to the same text and two runs give the same bytes.

`--check` fails when a pinned Python package is listed at another version, a shipped Python package, npm package, crate, the bootloader pin, a data set or the ffmpeg release has no section, a section no longer ships, or a shipped data licence file differs from its text in the file. It runs in CI after the test job's pytest. The engine serves the file as text at `GET /api/notices` (404 when absent, capped at 16 MB); `config.notices_path()` is the frozen engine's resource folder, where both freeze scripts now add the file, or the repository root. The installers carry it as a bundle resource beside LICENSE and NOTICE.md. Six tests: the route serves the file, a missing file is a 404, the check passes on this tree, it names a removed npm and Python section, it names a changed data licence file, and the file reads back as written.

## Form suite 0.58.0 {#form-suite-0-58-0}

### app/engine/agent_lookup.py at 1.2.0 · setup/agents.py · LOOKUP_HASHES
- refers-to: app/engine/agent_lookup.py :: PROGRAMS, install_argv, short_name, start_argv; setup/agents.py :: LOOKUP_HASHES; tests/test_agent_start_windows.py; tests/test_dock_module.py :: test_the_shared_finder_imports_nothing_from_the_app
- kind: feat
- logged: v0.58.0 · 2026-12-11

`agent_lookup.py` is the family's finder 1.2.0, SHA-256 `83cce4f6826747d70ade7f0340e69602187ca27b8e386e0f913ac06b5bfd911b`, copied byte for byte. It adds Grok Build (`grok`, setting `grokBin`, folders `~/.grok/bin`, `%USERPROFILE%\.grok\bin` and `%LOCALAPPDATA%\Programs\grok`) with the maker's install lines, Cursor's Windows install line, `install_argv` (PowerShell on Windows, the login shell elsewhere), and `short_name`: when a .cmd or .bat goes through cmd.exe and its path and another word both hold a space, the words that name a file or folder are retried by their 8.3 short names before anything is refused. `LOOKUP_HASHES` keeps 1.0.0 to 1.1.0 and adds 1.2.0. The finder now imports `ctypes` (standard library) for the short names, so the imports test names it. On a Windows runner a spaced program path followed by a spaced or empty word now starts by its short name, so the two tests that expected a refusal there expect the refusal only when the volume keeps no short name, and otherwise the started words with the short name.

### app/engine/agent_programs.py · claude_code.py · core/prefs.py · core/seal.py · the Grok tab
- refers-to: app/engine/agent_programs.py :: PROGRAMS, TABS, OWN_FOLDER, _tab_file, _tab_entry, write_tab_entry, remove_tab_entry, open_agent; app/engine/claude_code.py :: OVERRIDES; app/core/prefs.py :: DEFAULTS; app/core/seal.py :: PATHS, LATER; app/routers/mcp.py :: PERSON_PREFS; app/engine/commands.py :: WINDOW_PREFS; tests/test_dock_contract.py; tests/test_window_key.py
- kind: feat
- logged: v0.58.0 · 2026-12-11

Grok Build (`grok`) is the fifth program `terminal.agents` reports and `terminal.openAgent` starts. Grok reads a project's `.mcp.json` in Claude Code's format, so its tab works the way the Antigravity tab does: it starts in a folder of its own (`agent-tabs/grok` in the data folder) whose `.mcp.json` gets the `formlit_tab` entry (`type` http, the engine's `/mcp` URL and the tab's own token in the `x-formlit-inapp` header), written mode 0600 by replacement with every other entry and key kept, and taken out when the tab closes, only when the entry still holds that tab's token. `write_tab_entry` and `remove_tab_entry` take the kind, Antigravity by default, so the Antigravity file and its `serverUrl` entry are unchanged. `FORMLIT_GROK_BIN` overrides the path like the other four. `grokBin` is a person-only setting like the other program paths: it is in the defaults, refused to outside agents (`PERSON_PREFS`, `WINDOW_PREFS`) and sealed (`PATHS`, `LATER`, so a seal written before 0.58.0 stays whole while the field is empty).

### app/engine/claude_code.py · cmd_chat.py · agent_programs.py · setup/claude_launch.py · Windows starts
- refers-to: app/engine/claude_code.py :: FILES, BESIDE, PASTE, revoke, note_file, beside, windows_words, type_when_ready, argv, launch, open_; app/engine/cmd_chat.py :: _argv, _launch, _run; app/engine/agent_programs.py :: tab_command; setup/claude_launch.py :: main
- kind: fix
- logged: v0.58.0 · 2026-12-11

What was wrong: `NOTE` was passed with `--append-system-prompt`. When `claude` is a .cmd or .bat the finder cannot follow to its script, the starter runs it through cmd.exe and refuses a word holding quotes, brackets or `%`, so the Claude Code tab and Chat could not start at all on such a Windows computer; a first prompt with those characters was refused the same way. Codex's two `-c` values held double quotes and were refused the same way. `formlit.bat claude` passed its MCP servers as inline JSON, full of double quotes.

What it does now, the formpdf way: the words are tried as before; when the starter refuses them on Windows, the note goes into a private file (mode 0600, `AgentTokens/note-*.txt`) passed with `--append-system-prompt-file`, the program, the MCP file and the note are given by their 8.3 short names (`agent_lookup.short_name`), and when a path still has a space the MCP file and note are copied into `.formlit-tab/` in the agent folder (the tab's working folder) and passed by relative path. If the tab's first prompt is still refused, the tab starts without it and `type_when_ready` types it as a bracketed paste once the screen has been still for 1.5 s (at most 45 s). Every file made for a token is removed with it in `revoke`, and `.formlit-tab/` with its last file. Chat takes the same note route. Codex's `-c` values are TOML literal strings in single quotes, which mean the same to Codex and hold nothing cmd.exe reads. `formlit.bat claude` writes its MCP servers to a private temporary file (mkstemp, 0600), passes the path and removes the file when Claude Code ends. Cursor, Antigravity and Grok pass their path alone and read their settings from files, so they need nothing more; a spaced program path is retried by short name inside the finder.

### app/engine/terminal.py · login_shell · the Terminal tab on Windows
- refers-to: app/engine/terminal.py :: login_shell, _spawn, open_session
- kind: fix
- logged: v0.58.0 · 2026-12-11

Read through for this release: the shell tab's command is the shell alone, with no word the app makes, and its folder goes to the pseudo terminal as its working folder (`PtyProcess.spawn(cwd=...)`, pywinpty on Windows), never through cmd.exe or a `cd` line, so a space, `&` or brackets in the path are not read by an interpreter. What changed: `COMSPEC` was used as it was, so a `COMSPEC` with quotes around it or naming a file that is gone left the tab dead. Now it is used when it names a file (quotes stripped), and otherwise `cmd.exe` from PATH, then PowerShell (`pwsh.exe`, `powershell.exe`).

### app/engine/cmd_chat.py · _argv, _launch, _run · the message on standard input
- refers-to: app/engine/cmd_chat.py :: _argv, _launch, _run
- kind: fix
- logged: v0.58.0 · 2026-12-11

Chat passed the person's message (with the window's context) as the last word after `--`. On Windows a message holding quotes, `&`, `%` or brackets was refused when `claude` went through cmd.exe, and any message was limited by the command line's length. `claude -p` with no prompt word reads the prompt from standard input, so the message now goes there: the process starts with `stdin=PIPE`, the text is written and the pipe closed at once; the command line holds only formlit's own words. A process that ends before reading it shows its error as before.

### app/engine/agent_programs.py · install_agent · terminal.py · open_session banner
- refers-to: app/engine/agent_programs.py :: PROGRAMS, TITLES, install_agent, _forget_when_done; app/engine/terminal.py :: open_session (banner)
- kind: feat
- logged: v0.58.0 · 2026-12-11

`terminal.installAgent {kind, cols, rows}` (window-only, as the whole `terminal` group is) opens a shell-kind tab titled "Install <Program>" in the home folder running `agent_lookup.install_argv(kind)`: PowerShell with the maker's line on Windows (an .exe, so no command interpreter reads it), the login shell with `-l -c` elsewhere. The line is written into the tab's scrollback first (`$ <line>`, the `banner` of `open_session`), so the person sees what runs; the record it returns carries `install`, the line. A second call while that tab is alive returns it. An unknown kind, or one with no line for this system, is a 400. When the tab ends or is closed, the finder's cache and both status caches are cleared, so the dock's next `agentStatus()` finds a program that was just installed and the dock opens it. Codex's and Cursor's install lines in `PROGRAMS` are now the finder's (Cursor had no Windows line). The engine has 292 commands; README and the wiki say so.

### src-tauri/windows/hooks.nsh · src-tauri/tauri.conf.json · bundle.windows.nsis.installerHooks
- refers-to: src-tauri/windows/hooks.nsh :: NSIS_HOOK_PREINSTALL, NSIS_HOOK_PREUNINSTALL; src-tauri/tauri.conf.json :: bundle.windows.nsis.installerHooks
- kind: fix
- logged: v0.58.0 · 2026-12-11

The Windows installer replaced or removed `formlit-engine.exe` (the `externalBin` sidecar) while a running engine held it open, which showed an error partway through an update or an uninstall. Both hooks now end every `formlit-engine.exe` and its children first (`"$SYSDIR\taskkill.exe" /F /T /IM formlit-engine.exe` through `nsExec::Exec`, exit code popped and ignored since there may be none running) and wait 800 ms for the file to be let go. Only the NSIS installer reads the hooks; the macOS and Linux bundles and their build settings are unchanged.

### src-tauri/src/system_wayland.rs · main.rs · main
- refers-to: src-tauri/src/system_wayland.rs :: use_system_wayland; src-tauri/src/main.rs :: main
- kind: fix
- logged: v0.58.0 · 2026-12-11

The Linux AppImage carries libwayland-client, -cursor, -egl and -server from the machine it was built on. The system's Mesa EGL driver loads libwayland-client too, on X11 as well, and on a newer system it needs the newer copy: with the bundled one found first, WebKitGTK stops at start with "Could not create default EGL display: EGL_BAD_PARAMETER". `system_wayland.rs` is the family's file (FormVis 2.10.1) with the variable and the message named for formlit: inside an AppImage, when the system has its own copies, the shell starts itself once more with them in `LD_PRELOAD` (the loader reads it only at start; the web view's processes inherit it). `FORMLIT_BUNDLED_WAYLAND=1` keeps the AppImage's own copies. It is called first in `main()`, before `reveal::mark_launch`, on Linux only; deb, rpm and Flatpak installs are not inside an AppImage and are not affected.

### src-tauri/src/desktop_entry.rs · main.rs · DESKTOP, desktop_entry_status, desktop_entry_set · build.rs · capabilities/default.json
- refers-to: src-tauri/src/desktop_entry.rs (the family's file, unchanged); src-tauri/src/main.rs :: DESKTOP, desktop_entry_status, desktop_entry_set, main; src-tauri/build.rs :: APP_COMMANDS; src-tauri/capabilities/default.json :: permissions
- kind: feat
- logged: v0.58.0 · 2026-12-11

An AppImage now adds itself to the applications menu the first time it starts, with its icons, and keeps the entry pointing at the AppImage when the file moves; deb and rpm install their own entry, so it does nothing there. `DESKTOP` names it `ai.nodemode.formlit` (the bundle identifier), FormLit, the catalogue summary and the categories `Graphics;Photography;RasterGraphics;`. `desktop_entry::sync` runs in `setup`, on Linux only, which is after the Wayland restart in `main()`. The window asks `desktop_entry_status` and, on `added`, shows one notice with Remove; `desktop_entry_set(on)` turns it off (the entry and icons go, and a file in the config folder keeps the choice) or on again. On macOS and Windows both commands answer `{ "outcome": "none", "appimage": false, "enabled": false, "path": "" }`. Both are app commands in `build.rs` and allowed in the default capability, which covers the engine-served window.

### app/engine/claude_code.py · open_ · app/engine/terminal.py · Session.banner, restart · small fixes
- refers-to: app/engine/claude_code.py :: open_ (the running tab); app/engine/terminal.py :: Session.banner, open_session, restart
- kind: fix
- logged: v0.58.0 · 2026-12-11

A prompt sent to an already running Claude Code tab (Ask in the dock with a tab open) was typed as it is with Enter after it, so a prompt of several lines was sent at its first line break and the rest typed as further messages. It is now a bracketed paste followed by Enter, as `type_when_ready` types a first message. Restarting an Install tab cleared the `$ <line>` it shows above the installer's output; the banner is kept on the session and written again after the screen is cleared.

## Grok Build in agents install (v0.59.0) {#grok-install}

### setup/agents.py · install_grok, _grok_spans, _toml_path, main
- refers-to: setup/agents.py :: the module text, install_grok, _grok_spans, _toml_path, main (the client list)
- kind: feat
- logged: v0.59.0 · 2026-12-11

`./formlit agents install` takes `grok` as a fifth client and, with no client named, does all five. It writes `[mcp_servers.formlit]` (`command` this folder's `formlit`, `args` `["mcp"]`, `enabled` true) into Grok Build's user file, `~/.grok/config.toml`, or `$GROK_HOME/config.toml` when `GROK_HOME` is set (xai-org/grok-build docs, `07-mcp-servers.md`). The file is read with the standard library's `tomllib` (Python 3.12 is the floor). Only formlit's table and its sub-tables (`[mcp_servers.formlit.env]` and the like) are replaced, at the place the first of them stood; every other line, comment and table is kept as written, and a file with no formlit table gets it appended. Before writing, the new text is parsed again and must equal the old settings with only `mcp_servers.formlit` changed; when it does not (formlit's server kept as dotted keys or an inline table, or a header inside a multi-line string), the file is left alone and said. A file that does not parse, or whose `mcp_servers` is not a table, is left alone and said; a server named `formlit` that formlit did not write (`_ours`) is left alone and said. The file is backed up first (`_backup`, `.bak-<time>` beside it) and replaced through a `.part-<pid>` file and `os.replace`, as Antigravity's is. The driving skill is not copied for Grok: no user skills folder of its is documented. formlit has no uninstall or status for any client, so Grok gets none either.

Seen in made-up homes: a new file; a file with a comment, a top-level key, another server, formlit's old table with an `env` sub-table and a later `[ui]` table (only formlit's lines changed, the backup written); "already in" on the second run; a foreign `formlit` left alone; dotted-key `formlit` left alone; an unparsable file left alone; `GROK_HOME` honoured, with and without `--dry-run`; an unknown client refused with the five names and exit 2. No test was added: the script's other install steps have none.

## The engine stopped on a Mac when a photo was cropped (v0.60.1) {#workqueue-crash}

Reported by email with formlit-engine.log from an M1 MacBook Pro (macOS current, FormLit from FormPortal): cropping a photo was not applied, the status bar said "Engine offline · reconnecting", and from then on every start ended the same way once Develop opened. The log had no error at all: three sessions stop in the middle of opening Develop on photo 1 (`develop.get`, `/render` twice in the same millisecond, `lens.makers`, `lens.models`), with no "the app that started this engine is gone" line, which is a process ending in native code.

### app/develop/geometry.py · _sample_affine, _sample_warp · pool.LOCK
- refers-to: app/develop/geometry.py :: Frame._sample_affine, Frame._sample_warp
- kind: fix
- logged: v0.60.1 · 2026-12-14

numba's macOS wheels carry neither OpenMP nor TBB, so a Mac runs parallel kernels on the workqueue threading layer, which prints "Concurrent access has been detected" and aborts the process when two Python threads launch `parallel=True` kernels at once. 0.3.0 put the finish kernel (`kernel._run`) and the DCP table under `pool.LOCK` for this reason; the three geometry kernels, `_maps` (lens and perspective), `_blank_affine` (the edges a rotated crop uncovers) and `_finish`, were left outside it, and the window renders a preview and a region at the same time. Each launch now takes `pool.LOCK` (an RLock, so a caller already holding it is fine); the OpenCV remaps between them stay outside. Reproduced here with `NUMBA_THREADING_LAYER=workqueue`: four threads rendering a photo with a rotated crop through `routers.photos.render` abort with exit 134 on 0.60.0 and run for 20 seconds without an error with the lock. Every `parallel=True` kernel in the engine (`kernel._run`, `dcp_kernel.table`, and these three) is now launched under the lock; a new one must be too.

### app/core/runtime.py · keep_crashes · formlit_engine.py serve · app/engine/boot.py _warm
- refers-to: app/core/runtime.py :: keep_crashes · formlit_engine.py :: serve · app/engine/boot.py :: _warm
- kind: fix
- logged: v0.60.1 · 2026-12-14

`faulthandler` writes every thread's Python stack to `Logs/formlit-engine-crash.log` on SIGSEGV, SIGABRT, SIGBUS, SIGFPE or SIGILL, after a header line with the pid and start time; the file starts again past 1 MB. The C-level message numba prints goes to stderr, which the desktop shell reads only until the engine has its port, so the stack is what survives. The warm-up logs the threading layer and thread count. CI now runs the engine tests and the window smoke on `NUMBA_THREADING_LAYER=workqueue`, the layer a Mac has, so an unlocked parallel kernel fails there.

### src-tauri/src/main.rs · app_restart · build.rs · capabilities/default.json
- refers-to: src-tauri/src/main.rs :: app_restart · src-tauri/build.rs :: APP_COMMANDS · src-tauri/capabilities/default.json
- kind: feat
- logged: v0.60.1 · 2026-12-14

The window's Restart FormLit calls `app_restart`, which ends the engine child (`kill_backend`) and restarts the app; the shell still does not restart an engine by itself while the app runs, because the new engine would have a new window key that the open window does not have. `permissions/autogenerated/app_restart.toml` comes from the Tauri build step. `cargo check --locked` passed here with a placeholder engine binary.

## External drives on macOS, Windows and Linux (v0.60.0) {#external-drives}

Reported from the Discord: on a Mac with all work on an external drive, pointing installation, catalog creation or anything else at the drive only gave errors, with no access prompt. The causes found, each fixed below: an NTFS drive is read-only on macOS, and the error said only `[Errno 30] Read-only file system`; New Catalog took a typed path with a /Users placeholder and no browser; a catalog folder on exFAT holds `._name.fldb` AppleDouble files that `glob` picked first and SQLite refused as not a database; SQLite's write-ahead log is unreliable on FAT-family and network drives; a catalog that failed to open closed the working one first; the folder picker swallowed listing errors; the app's Info.plist gave macOS no reason for its removable-volume prompts; and npm cannot install on exFAT on macOS or Linux.

### app/services/drives.py · info, mounts, journal_mode, explain, check, plugged, moved_to, hidden_name
- refers-to: app/services/drives.py :: the module
- kind: feat
- logged: v0.60.0 · 2026-12-14

One place that knows the volume of any path, existing or not. Linux reads `/proc/self/mounts` (octal escapes such as `\040` decoded); macOS parses `/sbin/mount` (`dev on /path (fs, flags)`, read-only from `read-only`, network from a network type or no `local`), cached two seconds; the sealed system volume `/` is read-only on macOS, so a path that matches `/` takes `/System/Volumes/Data`'s row, where the firmlinked user data lives. Windows uses `GetVolumePathNameW`, `GetVolumeInformationW` (label, file system, `FILE_READ_ONLY_VOLUME`, serial) and `GetDriveTypeW`, after `SetErrorMode(SEM_FAILCRITICALERRORS | SEM_NOOPENFILEERRORBOX)` so an empty card reader or a dropped network drive cannot open a "no disk" box on behalf of a windowless engine. A path under `/Volumes/[name]`, `/media/[user]/[name]` or `/run/media/[user]/[name]` whose mount point is not mounted is reported offline with the volume's name, so the sentence can say "The drive T7 is not connected" instead of "No such file".

`journal_mode` keeps WAL only where shared memory is dependable: apfs, hfs, ext2 to ext4, xfs, btrfs, zfs, f2fs, tmpfs, overlay, bcachefs, jfs, and NTFS or ReFS on Windows; FAT-family (exfat, msdos, vfat) and network types get DELETE. An unknown type keeps WAL, with DELETE as the fallback when SQLite refuses.

`explain` turns an OSError into one sentence per system: not connected; Windows not ready (21, 1005) and network path (53, 64, 67, 1222); read-only, with NTFS on a Mac (read but not write, use APFS or exFAT), NTFS mounted read-only on Linux (Windows Fast Startup, ntfsfix), write-protected on Windows (19, SD lock switch); permission, with the macOS Privacy and Security path (Files and Folders, Removable Volumes or Network Volumes, or Full Disk Access; a source run asks for the terminal app), Windows Controlled folder access, and Linux root-owned /mnt mounts; full (ENOSPC, 39, 112); too long (ENAMETOOLONG, 206); names FAT refuses (123, EINVAL on FAT); missing; and I/O errors (EIO, 23, 1117).

`check` answers whether a folder can take a catalog, an export, copies or models: it writes and removes `.formlit-check-[hex]` in the folder, or in the deepest part of it that exists, so a folder about to be made is checked on the drive it will be made on. `plugged` is the one list of plugged-in drives (Windows letters from `GetLogicalDrives`; `/Volumes` on macOS; mount points only under `/media`, `/media/[user]`, `/run/media/[user]` and `/mnt` on Linux, so `/media/[user]` itself is not a drive). `moved_to` finds the plugged-in drives on which every top folder of an offline drive sits at the same relative place: macOS names a second same-named drive "T7 1", Windows hands out another letter, Linux mounts under the person's name. Tried here: the Linux table, a made-up macOS `mount` text (APFS boot and data, exFAT, NTFS read-only, SMB, a missing drive) and each sentence; the Windows calls were not run.

### app/routers/files.py · _roots, _mounted_volumes, _details, listing, _whole_drive, check
- refers-to: app/routers/files.py :: _roots, _mounted_volumes, _details, listing, _whole_drive, check
- kind: fix
- logged: v0.60.0 · 2026-12-14

`_roots` lists drives from `drives.plugged` and merges `_details` (label, file system, readOnly, network) after `_drive` or `_volume`, whose answers are unchanged because tests compare them whole. Before, Windows probed `A:` to `Z:` with `exists()`, which on some systems opens the no-disk box for an empty card slot, and Linux offered `/media/[user]` itself as a drive. `/list` turns typed `E:` into `E:\` (alone, `E:` means the folder E: was last in), answers a refused or unreachable folder with `drives.explain`, and carries `crumbs` from `Path.parents`, which are right for `/`, `E:\` and `\\server\share\`. `/check` is `drives.check` for the window.

### app/engine/catalog.py · Catalog.__init__ journal, adopt, reopen, notice · app/engine/boot.py · _restore_catalog, _open_catalog
- refers-to: app/engine/catalog.py :: Catalog.__init__, adopt, reopen, notice · app/engine/boot.py :: _restore_catalog, _open_catalog, start
- kind: fix
- logged: v0.60.0 · 2026-12-14

The catalog's journal comes from `drives.journal_mode` and is kept on `Catalog.journal` as SQLite reports it. `adopt` makes an already opened catalog current and only then closes the old one; `reopen` opens then adopts. At start, a last catalog whose drive is not connected, or one that raises on open, gives way to formlit's own catalog and sets `notice`, which `catalog.recent` hands the window once; a catalog switch clears it.

### app/engine/boot.py · _try_catalog, _open_catalog · app/engine/catalog.py · Catalog._prepare
- refers-to: app/engine/boot.py :: _try_catalog, _open_catalog; app/engine/catalog.py :: Catalog.__init__, _prepare
- kind: fix
- logged: v0.64.2 · 2026-12-25

When formlit's own catalog was the damaged one, the second try opened the same file, raised the same error, and the engine never started. It now opens a new catalog in the folder beside it (`Catalog 2/formlit 2.fldb`, then 3 and so on) and leaves the damaged one exactly where it was. It is not moved aside for a new file of the same name: previews, masks, faces and the search index lie in the catalog's folder under photo ids, so a new catalog there would show the old one's pictures and delete its Intelligent Previews one by one, and a repaired or restored file opens again in place. A damaged catalog is followed by the new one on later starts too (`prefs.catalog`), so what the person does there is not lost from sight; after any other failure (locked, no access, a full disk) the own catalog is tried again at the next start. Both are in Home's list. `_prepare` holds the rest of the constructor so that a file SQLite refuses is closed again; Windows keeps an open file from being repaired or deleted.

### app/engine/cmd_library.py · _switch_catalog, catalog.open, catalog.create, catalog.recent, _volume, tree movedTo, volume.reconnect, files.newFolder
- refers-to: app/engine/cmd_library.py :: _switch_catalog, catalog_open, catalog_create, catalog_recent, _volume, tree, volume_reconnect, files_new_folder
- kind: fix, feat
- logged: v0.60.0 · 2026-12-14

`_switch_catalog` opens the new catalog before it touches the environment, the caches or the session, so a refused catalog leaves everything as it was; OSError goes through `drives.explain`, and an sqlite3 error is explained by a write check of its folder or named as not a catalog or damaged. `catalog.open` refuses a drive that is not connected with a sentence and skips dot files (`._` AppleDouble) when given a folder. `catalog.create` checks the folder first and, when the open fails, removes the database, its `-wal`, `-shm` and `-journal`, and the folder it made, unless the new catalog did become current. `catalog.recent` adds `offline` (recent catalogs whose drive is not connected) and `notice`. On Windows a volume in the Folders panel carries the drive's label (`drives.info`) instead of Local Disk. `library.tree` gives an offline volume `movedTo`. `volume.reconnect` repoints each top folder of the offline mount to the same relative place under the new root in one undoable change ("Reconnect Drive"), then rechecks their photos; folders not found there stay as they were and are listed in `missing`. `files.newFolder` makes a folder for the picker after a write check; window only.

### app/engine/cmd_library.py · _switch_catalog, what the old catalog left in memory
- refers-to: app/engine/cmd_library.py :: _become_catalog; app/ai/semantic.py :: reset; app/services/previews.py :: source, rendered; app/core/signed_urls.py :: renew; app/routers/system.py :: _another_catalog
- kind: fix
- logged: v0.64.2 · 2026-12-25

Photo ids start at 1 in every catalog, so anything kept by id belongs to the wrong photo after a switch. Cleared now besides the decoded sources and stages: the Auto white balances, the search vectors, the previews being made (a request for photo 5 joined the old catalog's photo 5), the files watched after Edit In and the photo that Previous copies from. A decode that began before the switch no longer goes into the source cache, and `rendered` drops a picture whose catalog was closed meanwhile: its file name was chosen in the old catalog's Previews folder, but the photo was read from the new one, so the old catalog would have kept another photo's picture. The mask bitmap and Remove patch caches go by file path and stay, and so do copied settings: pasting them into another catalog is useful.

A thumbnail address is the same in two catalogs and is kept by the browser for good, within the fifteen minutes of its signature. `catalog.changed` therefore renews the signing key, before the event reaches the windows; they reload, fetch the new key and ask for every picture under a new address. The alternative, a catalog mark in the address made by the window, has to be known before Home shows its first picture.

### app/engine/commands.py · dispatch, WINDOW_IDS, WINDOW_PREFS · app/engine/tasks.py · start
- refers-to: app/engine/commands.py :: dispatch, WINDOW_IDS, WINDOW_PREFS · app/engine/tasks.py :: start.run
- kind: fix
- logged: v0.60.0 · 2026-12-14

A command that raises OSError (other than FileNotFoundError, which keeps its old text) answers 400 with `drives.explain`; an sqlite3 `OperationalError` about a readonly database is explained as a read-only catalog drive. Background tasks explain OSError the same way. `ai.modelsFolder` and `files.newFolder` are window only, and so is the `modelsFolder` preference.

### app/services/catalog_io.py · export_catalog, import_catalog
- refers-to: app/services/catalog_io.py :: export_catalog, import_catalog
- kind: fix
- logged: v0.60.0 · 2026-12-14

Export as Catalog checks its folder first. Import from Another Catalog skips dot files when given a folder, checks a copy destination, and opens the other catalog as `Path.as_uri() + "?mode=ro"`: the old `f"file:{p}?mode=ro"` cut a path at `#` or `?` and passed Windows backslashes into a URI.

### app/core/config.py · default_models_dir, models_dir · app/core/prefs.py · DEFAULTS modelsFolder · app/engine/cmd_ai.py · ai.modelsFolder · app/routers/system.py · capabilities
- refers-to: app/core/config.py :: default_models_dir, models_dir · app/core/prefs.py :: DEFAULTS · app/engine/cmd_ai.py :: ai_models_folder · app/routers/system.py :: capabilities
- kind: feat
- logged: v0.60.0 · 2026-12-14

`models_dir` is FORMLIT_MODELS_DIR, else the `modelsFolder` preference when its drive is connected, else the data folder's Models; an offline choice is never created on the main drive in its place. `ai.modelsFolder` refuses while a model installs and refuses a folder inside or around the current one, checks the target can be written, then moves each entry of the current folder in a task, copying when the move fails (Windows keeps a model in use open) and leaving entries already at the target; it clears the ONNX sessions first and stores the preference at the end, empty for the default folder. Capabilities report `modelsDir` and `modelsChosen`. Tried here with a made-up model and the lensfun folder, both ways.

### setup/lib.sh · fl_drive_check · setup/install_all · frontend/oc_install
- refers-to: setup/lib.sh :: fl_drive_check · setup/install_all · frontend/oc_install
- kind: fix
- logged: v0.60.0 · 2026-12-14

A source install reads this folder's drive through `drives.info` (only the standard library is needed, so it runs before the venv) and stops on a read-only drive, and on exFAT or FAT outside Windows, where npm cannot make the symbolic links of `node_modules/.bin`. On Windows npm writes `.cmd` shims there instead of links, so exFAT works.

### src-tauri/Info.plist
- refers-to: src-tauri/Info.plist
- kind: fix
- logged: v0.60.0 · 2026-12-14

Merged by the Tauri bundler into the app's Info.plist: NSRemovableVolumesUsageDescription, NSNetworkVolumesUsageDescription, NSDesktopFolderUsageDescription, NSDocumentsFolderUsageDescription and NSDownloadsFolderUsageDescription, so macOS's prompts for the engine (a sidecar, asked for in FormLit's name) carry a reason. Not checked on a Mac build here.

## Files with no entries {#no-entries}

No logged content at v0.1.0 for: `app/__init__.py`, `app/main.py`, `app/engine/events.py`, `app/engine/tasks.py`, `app/engine/query.py`, `app/engine/records.py`, `app/develop/settings.py`, `app/develop/geometry.py`, `app/develop/planes.py`, `app/develop/retouch.py`, `app/develop/colorops.py`, `app/develop/colour.py`, `app/develop/curves.py`, `app/develop/auto.py`, `app/develop/camera_look.py`, `app/develop/lensprofile.py`, `app/develop/fringe.py`, `app/develop/output.py`, `app/ai/models.py`, `app/ai/nets.py`, `app/ai/parts.py`, `app/ai/cull.py`, `app/ai/upright.py`, `app/ai/dng.py`, `app/output/icc.py`, `app/output/web.py`, `app/services/importer.py`, `app/services/metadata.py`, `app/services/xmp_presets.py`, `app/services/xmpwrite.py`, `app/services/xmpembed.py`, `app/services/rename.py`, `app/services/lensdb.py`, `app/services/watch.py`, `app/services/catalog_io.py`, and the remaining routers.
