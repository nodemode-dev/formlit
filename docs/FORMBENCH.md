# FormBench in formlit

FormBench, the Form family's parity bench, shows formlit's own window in a frame (its stage) and walks a tester through a feature: it asks the window to point at a control, then watches which commands the person runs. The window answers a small protocol over `postMessage`, and only when it was opened for a test. This page is formlit's side of that protocol (FormBench's test bridge, protocol 1).

## When the bridge is on

All three must hold, or formlit behaves exactly as without FormBench:

1. The window's address ends with `#formbench=<nonce>`, a 128-bit random value in 32 hex digits, new for every session. It can share the fragment with the window claim: `#claim=<code>&formbench=<nonce>`.
2. The window is in a frame (`window.parent !== window`). The second window (`?second`) never turns it on.
3. The first message that carries the nonce comes from a loopback or Tauri origin: `http://127.0.0.1:<port>`, `http://localhost:<port>`, `tauri://localhost`, `http://tauri.localhost` or `https://tauri.localhost`.

formlit removes `formbench=<nonce>` from the address with `history.replaceState` before anything else reads the fragment (no reload), keeping `claim=` for the window key. From the first valid message on it answers only that origin, ignores every message whose `nonce` differs or that does not come from its parent frame, and writes only to that origin.

## Messages

Request (FormBench to formlit): `{ "formbench": 1, "id": "<string>", "method": "<string>", "params": { ... }, "nonce": "<nonce>" }`

Reply: `{ "formbench": 1, "id": "<same>", "result": ... }` or `{ "formbench": 1, "id": "<same>", "error": { "code": <int>, "message": "<text>" } }`

Event (formlit to FormBench): `{ "formbench": 1, "event": "<name>", "data": { ... } }`

| Code | Meaning |
| --- | --- |
| -32601 | unknown method |
| -32602 | bad params |
| -32003 | not available in this formlit version (no such control) |

### bench.hello

`{ "nonce": "<nonce>" }` returns `{ "product": "formlit", "version": "0.64.1", "protocol": 1, "targets": 83 }`. `version` is the window's version.

### ui.targets

`{}` returns every control formlit can point at: `[{ "id", "command"?, "commands"?, "label", "where" }]`. `command` is present when the control runs exactly one engine command, and then equals `id`; when it runs more than one, `command` is left out and `commands` lists them; `where` is a plain path such as "Develop, Basic, Tone, Auto".

### ui.highlight

- `{ "target": "<id>" }` or `{ "command": "<engine command id>" }`, with an optional `"label"` shown beside the outline instead of the target's own label, returns `{ "shown": true, "target": "<id>" }`. A command finds the first target that runs it.
- When the control exists but neither it nor an anchor for it is on screen and formlit cannot bring it there without changing your layout, the answer is `{ "shown": false, "target": "<id>", "reason": "<text>" }` and nothing is drawn.
- `{ "clear": true }` removes the highlight and returns `{ "shown": false, "target": null }`.
- An unknown target or a command no control runs fails with -32003; neither `target` nor `command`, or a value that is not a string, fails with -32602.

formlit switches to the module that holds the control, opens the closed panels around it (without changing the panels you keep open), opens a Develop tool's options or the Library filter bar when the control lives there, and scrolls it into view. It only ever opens: it never closes a panel, tool or bar that is open and never changes the Library view, so it opens the filter bar only in Grid and a Develop tool only when no other tool is open. When it cannot, it outlines the nearest thing on screen instead: the button that opens the tool, the panel's head or the menu's title. The outline and its label are one layer in the window's overlay layer, above menus and dialogs and below toasts; it takes no clicks and nothing in the window is rebuilt to draw it. It follows the control while the window scrolls, resizes or panels move. A control inside a menu or a right-click menu is outlined on the menu's title or the panel's head until the person opens that menu, then on the row itself.

### command.ran (event)

`{ "command": "<engine command id>", "ok": true|false, "via": "window"|"shortcut"|"menu"|"agent", "at": "<ISO 8601 time>" }`, once for each engine command the window sends while the person is pressing (a pointer or a key held down) or within 1.5 seconds after they let go, while the bridge is on. A slider dragged for any length of time is reported when its value is saved after release.

- `via` is how the person got there: a click or key in the window (window), a keyboard shortcut (shortcut), the menu bar, a right-click menu or the macOS menu (menu), the Assistant running a command it was asked for (agent). formlit has no command palette, so `palette` is never sent.
- Only commands that change something are reported, plus a read when the person used the control whose target names it (typing in the filter bar reports `library.query`). Reads set off as a side effect (`develop.info`, `preset.list`, `library.query`, `photo.get`, the Assistant's own turns, every command the engine lists with `mutates: false`) and the file check on window focus are left out.
- Arguments are never sent: no paths, values or text.
- Not reported: background work nobody started (refreshes, previews) and agents working through formlit's MCP server, which run commands in the engine rather than in the window.

## Framing

The engine (`./formlit backend`, the desktop app) and the source-run servers (the dev server on 5390, the preview on 5391) send `Content-Security-Policy: frame-ancestors 'self' http://127.0.0.1:* http://localhost:* tauri://localhost http://tauri.localhost https://tauri.localhost`, so only loopback and Tauri pages may frame the window. They send no `X-Frame-Options`. A response that already has a CSP without `frame-ancestors` (the extension files) gets the directive added to it, and error answers carry it too. The engine lets a frame's navigation to the window's own files through from those pages (the desktop FormBench is cross-site to `http://127.0.0.1`); everything under `/api/` still needs the window's origin and key.

The framed window needs the window key like any browser window: start the engine with `FORMLIT_WINDOW_CLAIM_CODE=<code>` and open `http://127.0.0.1:<port>/#claim=<code>&formbench=<nonce>`. An engine hands its key to one window only, so a formlit that is already open with its own window cannot also be framed; FormBench starts its own engine for a test.

## Targets

A target id is the engine command id when the control runs exactly one command, otherwise `<area>.<control>`. Controls carry `data-formext-target="<id>"` (the attribute a later Form Extension Contract test mode will reuse); menu rows get it when the menu is built. Two engine commands in the parity data have no control in the window, only MCP tools and `./formlit cli`: `develop.autoWhiteBalance` and `library.checkMetadata`.

| Target | Command | Where |
| --- | --- | --- |
| `library.import` | `library.import` | Library, Import |
| `folder.synchronize` | `folder.synchronize` | Library menu, Synchronize Folder |
| `library.findMissing` | `library.findMissing` | Library menu, Find Missing Photos |
| `photo.relink` | `photo.relink` | Library menu, Locate Missing Photo |
| `library.buildSmartPreviews` | `library.buildSmartPreviews` | Library menu, Build Intelligent Previews |
| `autoImport.set` | `autoImport.set` | File menu, Auto Import Settings |
| `tether.start` | `tether.start` | File menu, Start Tethered Capture |
| `tether.capture` | `tether.capture` | Library, Tethered Capture bar, Shutter |
| `photo.saveMetadata` | `photo.saveMetadata` | Metadata menu, Save Metadata to Files |
| `photo.rate` | `photo.rate` | Library, Toolbar, Stars |
| `photo.flag` | `photo.flag` | Library, Toolbar, Pick |
| `photo.label` | `photo.label` | Library, Toolbar, Colour labels |
| `collection.create` | `collection.create` | Library, Collections, New Collection |
| `keyword.create` | `keyword.create` | Library, Keyword List, Create Keyword Tag |
| `keyword.merge` | `keyword.merge` | Library, Keyword List, right-click a keyword, Merge Into |
| `template.applyMetadata` | `template.applyMetadata` | Metadata menu, Apply Metadata Template |
| `stack.group` | `stack.group` | Photo menu, Group into Stack |
| `stack.auto` | `stack.auto` | Photo menu, Auto-Stack by Capture Time |
| `photo.virtualCopy` | `photo.virtualCopy` | Photo menu, Create Virtual Copy |
| `library.query` | `library.query` | Library, Filter Bar, Text |
| `library.facetColumns` | `library.facetColumns` | Library, Filter Bar, Metadata |
| `library.filterPresetSave` | `library.filterPresetSave` | Library, Filter Bar, Preset, Save Current Settings as New Preset |
| `photo.rename` | `photo.rename` | Metadata menu, Rename Photos |
| `photo.setCaptureTime` | `photo.setCaptureTime` | Metadata menu, Edit Capture Time |
| `ai.findFaces` | `ai.findFaces` | Library, People, Find Faces |
| `people.name` | `people.name` | Library, People, Unnamed |
| `people.confirm` | `people.confirm` | Library, People, Named |
| `gps.search` | `gps.search` | Map, Search |
| `gps.tracklog` | `gps.tracklog` | Map, Track Log, Load GPX |
| `location.save` | `location.save` | Map, Saved Locations, Save Location |
| `develop.before` | `develop.before` | Develop, Toolbar, Before and After |
| `develop.setBefore` | `develop.setBefore` | Develop menu, Copy After's Settings to Before |
| `develop.beforeToAfter` | `develop.beforeToAfter` | Develop menu, Copy Before's Settings to After |
| `develop.proofProfiles` | `develop.proofProfiles` | Develop, Toolbar, Soft Proofing |
| `develop.auto` | `develop.auto` | Develop, Basic, Tone, Auto |
| `develop.whiteBalancePick` | `develop.whiteBalancePick` | Develop, Toolbar, White Balance Selector |
| `develop.update` | `develop.update` | Develop, Basic |
| `develop.set` | `develop.set` | Library, Quick Develop |
| `develop.autoBw` | `develop.autoBw` | Develop, B&W, Auto |
| `preset.import` | `preset.import` | File menu, Import Develop Profiles and Presets |
| `preset.apply` | `preset.apply` | Develop, Presets |
| `preset.exportGroup` | `preset.exportGroup` | Develop, Presets, right-click a preset, Export Group |
| `develop.history` | `develop.history` | Develop, History |
| `develop.historyRestore` | `develop.historyRestore` | Develop, History, a step |
| `snapshot.create` | `snapshot.create` | Develop, Snapshots, New Snapshot |
| `develop.reset` | `develop.reset` | Develop, Reset |
| `develop.copy` | `develop.copy` | Develop, Copy |
| `develop.paste` | `develop.paste` | Develop, Paste |
| `develop.sync` | `develop.sync` | Develop, Sync |
| `develop.matchExposure` | `develop.matchExposure` | Develop menu, Match Total Exposures |
| `develop.noiseByIso` | `develop.noiseByIso` | Develop menu, Noise Reduction by ISO |
| `enhance.dialog` | ai.denoise, ai.superResolution | Photo menu, Enhance |
| `develop.lensProfile` | `develop.lensProfile` | Develop, Lens Corrections, Enable Profile Corrections |
| `develop.autoCa` | `develop.autoCa` | Develop, Lens Corrections, Remove Chromatic Aberration |
| `develop.upright` | `develop.upright` | Develop, Transform, Upright |
| `develop.uprightGuides` | `develop.uprightGuides` | Develop, Transform, Upright, Guided |
| `develop.autoStraighten` | `develop.autoStraighten` | Develop, Crop and Straighten, Auto Straighten |
| `develop.aiMask` | `develop.aiMask` | Develop, Masking, Create New Mask, Subject |
| `develop.aiPeople` | `develop.aiPeople` | Develop, Masking, Create New Mask, People |
| `develop.aiParts` | `develop.aiParts` | Develop, Masking, Create New Mask, People Parts |
| `develop.sampleDepth` | `develop.sampleDepth` | Develop, Masking, Create New Mask, Depth Range |
| `develop.addLayer` | `develop.addLayer` | Develop, Layers, New Layer |
| `develop.spotSource` | `develop.spotSource` | Develop, Healing, Mode, Heal |
| `develop.removeFill` | `develop.removeFill` | Develop, Healing, Mode, Remove |
| `develop.findDust` | `develop.findDust` | Develop, Healing, Distractions, Dust |
| `develop.removePeople` | `develop.removePeople` | Develop, Healing, Distractions, People |
| `ai.depth` | `ai.depth` | Develop, Lens Blur, Build Depth |
| `develop.lensBlurFocus` | `develop.lensBlurFocus` | Develop, Lens Blur, Focus and Refine |
| `ai.hdrMerge` | `ai.hdrMerge` | Photo menu, HDR Merge |
| `ai.panoMerge` | `ai.panoMerge` | Photo menu, Panorama Merge |
| `ai.hdrPanoMerge` | `ai.hdrPanoMerge` | Photo menu, HDR Panorama Merge |
| `cull.dialog` | cull.analyze, cull.apply | Library menu, Assisted Culling |
| `cull.groups` | `cull.groups` | Library, Toolbar, Cull |
| `export.run` | `export.run` | Library, Export |
| `print.layout` | `print.layout` | Print, Cells |
| `print.run` | `print.run` | Print, Print |
| `book.autoLayout` | `book.autoLayout` | Book, Auto Layout |
| `book.export` | `book.export` | Book, Export Book |
| `slideshow.export` | `slideshow.export` | Slideshow, Export Video |
| `web.export` | `web.export` | Web, Export |
| `publish.createService` | `publish.createService` | Library, Publish Services, Set Up Publish Service |
| `publish.run` | `publish.run` | Library, Publish Services, right-click a collection, Publish Now |
| `editIn.dialog` | photo.editIn, editIn.addApp | Photo menu, Edit In |
