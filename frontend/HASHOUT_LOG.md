# HASHOUT_LOG · frontend · formlit

Living log of all comment content, explainers, rationale, TODOs and removed code for the interface. Source files stay comment-free (vendored formvis files keep their upstream headers); everything else they would have said lives here, indexed. Read this first, then edit code surgically.

Current build version: v0.64.2
Last updated: 2026-12-25 · v0.64.2 List All in the import dialog, the notice after Delete from Disk, New Preset asks again when the name is taken, the real file types in intelligent collections, new sentences in 25 languages (keys21 to keys23). Before: 2026-12-23 · v0.64.1 right-click never opens the browser's menu (#browser-menu). Before: 2026-12-22 · v0.64.0 Home (#home), menu keys, one kind of list, the title bar's fit (#menu-keys), Preferences in two joined panels (#wired-prefs), the dock tour once (#dock-tour), arrow tabs on the side panels (#side-tabs). Before: 2026-12-18 · v0.63.0 the FormBench test bridge: targets, highlight, command.ran, framing by loopback and Tauri origins (#bench-bridge, #vite-config). Before: 2026-12-17 · after v0.61.1 Vite 8.3.8 for GHSA-p4f5-76q4-ffq7, no version change (#no-entries, package.json); 2026-12-15 · v0.61.0 the own titlebar, the macOS menu bar, Providers, the Assistant, the dock's new entries, the window on Android (#android-suite). Before: 2026-12-14 · v0.60.1 The engine stopped dialog with Restart FormLit (#engine-lost). Before: v0.60.0 external drives: the folder picker's drive names, New Folder and write check, Browse fields, Reconnect Drive, the AI models folder in Preferences (#external-drives). Before: 2026-11-17 · unreleased: Alt-held Sharpening views, Install Now for missing AI models (recommended or small and fast) and the learned denoiser, Update Lens Profiles with the database in use, removable Windows drives in Import, the new strings in 25 languages (keys17) (#review-gaps); camera roots in Import from feat/camera-import-profiles (#camera-import). Before: 2026-11-11 · v0.51.3 returning to the open photo in Develop cancels a switch still in progress (#v0-51-3). Before: 2026-11-10 · v0.51.2 the dev proxy follows FORMLIT_PORT; only the latest Develop photo switch takes effect; Cmd-click to deselect keeps the active photo; an emptied viewer shows the same photo again; the second window's slideshow timer stops when the mode changes; the desktop second window loads from the engine's origin; Develop tools and AI masks drop an answer for a photo that is no longer open (#v0-51-2). Before: 2026-11-10 · v0.51.1 no interface changes (the lockfile's root version field read 0.49.1 and now follows package.json; version string only). Before: 2026-11-09 · v0.51.0 the three demos open inside the app: Demos on the empty library, Help > Demos... and one Help item per demo, strings in 25 languages (#in-app-demos). Before: 2026-11-08 · v0.50.1 the desktop shell's objc2 and objc2-app-kit moved under `[target.'cfg(target_os = "macos")'.dependencies]` in src-tauri/Cargo.toml (FormVis's table): objc2 stops the build with a compile_error off Apple platforms, which failed the 0.50.0 Windows and Linux builds; every use in reveal.rs was already behind cfg(target_os = "macos") with a no-op twin, Cargo.lock needed no change, and cargo check passes on Linux here. Before: 2026-11-07 · v0.50.0 the extension host (host-bridge.ts vendored, extensions.ts, the Extensions menu and page, consent before the frame); v0.49.3 no changes to frontend/src beyond the version string (the demos in demo/ and demos/ import its modules and keep their own logs); v0.49.2 the splash page, the reveal handshake in dom.ts revealApp and the shell's splash window match formvis; v0.49.1 no changes to frontend/src beyond the version string (the demo's media pass is in demo/); v0.49.0 no changes to frontend/src beyond the version string (the offline demo in demo/ imports its modules and keeps its own log); 2026-11-05 · v0.48.0 no frontend changes (version string only); v0.47.9 no frontend changes (version string only); 2026-11-04 · v0.47.8 no frontend changes (version string only); v0.47.7 no frontend changes (README in the Form family template, Mackin's #6, merged with main); v0.47.6 the title bar and splash screen show the unified app icon (favicon.png); 2026-11-03 · v0.47.5 the About names NodeAgentc, Inc. and links the licence; 2026-10-31 · v0.47.4 no frontend changes (version string only); 2026-10-30 · v0.47.3 no frontend changes (version string only); 2026-10-26 · v0.47.2 the splash caption no longer shifts the mark (FB-110), the left Library panels reserve their empty and fixed rows (FB-111); 2026-10-24 · v0.46.6 About box credit "by nodemode.ai" (ui/about-dialog.ts: a third line in the intro's template, after the description so `q(intro, '.fl-about-line')` still finds the description first; translate="no", the owner's domain is never translated; built with the dialog, so nothing moves when it opens); v0.46.2 About box with Licences and notices (DNG notice), Intelligent Previews and Adaptable preset groups; v0.46.1 no window changes (releases move to formcompiler, version string only); v0.46.0 the app icon redrawn as a lens with iris and bokeh, in the mark, favicon and splash; v0.45.3 no window changes; v0.45.2 no window changes; v0.45.1 no window changes; v0.45.0 Depth Range pick by click, in 25 languages; v0.44.0 Keep Lines, Edge Snap, both in 25 languages, Remove-only rows hidden in Heal and Clone; v0.43.0 Show Control Maps, Same Surface, preset descriptions in all 25 languages; v0.42.2 preset names in all 25 languages, descriptions in 19; v0.42.1 preset names in 16 languages, descriptions in 7; v0.42.0 Export Group, zip import, Edge Range, Same Depth; v0.41.1 thumbnails sized before load, last cold-load shift gone; v0.41.0 no window changes; v0.40.0 Check My Style, reviewers' catalog, new strings in 25 languages; v0.39.0 PDF/X-1a option, Enhance-finish shift fixed to one resize, Develop terminology in 22 languages; v0.38.0 window exposure, SFTP, Sample from, Book Colour, terminology fixes in 12 languages; v0.37.0 People list and toast shifts fixed, plural forms in 25 languages, Send by FTP, Most picks; v0.36.0 Apply My Style, Largest spot, Shows rule, toasts stack on top, v0.36.0 strings in 25 languages; v0.35.1 no window changes; v0.35.0 the window in 26 languages, Language in Preferences, book printers; v0.34.1 translation catalogs for 25 languages (not wired yet); v0.34.0 Remove shadows option, Refresh fixed, Variations row shift fixed; v0.33.0 Flash and Window Blend in the Photo menu; v0.32.0 Retouch Skin in the Photo menu; v0.31.0 Describe filter, Relevance sort, Find Similar Photos; v0.30.2 no window changes; v0.30.1 no window changes; v0.30.0 proofing commands, client comments; v0.29.0 Astro Stack in the Photo menu; v0.28.0 Session panel and session commands; v0.27.0 Enhance names its denoiser; v0.26.3 Edit Edge Points, pending mask entry, Develop photo switch without shift; v0.26.2 no window changes; v0.26.1 Objects mask by click, two shifts logged; v0.26.0 Skin Tone and picker, picker drawer and slider thumb shifts fixed; v0.25.0 Focus Stack in the Photo menu; v0.24.0 the Layers panel and the layer editing target; v0.23.0 mask edge sliders, the Refine Edge Brush; v0.22.0 Code Replacements and Required Fields, the Metadata panel refresh fixed; v0.21.0 the Cull view, the Keywording suggestion shift fixed; v0.20.0 filmstrip collapse and top or bottom, hidden-row fix; v0.19.0 panel drag fix, chat Markdown, token meter and bridge, filmstrip resize, module show and hide; v0.18.0 workspaces, panel hide, reorder and solo, AI icons; v0.17.0 chat photo strips; v0.16.0 chat selection notes; v0.15.0 the Chat tab in the dock; v0.14.0 Claude Code in formlit section in Preferences; v0.13.0 the reference follows its edits, identity in Preferences; v0.12.0 Reference View, template lists in the import and rename dialogs; v0.11.0 template commands, keyword sets from the engine, export preset groups; v0.10.0 Refine Photos in the Library menu; v0.7.0 the terminal dock, Claude Code and the Ask line; v0.6.0 the AI agent access prompt and the Preferences AI agents section; v0.3.3 buttons follow state, shared shortcuts by module, panel header tools, toolbars that fit; v0.3.1 relative white balance; v0.3.0 view geometry, Navigator, dev font preloads

---

## Org-navi-map

```
frontend/
├── index.html                     theme boot before any stylesheet, then main.ts
├── vite.config.ts                 host false, port 5390 strict, preview 5391
├── package.json                   TypeScript, Vite, fonts, Tauri api
├── boot_frontend(.bat)            dev server
├── oc_install(.bat)               npm install
└── src/
    ├── main.ts                    entry: second window or the app
    ├── app.ts                     App: shell, modules, menus, command registration
    ├── version.ts                 VERSION
    ├── second.ts                  second window entry
    ├── second-modes.ts            second window Grid, Loupe, Compare, Survey, Slideshow
    ├── io/
    │   ├── api.ts                 engine client, command calls, errors
    │   └── events.ts              server-sent events subscription
    ├── state/
    │   ├── catalog.ts             folders, volumes, collections, keywords
    │   ├── library.ts             source, query result, selection
    │   └── develop.ts             develop session, patches, auto sync
    ├── modules/
    │   ├── index.ts               imports every module
    │   ├── registry.ts            registerModule, module order and keys
    │   ├── library/
    │   │   ├── index.ts           Library module: grid, loupe, compare, survey, toolbar
    │   │   ├── sources.ts         Catalog, Folders, Collections panels
    │   │   ├── folder-sync.ts     Synchronize Folder dialog
    │   │   ├── navigator.ts       Library Navigator panel
    │   │   ├── inspect.ts         Histogram, Quick Develop, Keywording, Keyword List, Metadata
    │   │   ├── keyword-list.ts    keyword context menu and editing
    │   │   ├── keyword-sets.ts    keyword sets and recent keywords
    │   │   ├── metadata-presets.ts metadata presets
    │   │   ├── painter.ts         the Painter
    │   │   ├── filterbar.ts       Text, Attribute and Metadata filters
    │   │   ├── smart.ts           smart collection rule editor
    │   │   ├── people.ts          People panel and view
    │   │   ├── face-regions.ts    face regions in the Loupe
    │   │   ├── importer.ts        Import dialog
    │   │   ├── publish.ts         Publish Services panel and service dialog
    │   │   ├── comments.ts        Comments panel for published photos
    │   │   └── video-player.ts    video playback and trim
    │   ├── develop/
    │   │   ├── index.ts           Develop module, commands, tool switching
    │   │   ├── view.ts            Develop view: renders, zoom, compare, overlays
    │   │   ├── panels.ts          right panels built from the control table
    │   │   ├── left.ts            Navigator, Presets, Snapshots, History
    │   │   ├── tools.ts           crop, spot, red eye, white balance, targeted adjustment, Upright
    │   │   ├── masks.ts           Masking drawer: masks, components, adjustments, Point Color, curve
    │   │   ├── curve.ts           point and parametric curve editor
    │   │   ├── wheel.ts           colour grading wheels
    │   │   ├── hdr.ts             HDR section in Basic
    │   │   ├── lensblur-tool.ts   focus picker and refine brushes
    │   │   ├── profile-browser.ts Profile Browser
    │   │   ├── preset-dialog.ts   New Develop Preset
    │   │   └── groups.ts          settings group names
    │   ├── output/
    │   │   ├── base.ts            OutputModule: templates, saved creations, forms
    │   │   ├── page.ts            PageView for print, book and slideshow pages
    │   │   ├── map.ts             Map module and tile map
    │   │   ├── book.ts            Book module
    │   │   ├── slideshow.ts       Slideshow module and Player
    │   │   ├── print.ts           Print module
    │   │   └── web.ts             Web module
    │   └── shared/
    │       ├── agent-consent.ts   AI agent access prompt: Allow, Not now, Block
    │       ├── terminal.ts        terminal dock and Claude Code commands, selection context
    │       ├── actions.ts         rating, flag, label, stack, rotate commands
    │       ├── catalog-commands.ts catalogs, previews, second window, shortcuts
    │       ├── export.ts          Export dialog
    │       ├── ai.ts              AI commands: enhance, merges, culling
    │       ├── merge-dialog.ts    merge and enhance dialogs
    │       ├── photo-dialogs.ts   rename, capture time, Edit In
    │       ├── tether.ts          tether bar and Live View
    │       ├── plugin-manager.ts  Plug-in Manager dialog
    │       └── tasks.ts           task completion helpers and output toasts
    ├── ui/
    │   ├── shell.ts               the frame, mounted once, with the dock row
    │   ├── terminal-dock.ts       xterm.js tabs over the engine's terminal WebSocket, Claude Code, Ask line
    │   ├── grid.ts                virtualized thumbnail grid
    │   ├── viewer.ts              loupe viewer with zoom
    │   ├── filmstrip.ts           filmstrip
    │   ├── thumbs.ts              thumbnail URLs and badges
    │   ├── histogram.ts           histogram with HDR zone
    │   ├── panel.ts               collapsible panel
    │   ├── tree.ts                keyed tree for folders, collections, keywords
    │   ├── slider.ts              slider control
    │   ├── form.ts                declarative form fields
    │   ├── askform.ts             form dialog
    │   ├── about-dialog.ts        About box, Licences and notices (DNG notice)
    │   ├── dialogs.ts             Dialog, confirm, prompt (vendored)
    │   ├── folder-picker.ts       engine-side folder browser
    │   ├── home.ts                Home: side panel, start card, recent photos, collections, demos
    │   ├── preferences.ts         Preferences dialog, with the AI agents section
    │   ├── menu.ts                menu bar and popup menus (vendored)
    │   ├── browser-menu.ts        no browser menu on right-click, except where text is typed (the family's file)
    │   ├── dropdown.ts            styled selects (vendored)
    │   ├── commands.ts            command registry and shortcuts
    │   ├── bench-bridge.ts        FormBench test bridge: postMessage, highlight layer, command.ran
    │   ├── bench-targets.ts       FormBench targets and the window commands that reach them
    │   ├── dom.ts                 zero-flash DOM helpers (vendored)
    │   ├── themes.ts              14 appearance profiles (vendored)
    │   ├── icons.ts, icons-lit.ts inline currentColor SVG icons
    │   ├── brand.ts               brand mark
    │   └── toast.ts               toasts (vendored)
    └── styles/
        ├── tokens.css, shell.css, panels.css, dialogs.css, light-mode.css, scrollbars.css, fonts.css   formvis Studio Dark (vendored)
        ├── lit-tokens.css         formlit's own colour and size tokens
        ├── lit-shell.css          title bar, module picker, filmstrip, status
        ├── lit-library.css        Library surfaces
        ├── lit-develop.css        Develop surfaces
        ├── lit-modules.css        output modules, pages, publish, comments, plug-ins
        ├── lit-bench.css          the FormBench highlight layer
        └── lit-dock.css           the terminal dock
```

---

## Table of contents

- [src/ui/bench-bridge.ts, src/ui/bench-targets.ts · the FormBench test bridge](#bench-bridge)
- [src/ui/dom.ts, themes.ts, dropdown.ts, dialogs.ts, menu.ts, toast.ts (vendored)](#ui-vendored)
- [src/ui/commands.ts](#ui-commands)
- [src/ui/histogram.ts](#ui-histogram)
- [src/modules/library/inspect.ts](#library-inspect)
- [src/modules/library/publish.ts](#library-publish)
- [src/modules/library/comments.ts](#library-comments)
- [src/modules/develop/curve.ts](#develop-curve)
- [src/modules/develop/masks.ts](#develop-masks)
- [src/modules/develop/view.ts](#develop-view)
- [src/modules/develop/tools.ts](#develop-tools)
- [src/modules/develop/profile-browser.ts](#develop-profile-browser)
- [src/modules/develop/panels.ts](#develop-panels)
- [src/modules/develop/left.ts](#develop-left)
- [src/modules/output/book.ts](#output-book)
- [src/modules/output/slideshow.ts](#output-slideshow)
- [src/modules/shared/plugin-manager.ts](#shared-plugin-manager)
- [src/modules/shared/agent-consent.ts](#shared-agent-consent)
- [src/ui/preferences.ts](#ui-preferences)
- [src/styles/lit-tokens.css](#styles-lit-tokens)
- [vite.config.ts](#vite-config)
- [src/ui/terminal-dock.ts, src/modules/shared/terminal.ts](#ui-terminal-dock)
- [src/ui/about-dialog.ts](#ui-about-dialog)
- [public/splash.html](#public-splash)
- [src/ui/tree.ts](#ui-tree)
- [src/modules/shared/extensions.ts, src/ui/host-bridge.ts, src/ui/shell.ts · the extension host](#shared-extensions)
- [Files with no entries](#no-entries)

---

## v0.64.1 · right-click never opens the browser's menu (2026-12-23) {#browser-menu}

- refers-to: src/ui/browser-menu.ts (the family's file, unchanged) :: keepsBrowserMenu, hideBrowserMenu; src/main.ts; public/splash.html; ../src-tauri/src/browser_menu.rs, ../src-tauri/src/main.rs :: open_main
- kind: fix

The window is a web page, so a right-click on anything without a menu of its own opened the browser's (Back, Refresh, Save as, Print). One listener on `document`, in the bubble phase, now cancels it; formlit's own menus open first and are not affected. main.ts is the entry of the main and the second window, so both have it; the splash page has the one line in its own script.

The menu stays only where text is typed. `closest("input")` alone would also keep it on sliders, checkboxes and colour swatches, so those types are named and left out. The terminal keeps it because xterm moves its text box under the pointer, so the menu there is Cut, Copy, Paste. Android is skipped: a long press there selects text and no browser menu exists.

The Web module's gallery preview and an extension's page are sandboxed frames of another origin, so the page cannot reach into them. In the desktop app the shell does it: `../src-tauri/src/browser_menu.rs` (the family's file, unchanged) runs the same rule in every frame of the window through `initialization_script_for_all_frames`. Nothing is written into the gallery, and the sandbox stays as it is. In a browser tab those two frames keep the browser's menu.

---

## v0.64.0 · Home (2026-12-22) {#home}

- refers-to: src/ui/home.ts (new) :: Home; src/styles/lit-home.css (new); src/app.ts :: HOME_STAYS, HOME_LEAVES, PLACE_KEY, goHome, leaveHome, showImport, toModule, start, onKey; src/ui/commands.ts :: onAsk; src/ui/shell.ts :: lightsOn; src/ui/preferences.ts :: homeStart; src/modules/library/importer.ts; src/modules/shared/catalog-commands.ts (catalog.changed); src/modules/shared/extensions.ts; src/ui/chat-pane.ts :: onPick; src/ui/titlebar-fit.ts
- kind: feature

Arranged as FormDeck's Home. It lies over the main row and the filmstrip, out of the grid's flow (absolute in a grid area), so nothing under it moves; those rows are `visibility: hidden` while it shows, which also takes them out of the Tab order.

Home is not a module. While it shows `App.module()` is empty, so every "go to the library first" check already in the code does the right thing, and the module that was open is deactivated like in any switch (Develop saves its pending edit).

Commands. Photo, Develop and Edit commands act on a selection nobody sees on Home, so they are off there (`Commands.gate`). Commands that need the panels (workspaces, sessions, new collections, extensions) go back to the last module first (`Commands.onAsk`). From the keyboard only the ones that stay or open a module run: Tab moves the focus instead of hiding panels.

First frame. `home.start` is asked for before the reveal and the window waits for it at most 2.5 s, as it does for the catalog; the panel's width is applied before anything is visible and never from a late answer. `formlit_place` in sessionStorage remembers Home or work for a reload; `catalog.changed` sets it to work, so a demo or a catalog opened from Home shows its photos. A new window has no such note and asks `homeAtStart`.

An import started from Home goes to All Photographs. Recent and Collections draw their cards when they are opened, so a start asks for five thumbnails and not sixty. "Home" in the folder pickers is the person's folder and is marked `translate="no"`, or it would take the page's name.

The title row's fit also counts a menu bar that is cut off: under 720 px a rule from FormVis lets it shrink, so the row never looked too wide and the menus were clipped to one.

Translations. `keys20.json` with all 25 languages in `locales20/`; the reviewer's export (`setup/i18n_review.py`) now reads tables 18 to 20 too.

### src/i18n/keys22.json, locales22, index.ts · the engine's sentences on location, offline originals and people
- refers-to: src/i18n/keys22.json; src/i18n/locales22/*.json; src/i18n/index.ts :: loaders22, initLanguage; setup/i18n_review.py :: PLAIN
- kind: feat
- logged: v0.64.2 · 2026-12-25

Four sentences the engine answers with (two of `location.py`, one of `render_photo`, one of `people_rename`), in all 25 languages. They reach the window as the second half of "{0} could not be exported: {1}", which looks up its parts. Intelligent Preview and offline are each catalog's own words. No native speaker has read them.

---

## v0.64.0 · menu keys, one kind of list, the title bar's fit (2026-12-21) {#menu-keys}

- refers-to: src/ui/menu-keys.ts (new) :: MenuBarKeys, standaloneKeys; src/ui/menu.ts :: PopupMenu (items, deepest, openSubAt, leave, subTop, focusBack), MenuBar; src/ui/dropdown.ts :: enhanceSelect; src/main.ts (enhanceAllSelects); src/ui/titlebar-fit.ts (new); src/styles/panels.css (.cv-menu-item), shell.css (.cv-menu-btn), lit-shell.css (.fl-titlebar[data-fit])
- kind: feature

The keyboard rules are FormVis's (Alt alone, Alt and a letter, F10, arrows, Home, End, Enter, Escape, Tab, first letters), in a file of their own that knows only a small interface, so menu.ts keeps its shape. Three differences: a command of formlit's that uses the same keys wins (`taken`); keys pressed in a terminal are the terminal's; focus always leaves a closed menu, also when there was nothing to give it back to. Right-click menus take the arrows and Escape too. The tick column is kept in every menu; `has-checks` is gone.

Every `<select>` now shows the app's own list (`enhanceAllSelects`, there since the fork from FormVis and never called). The list is put in the overlay root only while open and its outside listener lives as long, because formlit builds selects again and again (filter columns, smart rules). A list of more than 15 has a search field.

At the smallest window (1080 px) the title row was wider than the window: the name lay under File and focusing a button scrolled the whole page sideways. `fitTitlebar` measures and drops the catalog name, the app name, the module names and then the tools, all of which are in the menus; Preferences always stays; last, the menus scroll.

---

## v0.64.0 · Preferences in two joined panels (2026-12-21) {#wired-prefs}

- refers-to: src/ui/wired-dialog.ts (new) :: WiredDialog; src/styles/lit-prefs.css (new); src/ui/preferences.ts; src/ui/dialogs.ts :: Dialog.body (no longer readonly); src/ui/shell.ts (data-prefs-open)
- kind: feature

The family's settings window: section tabs on a floating rail, joined by a line to the window with one card a section. `section()` makes a tab and a card and points `body` at the card, so the rows are built by the same calls as before. Section order: Appearance, Metadata, Providers, AI agents, Claude Code in formlit, Engine, AI Models. Nothing is built on opening, on scrolling or on a section change; the line is redrawn at most once a frame and written only when it changed. Keys: `formlit_prefs_rail` (tabs folded), `formlit_prefs_spot` (where the window was dragged). `zoomOf` divides measured sizes when the interface size is a CSS zoom.

---

## v0.64.0 · the dock tour shows once; the window's own storage (2026-12-21) {#dock-tour}

- refers-to: src/dock-tour.ts (new); src/dock-adapter.ts (firstRun, tourClose); src/modules/shared/terminal.ts :: tourAgain; src/ui/preferences.ts (Agent dock tour); ../src-tauri/src/window_store.rs (new), main.rs, build.rs, capabilities/default.json
- kind: fix

The tour's flag was only in this address's localStorage and only set when the tour was finished, so it came back after closing the dock in the middle or when the engine had to take another port. It is now `dockTourSeen` in the engine's preferences, set the moment the tour starts. The shared dock module is untouched: `firstRun` is its last question before it starts the tour. Until the preferences have answered, the tour waits for the next opening. A flag from before is carried over.

`window_store.rs` is FormPath's: the shell keeps a copy of the main window's localStorage in `window-store.json` and puts it back before any page script, so theme, panel widths and layout survive a change of port. No secret is in localStorage (the window key is in sessionStorage; the gallery password is left out).

---

## v0.64.0 · arrow tabs and keys on the side panels (2026-12-21) {#side-tabs}

- refers-to: src/ui/shell.ts :: SHELL (.fl-edge), resizer, saveWidth, COL_MIN, COL_MAX, COL_COLLAPSE; src/styles/lit-shell.css (.fl-edge, .is-left-hidden, .is-right-hidden)
- kind: feature

A tab with an arrow at mid-height on each seam hides or shows that side; dragging a seam under 120 px hides the side and keeps its width; a double click resets the width; the seams take focus and answer to the arrows, Home, End and Enter. The tabs run the View menu's own commands. A width set by dragging is an inline value and won over `.is-left-hidden`, so a hidden side left its empty column; the hidden width is now `!important`.

Translations. The new strings of 0.64.0 are in `keys19.json` with all 25 languages in `locales19/`.

---

## src/ui/bench-bridge.ts, src/ui/bench-targets.ts · the FormBench test bridge {#bench-bridge}

- refers-to: src/ui/bench-bridge.ts :: captureBench, take, listen, attachBench, mount, markVia, reportCommand, QUIET, owns, onMessage, listed, highlight, visible, checked, reveal, anchor, follow; src/ui/bench-targets.ts :: BENCH_TARGETS, TOOLS, GRID, benchTargetFor; src/ui/commands.ts :: Commands.onBeforeRun; src/modules/library/filterbar.ts (data-formext-scope); src/ui/menu.ts :: MenuBar (data-menu); src/modules/library/inspect.ts (lib.quick, develop.set); src/main.ts (captureBench before loadWindowKey, attachBench after start); src/io/api.ts :: onCmd, cmd; src/app.ts :: onKey (markVia shortcut); src/ui/menu.ts :: PopupMenu.setItems (data-formext-target, markVia menu); src/ui/native-menu.ts :: run; src/ui/assistant.ts :: send (markVia agent); src/styles/lit-bench.css; src/styles/tokens.css :: --z-fl-bench; data-formext-target attributes in library/index.ts, sources.ts, inspect.ts, filterbar.ts, people.ts, publish.ts, shared/tether.ts, output/map.ts, book.ts, print.ts, slideshow.ts, web.ts, develop/index.ts, panels.ts, left.ts, layers.ts, tools.ts, masks.ts
- kind: explainer

FormBench (the family's parity bench) shows this window in an iframe and asks it, over `postMessage`, to point at a control and to say which commands the person ran. The protocol is CONTRACTS section 5 of the FormBench work; docs/FORMBENCH.md is formlit's side of it. The bridge is off unless three things hold: the address has `#formbench=<32 hex digits>`, the window has a parent frame, and the first message carrying that nonce comes from a loopback origin (`http://127.0.0.1:<port>`, `http://localhost:<port>`) or a Tauri origin (`tauri://localhost`, `http(s)://tauri.localhost`). After that only that origin is answered and written to, and every message must carry the nonce and come from `window.parent`. `?second` (the second window) never turns it on.

`captureBench` runs first in main.ts, before `loadWindowKey`, because `claimCode` removes the whole fragment when it finds `#claim=`. It takes only its own `formbench=` part out with `history.replaceState` and leaves the rest, so FormBench can open `#claim=<code>&formbench=<nonce>` and both work.

Targets. A target id is the engine command id when the control runs exactly one command, otherwise `<area>.<control>` (`enhance.dialog` runs ai.denoise and ai.superResolution, `cull.dialog` cull.analyze and cull.apply, `editIn.dialog` photo.editIn and editIn.addApp). Controls built in a module carry `data-formext-target` in their markup (a Panel built by script gets `root.dataset.formextTarget` on the next line). Menu rows and right-click rows are built by PopupMenu from window command ids, so `bench-targets.ts` maps window commands (`cmds`) to targets and `setItems` tags each row it builds; the same map is the registry for controls that exist only while a menu or a tool's options are open. `develop.autoWhiteBalance` and `library.checkMetadata` have no window control (MCP and CLI only), so they have no target.

Highlight. One layer, `.fl-bench-hl` with its label, is put in `#overlay-root` once when the bridge attaches and stays hidden until asked for; it is never rebuilt. `reveal` switches module when the target names one, opens the closed panels around the control (`Panel.setOpen(true, false)`: open now, the saved state unchanged), runs the window command named in `open` only when the control is still not on screen (a Develop tool's options, the filter bar), and scrolls it into view with `block: nearest`. While a highlight is shown one animation-frame loop measures the control and moves the layer with a transform only when its box changed, so scrolling, resizing and panels moving are followed without touching the app's own nodes. When the control is not on screen (a menu row while the menu is shut, a right-click row) the layer sits on the menu's title or the panel's head, and moves onto the row as soon as the person opens the menu. `clear` stops the loop and hides the layer. Its z-index is `--z-fl-bench` (= `--z-overlay`) inside the overlay root, so it is above menus and dialogs and below toasts; it takes no pointer events.

command.ran. Every engine command the window sends goes through `Api.cmd`, so the hook is there: `onCmd` is called before the request and returns a function the result calls with ok or not. `via` is the last of: a trusted pointerdown or keydown (window), App.onKey (shortcut), a menu row or a native menu item (menu), the Assistant running a command it was asked for (agent). formlit has no command palette, so `palette` is never sent. Agents that use the MCP server act in the engine, not through the window, and are not reported. Arguments are never sent. `reveal` sets `suppress` while it runs so a command it causes is not reported as the person's.

Review fixes, 0.63.0 (before release). The first cut reported any command within 1.5 s of a pointerdown or keydown: it sent the reads a click sets off (develop.info, preset.list, template.list, tether.state, library.query, the Assistant's own turns) and lost a slider drag held longer than about 1.15 s, whose commit lands 350 ms after release. Now a gesture is open from pointerdown or keydown until pointerup, pointercancel, keyup or window blur, and for 1.5 s after the release, so the commit that follows a drag of any length counts. Commands in `QUIET` are not reported unless the gesture owns them: `QUIET` starts with the reads the review named plus `library.checkFiles` (sent on every window focus, so clicking into the frame sent it) and takes every command the engine's `/api/commands` lists with `mutates: false` when the bridge mounts. A gesture owns a command when the window command it ran (`Commands.onBeforeRun`, new, called before `cmd.run` so the first engine call already sees it) is that command or maps to a target that names it, or when the pressed node sits inside a `[data-formext-target]` whose target names it or a `[data-formext-scope]` that lists it (the filter bar lists library.query and library.facetColumns). So typing in the filter bar reports library.query, while the library.query refresh after a slider commit or a rating does not. Every other command is reported. Highlight matched menu titles by their text, which the i18n layer rewrites in place, so in any language but English the menu anchor was never found; MenuBar now stamps `data-menu` with the untranslated label and `anchor` matches that. `ui.highlight` answered `shown: true` when nothing was drawn; it now answers `{shown: false, target, reason}` when neither the control nor an anchor is on screen. `reveal` ran `open` commands blind, and they toggle: `view.filterBar` closed an open filter bar and switched Loupe to Grid, a `develop.tool.*` closed the tool the person had open. It now runs `open` only when the command's `checked()` says it is off, every `needs` command is on (the filter bar needs Grid) and no `none` command is on (a Develop tool needs no other tool open); otherwise the outline goes on the nearest anchor: the button that opens it (`[data-cmd]`), the panel head or the menu title. A box of zero width or height counts as not on screen (an empty People list gave a zero-height outline). `decodeURIComponent` threw on a malformed `#formbench=` and stopped the window from starting; it is caught and the fragment ignored. A framed window listens for `hashchange` and takes a new `formbench=` nonce (stripping it again), resetting the parent origin, so a reload from FormBench with a new nonce is honoured; `attachBench` keeps the app context even when the bridge is off at load so a nonce that arrives later can mount the layer. Targets: the Basic panel saves through `develop.update` (DevelopSession.flush), so its target is `develop.update`; `develop.set` is what Quick Develop sends, and the Quick Develop panel now carries that target (83 targets). `ui.targets` gives `commands: [...]` for the three targets that run more than one command and leaves `command` out there.

---

## src/io/window-key.ts, src/dock-adapter.ts · window claim, signed URLs and per-tool consent {#window-claim}

- refers-to: src/io/window-key.ts :: claimCode, loadSigningKey, loadWindowKey; src/io/signed-url.ts; src/io/api.ts :: url, get, binary; src/io/events.ts :: start; src/dock-adapter.ts :: SCOPE, strings.consentAlwaysAll, consent.answer
- kind: explainer

The engine no longer gives its key to whoever asks first. In a browser the window reads `#claim=<code>` from the address the launcher printed, removes it from the address bar with `history.replaceState` (so it is not kept in history or sent as a referrer), holds it in sessionStorage only until the claim has been tried, and POSTs it to `/api/window/key`. The desktop shell still injects `__FORMLIT_WINDOW_KEY`. A remembered key is used only while the engine accepts it (a ticket request answers); otherwise the window claims with the code, and with neither it stays without a key rather than reusing a refused one. After it has a key the window fetches the per-boot signing key (`loadSigningKey`), and `api.url` signs every element-loaded `/api/` URL with `signedUrl` (`src/io/signed-url.ts`: SHA-256 and HMAC written out because WebCrypto is async and these URLs are built while rendering; expiry on 15 minute steps, two steps ahead, so a URL is stable within a step and the browser cache works). `fetch` reads send the key header instead. The event stream closes on error and reopens after a second with a freshly fetched key and URL. A video played past its URL's expiry gets 403 on later range requests until it is redrawn. The claim code is removed from sessionStorage once the claim has been tried, whether it worked or not; after that the remembered key carries reloads. The consent answer sends the request id with deny, once or always; always now covers one tool until formlit restarts, so the dock's "Always allow" label is overridden through the adapter's strings (the vendored dock module is unchanged) and the toast says the same.

---

## src/modules/shared/extensions.ts, src/ui/host-bridge.ts, src/ui/shell.ts · the extension host {#shared-extensions}

### src/ui/host-bridge.ts · vendored
- refers-to: src/ui/host-bridge.ts
- kind: explainer
- logged: v0.50.0 · 2026-11-07

The Form Extension Contract kit's host bridge (API 1), copied unchanged; NOTICE has its row. formlit adapts it by wrapping (`extensions.ts`), never by editing it: the sandboxed frame, origin and permission checks, timeouts, consent grants (`formext.grants` in local storage, per id, version and permission set) and extension storage all live there.

### src/ui/shell.ts · extPage, setExtensions
- refers-to: src/ui/shell.ts :: SHELL, Shell.show, Shell.setExtensions
- kind: rationale
- logged: v0.50.0 · 2026-11-07

formlit keeps panels per module, and an iframe moved in the DOM reloads, so extension panels get one page of their own in the right column that no module owns. It is in the shell template, hidden, so it exists in its final place before the first paint. While it is open, `show` hides the module's right page and foot instead of the extension page moving, and opening it also shows the right column. Dock panels stack under the list; they are not `Panel` instances because dragging a `Panel` re-parents it, which would reload the frame.

### src/modules/shared/extensions.ts · the host
- refers-to: src/modules/shared/extensions.ts :: Extensions, registerExtensions, extensionMenuItems
- kind: explainer
- logged: v0.50.0 · 2026-11-07

The list comes from `GET /api/extensions`; every 2 s while the window has focus (and on focus) it asks with `since=<stamp>` and gets `changed: false` until FormPortal's `enabled.json` or form.ext's `dev.json` changes. Reload Extensions asks with `reload=true`, which re-reads every manifest. `apply` compares each extension's signature (version, state, entry, permissions, panels, commands): only a changed or removed extension loses its frames and menu commands, so an open panel of an unchanged one keeps running through a reload. Rows are `patchList` keyed by id; chips and Open buttons go through `setHtml` keyed by their content.

Contributed commands are window commands `ext.<id>.<command>` labelled `Name: Title`, added and removed with the list; the Extensions menu resolves its items each time it opens (`extensionMenuItems`). formlit has no command palette, so the menu, the panel and the agent tools are where commands run.

Handlers: `document.read` is the engine's `extensions.document` with the window's selection, active photo, module and source; `document.apply` and `app.run` are `extensions.apply` (one undo step); `app.commands` is `/api/commands` without the window-only groups and the commands that stay with the person; `files.open` is the system picker through a file input; `files.save` is the Choose Folder dialog and `extensions.saveFile`; `net.fetch` is not offered (-32003). Engine errors come back as -32004 with the engine's words.

Theme tokens are resolved through a probe span (`color: var(--surface-0)` read back as `rgb(...)`), so a frame gets plain colours and not `color-mix` expressions it cannot resolve; the theme is sent again on `nm:ui-settings-changed`. `document.changed` coalesces the engine's change events to one per animation frame; `module.changed` watches the shell's `data-module`.

Agents: the engine publishes `extensions.request` (kind `list` or `command`), the window answers with `extensions.reply`. A command from an agent passes the same consent as the menu.

Panels open through the bridge's `open` (contract update of 07:47): consent is asked before the frame is created, into a detached frame host, and only an allowed frame gets its dock section or dialog; Not Now leaves nothing behind and is not stored. A second open of the same panel while the dialog was up disposes the extra frame. The consent note says what undo covers: catalog changes are one undo step, saved files are not undone.

### src/modules/shared/plugin-manager.ts · Extensions Panel button
- refers-to: src/modules/shared/plugin-manager.ts :: PluginManager constructor
- kind: explainer
- logged: v0.50.0 · 2026-11-07

Publish plug-ins and contract extensions are separate systems; the Plug-in Manager's Extensions Panel button closes it and opens the Extensions panel, so one place leads to both.

---

## src/ui/about-dialog.ts {#ui-about-dialog}

### src/ui/about-dialog.ts · NodeAgentc, Inc. and the licence link
- refers-to: src/ui/about-dialog.ts :: AboutDialog (the `.fl-about-by` line, the `.fl-about-licence` link); src-tauri/tauri.conf.json :: bundle.publisher, bundle.copyright, bundle.license, bundle.licenseFile
- kind: decision
- logged: v0.47.5 · 2026-11-03

The launch punch list (2026-11-03): the About of a downloaded app says NodeAgentc, Inc., not nodemode-ai, and lists the licence. The credit line under the name now reads "Copyright 2026 NodeAgentc, Inc." (still `translate="no"`), and a line under it links the LICENSE file on GitHub (`nodemode-dev/formlit/blob/main/LICENSE`) with the licence's name as the text. The description line keeps its "Apache-2.0" so the translated tables hold. The bundle names the publisher, carries the SPDX id in its copyright line as formMCP and formskills already did, and sets `license` and `licenseFile`; `src-tauri/Cargo.toml` `authors` is the company, which is the .deb's Maintainer. Checked here: the JSON parses and the em dash and emoji check passes; no desktop build was run.

- refers-to: src/ui/about-dialog.ts :: AboutDialog, openAbout, DNG_NOTICE; src/app.ts :: app.about; src/styles/lit-shell.css :: .fl-about rules
- kind: rationale
- logged: v0.46.2 · 2026-10-23

The owner's licensing plan (L1, approved 2026-10-23): Adobe's DNG patent licence asks distributed products to show "This product includes DNG technology under license by Adobe Systems Incorporated." prominently, and the owner chose the About box, in an accordion closed by default. About formlit was a toast; it is now a Dialog with the name and version, one line, and a native `<details>` "Licences and notices" holding the notice. The dialog is built on first open and kept, so nothing is created at boot; `<details>` opens in place without script, so nothing else in the dialog moves. The notice text is legal wording and is not passed through `t()`; the two new labels are, and fall back to English until the catalogs carry them. The removed toast, for the record:

```ts
{ id: 'app.about', label: 'About formlit', run: () => toast(`formlit ${VERSION} · photo library and raw developer`) },
```

app.ts no longer imports `VERSION`; the dialog reads it.

## public/splash.html {#public-splash}

- refers-to: public/splash.html :: body, p
- kind: fix
- logged: v0.47.2 · 2026-10-26 · FB-110

The F7 window smoke found a layout shift of 0.0000584 on the splash page in about half of the throttled loads (4x CPU, slow network): the inline mark is large, so the first paint came with the svg alone, centred, and the caption `<p>` joined the flex column a frame later, moving the mark up 17 px. The caption is now taken out of the flow (absolute, centred, 37 px below the middle) and the body carries 34 px of bottom padding, so the mark sits where it did before and nothing moves when the caption parses. Removed rules: `body { gap: 18px }` and the flowing `p { margin: 0; letter-spacing: 0.2px }`.

### public/splash.html · formvis splash parity
- refers-to: public/splash.html :: body, .bar, .fill, formlitSplashDone; src/ui/dom.ts :: revealApp; src-tauri/src/reveal.rs, src-tauri/src/main.rs, src-tauri/tauri.conf.json, src-tauri/capabilities/default.json, src-tauri/build.rs
- kind: rationale
- logged: v0.49.2 · 2026-11-07

The splash is now formvis's card exactly: the same body (16 px radius, 1px border, #0a0a0a, padding-top calc(50vh - 64px) and an 18px gap), the 72 px app icon, "Starting formlit", and a 180 by 3 bar filled with the family gradient on the 2.6 s curve, finished by `window.formlitSplashDone`. The earlier version had a looping grey bar, the caption "Starting the formlit engine" and a 50 KB commented-out SVG; the caption's FB-110 shift cannot recur because the body now fixes the icon's position with padding and the caption has a fixed 16 px height. The shell follows formvis: `reveal.rs` holds the main window unseen (hidden, or alpha 0 on macOS) until the page calls `app_ready` two frames after its first content, keeps the splash at least 2.6 s from launch, finishes the bar for 220 ms, shows the main window whole and closes the splash, with a 20 s fallback if the page never reports. The main window is built with the page's dark background so no white frame shows. On macOS `round_splash` makes the splash window non-opaque and masks its content layer to a 16 px radius so nothing square shows behind the card; `visible: false` on the splash window in tauri.conf.json lets `round_splash` show it after that. The page is served from 127.0.0.1, a remote origin to Tauri, so the capability gains a `remote` URL list and `app_ready` an `allow-app-ready` permission generated by build.rs. `revealApp` in dom.ts calls `app_ready` only when `__TAURI_INTERNALS__` exists, so the browser and the offline demo are unchanged. Differs from formvis: no title-bar overlay or traffic-light placement, which formlit does not have. Not run here: the desktop build.

## src/ui/tree.ts {#ui-tree}

- refers-to: src/ui/tree.ts :: Tree, TreeOptions.rows; src/styles/lit-library.css :: .fl-tree, .fl-tree-empty.is-pending; src/modules/library/sources.ts :: SourcePanels (catalog tree)
- kind: fix
- logged: v0.47.2 · 2026-10-26 · FB-111

The F7 window smoke caught a layout shift of 0.0063 in about one cold load in ten under 4x CPU and the slow network: the Catalog, Folders and Collections trees start empty and fill when `library.tree` answers, so their rows (Catalog) or empty-state line (Folders, Collections) appeared late and pushed the panels below (Collections, Folders, People, Publish Services) down. Reproduced on demand by delaying `library.tree` 5 s in the page: 3 of 11 loads shifted on the start build, 0 of 11 on the fix. A tree with an `empty` text now starts with that text in the flow but invisible (`is-pending`, `visibility: hidden`) until its first `set()`, and the Catalog tree reserves its three fixed rows through the new `rows` option (`--rows`, 24 px per row, the tree row height). The visible result is unchanged. A catalog with many folders still grows when it arrives; only the empty and fixed-row cases are reserved. Removed: nothing; the empty element was `hidden` until the first render.

## src/ui/dom.ts, themes.ts, dropdown.ts, dialogs.ts, menu.ts, toast.ts (vendored) {#ui-vendored}

### src/ui/dom.ts · file header
- refers-to: src/ui/dom.ts :: top of file; also themes.ts, dropdown.ts and Dialog.close in dialogs.ts
- kind: explainer
- logged: v0.1.0 · 2026-10-07

These files are vendored from formvis (Apache-2.0, the owner's) and keep their upstream comments verbatim, so a diff against formvis stays clean. The five DOM primitives are `delayedIndicator`, `patchList`, `swapMedia`, `setText` and `reserve`, plus `revealApp`. Note that `patchList` calls `update` only for existing nodes: `create` must paint its own node (see masks.ts below).

---

## src/ui/commands.ts {#ui-commands}

### src/ui/commands.ts · CODE_KEYS Comma
- refers-to: src/ui/commands.ts :: CODE_KEYS
- kind: rationale
- logged: v0.1.0 · 2026-10-07

Shortcuts are matched on `KeyboardEvent.code` where a mapping exists. Without `Comma`, Shift+comma arrived as `<`, so Alt+Shift+Mod+, (Plug-in Manager) never matched. Only Preferences and the Plug-in Manager use the comma.

### src/ui/commands.ts · forCombo
- refers-to: src/ui/commands.ts :: forCombo; modules/develop/left.ts :: develop.snapshot; modules/library/sources.ts :: lib.colNew
- kind: rationale
- logged: v0.3.3 · 2026-10-08

Two commands may share a shortcut when they belong to different modules, as in Lightroom: Mod+N is Create Collection in the Library and New Snapshot in Develop. The key map kept only the last command registered, so Mod+N always meant New Snapshot. `forCombo` now looks at every command with the combo and picks, in order, one that declares `enabled()` and is enabled, then one with no `enabled()` (a command that always applies), then the key map's owner. A module-specific command therefore declares `enabled()` with its module test (`develop.snapshot` is enabled only in Develop with a photo).

### src/app.ts · scheduled syncButtons
- refers-to: src/app.ts :: start (sync), syncButtons
- kind: rationale
- logged: v0.3.3 · 2026-10-08

Every `[data-cmd]` button takes its disabled, checked and title state from its command, but `syncButtons` ran only after a shortcut, a click on an enabled button or a module switch. Selecting a photo with the mouse therefore left the toolbar's flag, star, label, rotate and Export buttons disabled, Develop's Reset, Copy, Paste and Auto stayed disabled while editing, and a menu choice left the wrong view button highlighted. `start` now schedules `syncButtons` (one per animation frame at most) on selection, list and photo changes, catalog changes, develop changes other than drags, undo and redo, and after any pointer or key release. The setters write only what changed, so nothing repaints when the state is the same.

---

## src/ui/histogram.ts {#ui-histogram}

### src/ui/histogram.ts · setHdr
- refers-to: src/ui/histogram.ts :: setHdr
- kind: explainer
- logged: v0.1.0 · 2026-10-07

In HDR mode the SDR range takes the left 72 percent of the width and the stops above SDR white the rest, with the HDR bins from the render's `X-HDR-Hist` header.

---

## src/modules/library/inspect.ts {#library-inspect}

### src/modules/library/inspect.ts · keyword suggestions
- refers-to: src/modules/library/inspect.ts :: fetch
- kind: rationale
- logged: v0.1.0 · 2026-10-07

`keyword.suggest` returns `{id, path}` objects; the panel maps them to paths before escaping. Treating them as strings threw inside `escapeHtml` and the error was swallowed, so suggestions never showed.

---

## src/modules/library/publish.ts {#library-publish}

### src/modules/library/publish.ts · setup plug-in fields
- refers-to: src/modules/library/publish.ts :: setup
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Each plug-in's fields are added to the service dialog under `opt.{kind}.{field}` so two plug-ins can share a field name; only the chosen kind's values are saved, flat, into the service settings. A blank password field on edit keeps the stored secret.

---

## src/modules/library/comments.ts {#library-comments}

### src/modules/library/comments.ts · soon
- refers-to: src/modules/library/comments.ts :: soon, fetch
- kind: rationale
- logged: v0.1.0 · 2026-10-07

Comments are fetched only while the panel is open and only when the active photo changes (or Refresh is pressed), because each fetch can call online services.

---

## src/modules/develop/curve.ts {#develop-curve}

### src/modules/develop/curve.ts · CurveSource
- refers-to: src/modules/develop/curve.ts :: CurveEditor constructor
- kind: explainer
- logged: v0.1.0 · 2026-10-07

The editor reads and writes through a `CurveSource`. The default is the global `curve` setting; the Masking drawer passes one bound to the selected mask's `adjust.curve` and hides the Region tab, since local curves are point curves.

---

## src/modules/develop/masks.ts {#develop-masks}

### src/modules/develop/masks.ts · sync patchList
- refers-to: src/modules/develop/masks.ts :: sync (mask rows)
- kind: removed-code
- logged: v0.1.0 · 2026-10-07

```ts
create: () => el('<div class="fl-mask-row"></div>'),
```

Created an empty row that was filled only on the next sync, a blank row for a frame. `create` now paints the row with the same `update` function.

---

## src/modules/develop/view.ts {#develop-view}

### src/modules/develop/view.ts · shown, place
- refers-to: src/modules/develop/view.ts :: shown, place, setPhoto, run
- kind: rationale
- logged: v0.3.0 · 2026-10-07

`setPhoto` switches the view's geometry to the new photo at once (aspect from the library record, centre reset), but the picture on screen is still the old photo until the new render arrives. The image fills its box (`object-fit: fill`), so moving the box first stretched the old photo into the new photo's shape, and at 1:1 rescaled it, for as long as the render took (about half a second at 4x CPU). `shown` records which photo the box's pixels belong to; `place` only moves the box when they belong to the current photo (or nothing is loaded yet), and `run` sets `shown` right after the new image is swapped in and before calling `place`, so the new pixels and the new geometry appear in the same frame.

### src/modules/develop/view.ts · hdr
- refers-to: src/modules/develop/view.ts :: body, hdr fields
- kind: explainer
- logged: v0.1.0 · 2026-10-07

With HDR on, renders are requested in `display` mode (PQ AVIF) on HDR-capable screens, `visualize` when Visualize HDR is on, and `sdr` when previewing the SDR rendition.

---

## src/modules/develop/tools.ts {#develop-tools}

### src/modules/develop/tools.ts · CropTool overlays
- refers-to: src/modules/develop/tools.ts :: CropTool, spiralUV
- kind: explainer
- logged: v0.1.0 · 2026-10-07

O cycles grid, thirds, diagonal, triangle, golden ratio, golden spiral and aspect ratios; Shift+O flips the orientation of the triangle and spiral. The Straighten tool (or Ctrl-drag) sets the angle to the negative of the drawn line's tilt.

### src/modules/develop/tools.ts · SpotTool reflections slider
- refers-to: src/modules/develop/tools.ts :: SpotTool (remove row); groups.ts `reflections`
- kind: removed-code
- logged: v0.2.0 · 2026-10-07

```ts
this.sRefl = slider('reflections.amount', 'Reflections', -100, 100, 0, this.reflection(), (v, phase) => {
  this.host.view.setDragging(phase === 'drag');
  develop.patch('reflections', v ? { amount: v } : null, phase, 'Remove Reflections');
});
this.removeRow.appendChild(this.sRefl.root);
develop.listen((why) => { if (why !== 'drag') this.sRefl.set(this.reflection()); });
```

The slider sat in the Healing tool's remove row and wrote the whole-photo `reflections.amount` setting (zero writes `null`, which prunes the key), with its own `reflections` sync group. Withdrawn with the engine's classical filter before release (see the backend log, `app/develop/reflections.py`); this is the wiring to restore when a learned model backs it.

---

## src/modules/develop/profile-browser.ts {#develop-profile-browser}

### src/modules/develop/profile-browser.ts · ready
- refers-to: src/modules/develop/profile-browser.ts :: ProfileBrowser.ready, show
- kind: rationale
- logged: v0.2.0 · 2026-10-07

The browser opens only after the favourites preference has loaded. In v0.1.0 the first opening painted the grid, then the preference arrived and inserted the Favorites row above it, shifting every tile (layout shift 0.035 under 4x CPU throttling). Waiting for one small request keeps the first paint final. After an import, `left.ts` calls `develop.refreshInfo` so new profiles appear in the menu and the browser without changing photos.

### src/modules/develop/profile-browser.ts · filter types and the note
- refers-to: src/modules/develop/profile-browser.ts :: fillFilter, rows, writeNote, note
- kind: explainer
- logged: v0.2.0 · 2026-10-07

The filter's values are `All`, `Favorites`, `type:color`, `type:bw` and the group names; the `type:` values keep their own prefix because a group is also called B&W. The note under the filter is written before the dialog opens (never after), from `develop.info.cameraStyle`: it names the picture style the raw was shot in, or says the camera styles assume the standard style when the raw does not record it.

---

## src/modules/develop/panels.ts {#develop-panels}

### src/modules/develop/panels.ts · Amount at rest
- refers-to: src/modules/develop/panels.ts :: DevelopPanels.sync (profile.amount)
- kind: explainer
- logged: v0.2.0 · 2026-10-07

Profiles without a table (Color, Camera Look, DCPs) have nothing for Amount to scale, so the slider is made `inert` and dimmed (`.fl-sl.is-inert`) instead of hidden, which would move every slider under it. Both are written only when the state changes.

### src/modules/develop/panels.ts · relative white balance
- refers-to: src/modules/develop/panels.ts :: toRelativeWb, fromRelativeWb, SliderSet.makeRelativeWb, SliderSet.sync, RAW_ONLY_WB, DevelopPanels.sync; index.ts :: histogram info
- kind: rationale
- logged: v0.3.1 · 2026-10-07

Lightroom shows Temp and Tint for JPEG, PNG, TIFF and other rendered files as -100 to +100 around as shot, and offers only As Shot, Auto and Custom, because a rendered file has no sensor white point to put a kelvin on. formlit showed kelvin (6500 as shot, 2000 to 50000) for them, which reads as a raw control and invites values like 15900. The engine is unchanged: `wb.temp` and `wb.tint` stay in kelvin and tint units, so history, presets, sync, XMP and agents keep one model. For photos the engine marks `relativeWb`, the panel swaps in a second pair of sliders of the same height (no layout movement) that map one step to 0.75 mired around as shot (+100 is about 12,700 K, -100 about 4,400 K) and tint one to one, label their history steps in those units, and hides the six raw-only presets. The histogram line drops "As shot 6500 K" for them. A photo edited in kelvin before this reads back clamped to the ends of the scale.

---

## src/modules/develop/left.ts {#develop-left}

### src/ui/panel.ts and left.ts · header tools, snapshot labels, onZoom
- refers-to: src/ui/panel.ts :: Panel (head click, tools); modules/develop/left.ts :: loadSnaps, onZoom; modules/develop/index.ts :: toolbar onZoom, commands (anyPhoto, profileBrowser); state/library.ts :: relabel; modules/library/sources.ts :: lib.colRename, lib.folderRename
- kind: rationale
- logged: v0.3.3 · 2026-10-08

A panel header is one button, so a click on a tool inside it (Presets +, Snapshots +, History ×) also toggled the panel and hid the dialog's result. Tools passed in the constructor stopped propagation instead, which kept their `data-cmd` from reaching the app's delegated handler, so the Folders + did nothing. The header now ignores clicks that start inside `.fl-panel-tools` and no tool stops propagation. The snapshot list updates each row's name in place, so a rename shows at once; renaming the collection or folder being viewed relabels the filmstrip source through `library.relabel`. The left panels used to replace the view's `onZoom` and so blanked the toolbar's zoom readout; both now chain it, and the readout is set when the toolbar is built. Auto, Auto B&W, Reset, Copy and Paste work from the Library on the selection, and the Profile Browser opens Develop first.

### src/styles/lit-library.css · toolbar container queries
- refers-to: src/styles/lit-shell.css :: .fl-toolbar-page (container fl-toolbar); lit-library.css :: @container fl-toolbar; lit-develop.css :: .fl-upright
- kind: rationale
- logged: v0.3.3 · 2026-10-08

The Library toolbar was 955 px of content in an 838 px bar at 1440 px with both panels open, so the Thumbnails slider sat under the right panel, and at 1024 px a dozen controls were cut off, with Develop's 1:1 and 2:1 too. The toolbar page is now a size container and its contents step down as it narrows: text labels go first (960), then the stars tighten and the Top/Bottom and Split compare modes go (820; the View menu still has them), rotate (700), colour labels and a narrower sort (620), Develop's zoom buttons, separators and the Painter (560; the Navigator has the zooms) and finally the stars and sort direction (480; keys 0 to 5 rate). Every remaining control is fully inside the bar at 1024 and 1440 px. Upright's six modes sit in a 3 by 2 grid so Vertical and Full stay in the column.

### src/modules/develop/left.ts · Navigator box
- refers-to: src/modules/develop/left.ts :: nav, navSync, the navImg load listener; src/styles/lit-develop.css :: .fl-nav-fit
- kind: rationale
- logged: v0.2.0 · 2026-10-07 · revised v0.3.0

v0.2.0 sized the box to each photo's aspect ratio (`--fl-nav-ar`, capped at 180 px). That still moved the panels below it whenever a landscape photo followed a portrait one, and a tall photo overflowed the cap. Since v0.3.0 the box is one fixed 3:2 shape for every photo (`aspect-ratio: 3 / 2`, a single 100% grid cell, the image limited to the cell's height), so nothing below it ever moves, and the picture is letterboxed inside it. `navSync` places the view rectangle against the picture's own rectangle (its offset and size within the box, read with `getBoundingClientRect`), not against the box, so it lines up on portrait and landscape photos alike. The picture's `load` event re-runs `navSync`, so after switching photos while zoomed, or after a preset preview, the rectangle follows the new picture's shape as soon as it is shown.

### src/modules/develop/left.ts · develop.newPreset
- refers-to: src/modules/develop/left.ts :: develop.newPreset; src/modules/develop/preset-dialog.ts :: ask
- kind: fix
- logged: v0.64.2 · 2026-12-25

The engine now refuses a name that the group already has. The dialog has closed by then, so it opens again with the name, group and boxes as they were, beside the engine's sentence, until the preset is made or the person cancels.

### src/modules/library/smart.ts · CHOICES.kind
- refers-to: src/modules/library/smart.ts :: CHOICES; backend app/engine/query.py :: compile_rule; backend app/services/decode.py :: kind_of
- kind: fix
- logged: v0.64.2 · 2026-12-25

File Type offered Image, a value no photo has. The list now holds the kinds the engine stores, and Image stays as the word for all of them but raw and video, which the engine works out, so collections saved with it start to work and still show their rule. Format names are the same in every language and have no entry in the tables.

### src/i18n/keys23.json, locales23, index.ts · presets and catalogs that cannot be opened
- refers-to: src/i18n/keys23.json; src/i18n/locales23/*.json; src/i18n/index.ts :: loaders23, initLanguage; setup/i18n_review.py :: PLAIN
- kind: feat
- logged: v0.64.2 · 2026-12-25

Four strings in all 25 languages: the preset that is already there, the two notices about a catalog that did not open at the start, and the reason inside them, which is translated by itself. The menu command in the first one is the word each language already uses for it.

---

## src/modules/output/book.ts {#output-book}

### src/modules/output/book.ts · setTemplate spreads
- refers-to: src/modules/output/book.ts :: setTemplate
- kind: rationale
- logged: v0.1.0 · 2026-10-07

Spreads begin on a left-hand page. Choosing a spread on a right page applies it to the page on its left and says so; the right page becomes `spread-cont` and its photos are released.

---

## src/modules/output/slideshow.ts {#output-slideshow}

### src/modules/output/slideshow.ts · Player
- refers-to: src/modules/output/slideshow.ts :: Player.clipFor, startMusic, seconds
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Music plays from an `Audio` element outside the DOM, track after track, looping with Repeat. A video slide gets a `video` element layered over the poster image in the same cell, hidden until it is playing so the poster never blinks; its volume follows Audio balance and it is paused after the crossfade away. Slide length comes from the layout's `seconds` (clip length, or the fitted length with Fit to Music).

### src/modules/output/slideshow.ts · H.264 in the test browser
- refers-to: src/modules/output/slideshow.ts :: clipFor
- kind: warning-context
- logged: v0.1.0 · 2026-10-07

Open-source Chromium (as used by Playwright here) plays WebM but not H.264, so MP4 clips stay on their poster in that browser. Tauri's webviews on macOS and Windows play H.264.

---

## src/modules/shared/plugin-manager.ts {#shared-plugin-manager}

### src/modules/shared/plugin-manager.ts · paint
- refers-to: src/modules/shared/plugin-manager.ts :: PluginManager.paint
- kind: explainer
- logged: v0.1.0 · 2026-10-07

Lists loaded plug-ins (keyed by kind) and the files that failed with their reasons; Reload calls `publish.reloadPlugins`, which also refreshes the Publish Services panel through a `list.changed` event.

---

## src/modules/shared/agent-consent.ts {#shared-agent-consent}

### src/modules/shared/agent-consent.ts · one dialog, built once
- refers-to: src/modules/shared/agent-consent.ts :: AgentConsent, ask, dismiss
- kind: rationale
- logged: v0.6.0 · 2026-10-12

The prompt is one dialog built the first time an agent asks and reused after that. A later request only patches the client name (a `<strong>` node, `setText`) and reopens the same dialog; nothing is created or removed while the person is looking, and it opens into the existing overlay root, so the page behind it does not move. Not now takes the initial focus because it refuses one call and changes nothing, the safest button for a reflex press. Closing with Esc, the close button or the scrim sends the same answer. Allow and Block each toast where the choice can be changed again.

### src/modules/shared/agent-consent.ts · events, and a window that connects late
- refers-to: src/modules/shared/agent-consent.ts :: registerAgentConsent; backend/app/engine/agents.py :: status
- kind: explainer
- logged: v0.6.0 · 2026-10-12

`agents.consent` opens the prompt. `agents.changed` closes it when the setting is no longer ask or the answer was Not now, so a choice made in Preferences, in a second window or from the CLI takes down a prompt that is still up. A window that connects after the event (the plugin's bridge launches the desktop app) asks `agents.status` on the stream's `hello` and `resync` and shows the prompt for the first call still pending. The handlers are registered before the event stream starts, in `app.ts`, next to the Plug-in Manager.

---

## src/ui/preferences.ts {#ui-preferences}

### src/ui/preferences.ts · the AI agents section
- refers-to: src/ui/preferences.ts :: Preferences (access, seen, agents), show; src/styles/lit-library.css :: .fl-agents-seen
- kind: rationale
- logged: v0.6.0 · 2026-10-12

The old Agents (MCP) block was a note and the endpoint JSON. The section now leads with the plugin and keeps the developer setup second, and holds the Agent access select (Ask me, Allowed, Blocked) and a Seen row. It sits above Engine and AI Models because those two fill their rows with `innerHTML` after the dialog opens; a section placed below them would be pushed down when they arrive. The endpoint JSON is set before `open()` for the same reason, and the select and the Seen row only have their text patched afterwards (`setValue`, `setText`, `setTitle`). Seen is one line with an ellipsis and its full text in the title, so a long list never changes the row's height. The select also listens for `agents.changed`, so answering the prompt updates an open Preferences.

---

## src/styles/lit-tokens.css {#styles-lit-tokens}

### src/styles/lit-tokens.css · app-owned colours
- refers-to: src/styles/lit-tokens.css :: :root
- kind: rationale
- logged: v0.1.0 · 2026-10-07

Colours only formlit needs (label colours, clipping, the map and page surfaces) are declared here as tokens, so component sheets never hold raw colours and formvis's vendored tokens stay untouched.

---

## vite.config.ts {#vite-config}

### vite.config.ts · framing for FormBench
- refers-to: vite.config.ts :: framing, server.headers, preview.headers; backend/app/core/frame_guard.py
- kind: rationale
- logged: v0.63.0 · 2026-12-18

A source run's window (the dev server on 5390, the preview on 5391) sends the same `frame-ancestors` the engine sends (`'self'`, `http://127.0.0.1:*`, `http://localhost:*`, `tauri://localhost`, `http://tauri.localhost`, `https://tauri.localhost`), so FormBench can frame it from a loopback or Tauri page and nothing else can. Before 0.63.0 neither server sent a framing rule, so any page could frame the window. No `X-Frame-Options`: it cannot name a list, and every engine formlit runs in honours `frame-ancestors`.

### vite.config.ts · devFontPreloads
- refers-to: vite.config.ts :: devFontPreloads, plugins
- kind: rationale
- logged: v0.3.0 · 2026-10-07

`index.html` preloads three Inter woff2 files so the built app paints its first frame in the right font; in the build they resolve to the hashed font files the stylesheet uses. The dev server loads stylesheets through modules after the load event, so Chromium reported those preloads as unused a few seconds in (3 console warnings). The plugin applies only to `serve` and removes the woff2 preload links from the served HTML; the production build keeps them.

### vite.config.ts · ws on the engine proxy
- refers-to: vite.config.ts :: engine; src/ui/terminal-dock.ts :: connect
- kind: rationale
- logged: v0.7.0 · 2026-10-12

The terminal dock streams through a WebSocket at `/api/terminal/{id}` on the page's own host. The built app and the desktop window are served by the engine, so that host is the engine; on the dev server the `/api` proxy needs `ws: true` to pass the upgrade through.

---

## src/modules/shared/actions.ts · library.refine {#shared-refine}

### src/modules/shared/actions.ts · Refine Photos
- refers-to: src/modules/shared/actions.ts :: library.refine; src/app.ts :: buildMenus (Library); backend/app/engine/cmd_workflow.py :: refine
- kind: explainer
- logged: v0.10.0 · 2026-10-13

Library, Refine Photos (Alt+Mod+R) runs the engine's `library.refine` on every photo in view after a confirmation, because it changes flags across the whole source. Only menu and toast change; the grid follows through the engine's flag events, with no rebuild.

## src/ui/panel.ts, shell.ts, modules/shared/workspace.ts · workspace {#workspace}

### src/ui/panel.ts · panels the person arranges
- refers-to: src/ui/panel.ts :: PANELS, arrange, restoreOrder, setPanelVisible, isSolo, setSolo, panelState, applyPanelState, Panel.dragging
- kind: rationale
- logged: v0.18.0 · 2026-10-13

Every Panel registers in `PANELS` so the workspace can show, hide, open and order panels it did not create. Drag reorders with pointer events, not HTML drag and drop, because Tauri's webview takes native drag events for file drops; the panel moves in place while dragging, so there is no ghost element, and the click that follows a drag is swallowed so a drag never toggles the panel. Order is kept per module and side (`orderKey`); `arrange` only moves nodes when the saved order differs, and records the natural order the first time it sees a container so Reset Panels can restore it. Solo Mode per side turns a normal open into Alt-click's open-alone. The right-click menu is a CustomEvent (`fl-panel-menu`) so the panel does not need the command registry. Rewritten in one pass at v0.18.0 rather than in single-region edits, an exception to the edit rule noted in BUILD_NOTES.

### src/ui/panel.ts · drag follows the window, and auto-scrolls (v0.19.0 fix)
- refers-to: src/ui/panel.ts :: Panel.dragging (place, edge, move, up)
- kind: warning-context
- logged: v0.19.0 · 2026-10-13

v0.18.0 captured the pointer on the panel header; `insertBefore` on the panel releases that capture, so a drag stopped after its first move and nothing was saved whenever the header left the pointer (always in Develop's long column). Listeners now sit on `window` for the drag; the click after a drag is swallowed through a flag cleared on the next task, because the click may land on another element after the panel moved. A rAF loop scrolls the column (`.fl-col-page`, the element that scrolls) while the pointer rests within 36 px of its edge and re-places the panel as it scrolls. Re-checked: 61 panels in 7 modules open, close, solo and switch; a Develop drag from the bottom to near the top saved and survived a reload. These fixes were single-region edits.

### src/ui/markdown.ts, chat-pane.ts · formatted chat, previews, token meter, bridge
- refers-to: src/ui/markdown.ts :: renderMarkdown, MarkdownStream; src/ui/chat-pane.ts :: delta, endText, images, showUsage, handoff, adopt; src/ui/terminal-dock.ts :: claude(resume), showChat; src/modules/shared/terminal.ts :: context
- kind: rationale
- logged: v0.19.0 · 2026-10-13

Claude writes Markdown; showing raw asterisks to people who never use a terminal was the main complaint. The renderer covers what Claude actually writes (paragraphs, bold, italic, inline code, lists, headings, tables, fences, rules), builds elements with `textContent` only, and turns links into underlined text with the URL as a tooltip, because a click must not navigate the desktop window. Streaming: a block is rendered once when a blank line closes it (fences are kept whole), so the only replacement is the live tail paragraph becoming its formatted self; verified under 4x CPU (only `fl-md-live` nodes removed). Preview images come back from the engine as saved files and load through `/api/files/thumb`. The meter reads `chat.usage`: memory is the prompt size of the latest step (input plus cache read and write), which is what fills the context window; "Chat" totals everything sent and written, which is large because each step re-reads the conversation from cache, and the tooltip says so in plain words. The handoff passes the Chat's session id to `claudecode.open` as `resume`; From Claude Code lists sessions from Claude Code's own project folder for formlit's agent folder.

### src/ui/shell.ts · filmstrip height and module picker (v0.19.0)
- refers-to: src/ui/shell.ts :: stripResizer, hiddenModules, setModuleShown, ShellLayout.stripH; src/modules/shared/workspace.ts :: module picker menu
- kind: explainer
- logged: v0.19.0 · 2026-10-13

The filmstrip's handle is absolutely positioned inside the filmstrip, so the filmstrip's grid keeps its two rows; heights are clamped to 72 to 320 px and go through `--fl-filmstrip-h`, the variable the app grid already used. Hidden modules only lose their picker button; their commands, shortcuts and Window menu items stay, and the last visible module cannot be hidden.

### The window in 26 languages (v0.35.0)
- refers-to: src/i18n/index.ts :: LANGUAGES, initLanguage, t, lookup, walk, setLanguage, locale; src/i18n/keys2.json, src/i18n/locales2/*.json; src/main.ts (language first); src/ui/preferences.ts :: Language; src/modules/library/comments.ts and src/ui/chat-pane.ts :: dates in locale(); src/modules/output/book.ts :: printers
- kind: rationale
- logged: v0.35.0 · 2026-10-14

The translation is done at the DOM rather than by replacing 2,700 literals across 90 files, which would have meant thousands of hand edits: `main.ts` waits for `initLanguage()` (the chosen language's catalogs load as their own chunks, about 100 KB each) before the app is built, the body is walked once, and a MutationObserver translates text nodes and the title, placeholder, aria-label and alt attributes as they are added or changed. Observer callbacks run as microtasks before the next paint, so English never shows and nothing moves: in German, Japanese, Thai and Finnish under 4x CPU and slow network the window was ready in 4.8 to 5.0 s with the menus already translated, no overflowing label in the checked set, and the only layout shifts the existing Navigator picture's 0.0008 to 0.001. What it writes is remembered per node and attribute, so its own writes are not translated again; code that sets English text again simply gets it translated again. Lookup: the exact string; then templates, the English with {0}, {1} turned into lazy groups (longest first), each captured value translated too when it is itself a string (so "Reset {0}" with "Tone Curve" reads fully translated); a placeholder glued to a word in the English ("photo{1}") is the plural "s" and is dropped, since translators kept {1} after the noun; a trailing colon or full stop; a shortcut in brackets after a label ("Library (Alt+Ctrl+1)"); and parts joined by " · " one by one. Left alone: text areas, inputs, code and pre, the terminal, chat messages, comment threads, grid file names, Markdown and anything marked translate="no" (the language list itself). The second catalog (`keys2.json`, 556 strings) came from crawling the Japanese window for leftover English: templates whose first word was a placeholder, preset descriptions and the adaptive presets, print, book, slideshow and web template names, AI model names, and lowercase phrases. Choosing a language in Preferences stores it and reloads the window. Known gaps: names typed by people stay as typed (collections, keywords, layer names, which also appear inside templates such as "Layer {0}"), a few words filled into sentences at run time (book, slideshow, print and web in "this {0}"), and the plural forms of languages with more than one plural (fi, pl, cs, hu, ru, uk) use the singular.

### Translation catalogs for 25 languages (v0.34.1, not wired yet)
- refers-to: src/i18n/keys.json, src/i18n/locales/*.json
- kind: rationale, TODO
- logged: v0.34.1 · 2026-10-14

The owner asked for the full app in 26 languages with English the default: es, es-MX, pt-BR, fr, fr-CA, de, it, nl, da, fi, nb, sv, ru, pl, cs, hu, uk, tr, zh-Hans, zh-Hant, ja, ko, id, th, vi. `keys.json` holds 2,726 English strings read out of the window's source (element text, title, placeholder, aria-label and alt in templates, command and menu labels, sentences in literals, 142 templates with ${...} turned into numbered {0} placeholders) and from the engine where its text reaches the window (146 command labels, 173 error messages, 50 progress and task labels, 267 preset names and 45 preset groups); each locale maps the key's index to its translation, written per language group by three Sonnet agents with Lightroom's own terms as the reference, and checked by script (every index present, placeholders and trailing ellipses kept). TODO next version: the runtime (`src/i18n/index.ts`: the chosen language loaded before the app is shown, so English never shows first; the DOM translated as it is built, text nodes and those four attributes, templates matched by pattern, user content such as file names, keywords, metadata, folders and chat left alone), a Language choice in Preferences, `<html lang>`, dates and numbers through Intl in the chosen locale, a layout pass in German, Finnish and Thai, and a review of terms that read wrong (Russian has Develop as "Разработка", Lightroom uses "Обработка").

### Remove: Shadows and Reflections, Refresh, a steady Variations row (v0.34.0)
- refers-to: src/modules/develop/tools.ts :: Spot (shadows, seed), removeRow, variantsRow, syncVariants, fill; src/styles/lit-develop.css :: .fl-spot-vars .fl-seg-sm
- kind: rationale, removed-bug
- logged: v0.34.0 · 2026-10-14

The Healing drawer's Remove options are one row, Detect Objects and Shadows and Reflections, and new Remove spots carry both flags. Refresh now sends the spot's seed plus one and stores the seed the engine answered with, so each press gives three new fills (before, it repeated the same three). The Variations row used to appear only when a fill finished, which pushed Visualize Spots, the row below and the Layers panel down by 34 px about 38 s after the click (0.0009, not counted as input); it now stays in place whenever the mode is Remove, with Refresh disabled until there is a fill, and its segment has a fixed 26 px height so the buttons arriving do not move it either. Checked under 4x CPU and slow network on the Messi photo: Remove with both options, three variations after 38 s, Refresh gave three new fills (seed 1) after 35 s, no layout shift without input, no page errors.

### Flash and Window Blend in the Photo menu (v0.33.0)
- refers-to: src/modules/shared/ai.ts :: photo.flashBlend; src/app.ts :: Photo menu
- kind: rationale
- logged: v0.33.0 · 2026-10-14

Photo, Flash and Window Blend (two or more selected) asks for the flash frame (a list of the selected files, or the Flash fired tag), Light from flash 50, Colour from flash 100, Pull the windows, Window stops 1 (-1 to 3 in halves), Auto tone and Create stack, then starts `ai.flashBlend` as a job like the other merges. The window stops label was shortened after a first look showed it cut off. Checked under 4x CPU and slow network: four frames selected from the grid, the flash frame chosen in the list, the new DNG in the grid 4 s after Blend, no page errors; one layout shift entry of 0.

### Retouch Skin in the Photo menu (v0.32.0)
- refers-to: src/modules/shared/ai.ts :: photo.retouchSkin; src/app.ts :: Photo menu
- kind: rationale
- logged: v0.32.0 · 2026-10-14

Photo, Retouch Skin opens a form (Smooth skin 40, Reduce shine 0, Heal blemishes on, Blemish sensitivity 50, Keep freckles and moles on) and runs `retouch.skin` on the selection as one background job, then a toast counts the photos, the heals and the photos without a face. Every row stays visible whatever is ticked (a hidden row would resize the dialog). Checked under 4x CPU and slow network: Describe "portrait of a woman with freckles" (the sort was Relevance within 3 s, the six new photos indexed on first use), Select All, Retouch Skin, the toast after 78 s for 8 photos ("7 photos, 79 blemishes healed, 1 without a face"), no page errors; one shift without input, 0.001 on the Navigator picture swapping. A first run that selected all 54 photos before the filter had answered (the first description search after start also loads the text model, about 1 s, behind any running indexing) took 4.5 minutes, about 5 s a photo.

### Describe filter and Find Similar Photos (v0.31.0)
- refers-to: src/modules/library/filterbar.ts :: Describe tab, wireDescribe, applyDescribe, searchStatus, searchAction, focusDescribe; src/modules/library/index.ts :: SORTS (Relevance), sort select follows library.sort, view.describe, photo.findSimilar; src/state/library.ts :: Filter.describe; src/styles/lit-library.css :: .fl-fb-desc; src/app.ts :: Edit menu
- kind: rationale
- logged: v0.31.0 · 2026-10-14

The Library Filter gets a Describe tab beside Text (Edit, Find by Description, Alt+Mod+F): one field for what is in the photo, a status line and one button. Typing (350 ms debounce) sets `filter.describe` and switches the sort to Relevance, remembering the sort that was on; clearing it puts that sort back. The sort select now follows `library.sort` on every list, which it did not before (it was set once at start). The status line reads the engine (`search.status`, start true when a description is typed, so indexing begins on first use): Needs the search model with Install Model, Indexing with live progress from the task events, N of M indexed with Index Now, or All N indexed with the button disabled; when indexing or the download finishes the grid refreshes. The row never wraps and the note truncates, the button keeps a minimum width, so nothing below moves when the text changes. Edit, Find Similar Photos shows the active photo first and the most similar after it, as an ids source in that order (Custom Order sort, which the engine now honours for ids sources). Checked under 4x CPU and 150 ms / 200 KB/s with the index emptied first: progress from 12 to 50 of 50, "a beach at sunset" gave u5 alone with Relevance selected, the hugging query gave u4 then u3, clearing restored Capture Time, Find Similar on u1 gave its two copies and the second portrait first; no page errors. Layout shifts without recent input: 0.0005 when the grid's result changed more than 500 ms after the last key (the throttled reply arrives late, so it is not counted as input; that is the result appearing, not a flash), 0.001 on the Navigator picture swapping, and three of 0 to 0.0001 on the filmstrip count text.

### Proofing commands and client comments (v0.30.0)
- refers-to: src/modules/shared/proofing.ts :: registerProofing; src/modules/library/comments.ts :: thread key and reply form; src/app.ts :: File menu
- kind: rationale, known-shift
- logged: v0.30.0 · 2026-10-14

File, Export Proofing Gallery (title, a note to the client, image size, file names, an optional folder) and File, Import Client Selections (a file path or pasted text, with switches for flags and stars). Comment threads are keyed by collection and name, since every client thread has collection 0, and client threads have no reply box. A "building" toast was dropped: when the job finished, the taller "ready" toast pushed it up (0.0044 and 0.002); the task display already shows progress. Known, everywhere in formlit: a new toast pushes the ones still showing up the screen. Checked under 4x CPU and slow network: export from the File menu, import from it, no layout shift, no page errors.

### Astro Stack in the Photo menu (v0.29.0)
- refers-to: src/modules/shared/merge-dialog.ts :: ASTRO_OPTS, Kind astro; src/modules/shared/ai.ts :: photo.astroStack; src/app.ts :: Photo menu
- kind: rationale
- logged: v0.29.0 · 2026-10-14

Photo, Astro Stack uses the merge dialog with its own options: Align on the Stars, Keep the Landscape Sharp, Combine (Reject Outliers, Median, Average), Auto Crop and Create Stack, with a preview stacked from 900 px proxies and stretched from the median so the faint sky shows. Checked under 4x CPU and slow network: eight frames selected, the preview in 6 s, Merge made the new DNG in 33 s; no layout shift and no page errors.

### Session panel and commands (v0.28.0)
- refers-to: src/modules/library/session-panel.ts :: registerSessionCommands, SessionPanel; src/modules/library/sources.ts :: SessionPanel first; src/app.ts :: File and Library menus
- kind: rationale
- logged: v0.28.0 · 2026-10-14

The Session panel sits above Catalog: the session's name, then Capture, Selects, Output and Trash with counts (Output counts files on disk, since exports are not in the catalog unless asked). A click shows that folder alone. The state comes from `session.state`, refreshed 250 ms after a session event or a catalog change. The session's path was first shown as a note under its name and wrapped over the Capture row; it was removed. Checked under 4x CPU and slow network: Selects showed only its photo, Library, Move Back to Capture updated the counts, File, New Session made the folders and switched the panel; no layout shift without input and no page errors.

### Enhance names its denoiser (v0.27.0)
- refers-to: src/modules/shared/merge-dialog.ts :: EnhanceDialog note
- kind: rationale, known-shift
- logged: v0.27.0 · 2026-10-14

The Enhance note says Denoise uses the learned SCUNet denoiser once it is installed and a classic one otherwise, since results differ a lot. Checked under 4x CPU and slow network: the dialog opened, the preview arrived in 35 s, Enhance made the new DNG; no page errors. Known: when the task finishes and the new photo becomes active, minutes after the click, the view moves 0.0055 (logged with the People list shift, 0.0035).

### Edit Edge Points, the pending mask entry, and the Develop photo switch (v0.26.3)
- refers-to: src/modules/develop/masks.ts :: edgeEd, edgeKey, toggleEdge, edgeCommit, edgeDown, drawEdge, shapeControls (Edit Edge Points, Reset Edge), ghost, ghostStart, write guard, sync (is-finding); src/modules/develop/view.ts :: setPhoto(render), placeholder, thumbOf, Img.swap(still); src/modules/develop/index.ts :: open; src/styles/lit-develop.css :: .fl-masks.is-finding
- kind: rationale, removed-bug
- logged: v0.26.3 · 2026-10-14

Edit Edge Points sits under an AI mask component's edge sliders. It loads the saved outline, or asks `develop.maskOutline` for one, and draws the outline with a dot at each point. Drag a dot to move the edge (written live as a drag, saved on release), click the outline to insert a dot there and keep dragging it, Alt-click a dot to remove it (an outline keeps at least three), Reset Edge to remove the outline. The editor closes when another component or mask is selected. Checked under 4x CPU and slow network on a portrait's Subject mask: 56 dots, a drag saved its outline, a click added a dot (57), Alt-click removed it (56), Reset cleared it; no layout shift and no page errors.

The two shifts logged in v0.26.1, both fixed. (1) AI masks: the panel now shows a pending entry the moment a mask is asked for (a `ghost` copy of the masks with the new component, labelled "(finding)", never written to the engine; the panel is inert while it shows); the result replaces it in the same place. Object click and Subject: no shift. (2) Entering Develop: the cause was not an aspect estimate as logged; the view kept the previous photo until the new photo's settings loaded, then resized to the new photo about 400 ms after the key. The view now switches to the new photo at once without rendering (`setPhoto(p, false)` before `develop.open`), shows its cached thumbnail in the new frame, and the render replaces it at the same size; `swap` takes a check run after decoding so a late thumbnail cannot cover a newer render. Three runs: every shift inside the input window. Still open: opening the People list adds its rows after detection (0.0035, below the fold).

### Objects mask by click, and two shifts found (v0.26.1)
- refers-to: src/modules/develop/masks.ts :: objectFrom (points or box), up, object hint
- kind: rationale, known-shift
- logged: v0.26.1 · 2026-10-14

The Objects mask only acted on a dragged box; a click did nothing. A press that moves 6 px or less is now a click and sends its point, so the object under it is selected (a wall click took 11 s under 4x CPU and selected the wall). Two layout shifts without input were measured and not yet fixed. (1) Every AI mask result arrives seconds after the click and inserts the new mask row above the creation buttons and its controls below, so the panels below move (0.079); a pending row at click time would keep it inside the input window. (2) Entering Develop lays the image out from an estimated size and corrects it about 400 ms later, a 7 px move (0.071); `native()` falls back to the previous aspect before the geometry arrives.

### Skin Tone in the Color Mixer, the picker, and slider thumbs off the layout path (v0.26.0)
- refers-to: src/modules/develop/panels.ts :: Color Mixer skin block; src/modules/develop/skin-tool.ts :: SkinPickerTool; src/modules/develop/index.ts :: develop.tool.skin; src/modules/develop/tools.ts :: WbPickerTool.down; src/styles/lit-develop.css :: .fl-sl-track container-type, .fl-sl-thumb translate
- kind: rationale, removed-bug
- logged: v0.26.0 · 2026-10-14

Skin Tone sits under Point Color: Pick, Skin Hue, Skin Range, and Hue, Saturation and Lightness Uniformity. Pick sets the hue from a click on the photo, and if all three uniformities are at 0 it starts Hue Uniformity at 50 so the pick visibly does something. The result goes in a toast, or stays in the drawer with Shift-click to keep picking.

Two layout shifts found while measuring, both fixed. (1) The White Balance selector, and the new skin selector built on it, closed the tool drawer when the engine replied, well after the click, so every panel below jumped up 113 px. The tool now closes within the click itself. (2) Slider thumbs were placed with `left`, so every value set from outside (a pick, Auto, a preset, undo) counted as a layout shift. The thumb now moves with the `translate` property in container units (`100cqw` of the track, which is now an inline-size container), so it never touches layout; hover scaling still composes. Checked: thumbs sit exactly at their fraction (Exposure -0.40 at 46.0 percent, Contrast -5 at 47.5, Highlights -50 at 25.0). After both fixes, a pick, a Lightness Uniformity change and the panel updates showed no layout shift and no page errors under 4x CPU and slow network.

### src/modules/shared/merge-dialog.ts and ai.ts · Focus Stack (v0.25.0)
- refers-to: src/modules/shared/merge-dialog.ts :: Kind focus, FOCUS_OPTS, ask; src/modules/shared/ai.ts :: photo.focusStack (Alt+Mod+M); src/app.ts :: Photo menu
- kind: rationale
- logged: v0.25.0 · 2026-10-14

Photo, Focus Stack reuses the merge dialog: Auto Align, Auto Crop and Create Stack (on by default, since the frames are rarely wanted beside the result), a shooting note, and the engine's 900 px preview. Verified under 4x CPU and slow network with a three-frame 16-bit TIFF bracket: the dialog opened with the three options ticked, the preview arrived sharp across the frame, Merge produced the 1519 x 1016 DNG stacked with its frames, the grid showed it, no page errors. Seen on the way: while the frames are still grouped in a stack the grid shows only the top frame and Focus Stack stays disabled with one photo selected, as it should.

### src/state/develop.ts and src/modules/develop/layers.ts · editing layers (v0.24.0)
- refers-to: src/state/develop.ts :: PHOTO_ONLY, Layer, layer, layers, layerable, target, read, selectLayer, editingName, value, set, patch; src/modules/develop/curve.ts :: get; src/modules/develop/layers.ts :: LayersPanel; src/modules/develop/index.ts :: panel placement; src/styles/lit-develop.css :: .fl-layer-*, .is-layer-editing
- kind: rationale
- logged: v0.24.0 · 2026-10-14

The develop session has an editing target, as in Capture One. With a layer selected, `value`, `set`, `patch` and `read` work on that layer's settings for layerable paths, falling back to the photo's value where the layer holds none (the engine's deep merge). Photo-only paths (white balance, crop, geometry, lens, noise reduction, profile, treatment, masks, layers) still edit the photo. So all the existing sliders, the curve (its getter now uses `read`) and the panels work on a layer without changes of their own. History labels start with the layer name. The Layers panel sits under the Histogram: a Photo row, one row per layer (eye, name, opacity), and for the selected layer Opacity, Mask (whole photo, Subject, Sky, Background, People, or any mask from the Masking tool, so brushes and gradients reach layers through it), Invert, Rename, Duplicate and Delete. New Layer goes through `develop.addLayer` after a flush, so the engine copies the settings; opacity, visibility, copied masks and deletion are `develop.patch('layers', ...)` writes, so they debounce and undo like any slider. While a layer is selected, a banner names it and the right column gets an accent edge, because the sliders look the same either way. Verified under 4x CPU and slow network on photo 5: New Layer selected itself with the banner and edge; typing +1.25 in Exposure changed the layer only, the photo staying at -0.40; Mask Subject and opacity 55 reached the engine; Back to Photo showed -0.40 again; a base Contrast of 15 left the layer's -5 alone; reselecting the layer showed +1.25; the preview lit the subject only; no layout shift, no page errors. Test layers and settings were removed afterwards.

### src/modules/develop/masks.ts · edge sliders and the Refine Edge brush (v0.23.0)
- refers-to: src/modules/develop/masks.ts :: Op, BITMAP_KINDS, sync (opList, add row), shapeControls (edge sliders), wireShapeControls (data-int); src/styles/lit-develop.css :: .fl-mask-comp .cv-seg; src/ui/icons-lit.ts :: maskRefine
- kind: rationale
- logged: v0.23.0 · 2026-10-14

An AI component shows Refine Edge (0 to 100), Shift Edge (-100 to 100) and Feather (0 to 100). They are written as whole numbers (`data-int`) under the history label "Mask Edge". The add row gains a Refine Edge Brush button that adds a brush component with op `refine` to the selected mask. A brush component after the first offers a fourth mode, Refine, and its hint says what painting does. With four modes the segment overflowed the 311 px column ("Refine" was clipped), so the modes now sit on their own row under a Component sub-heading, and the buttons may shrink with an ellipsis as a last resort. Verified under 4x CPU and slow network on photo 5: a Subject mask showed the three sliders; dragging Shift through 20, 40 and 60 kept the same slider element, with no nodes removed from the options; the engine stored refine 50, shift 60 and feather 35; Refine Edge Brush added "Refine Edge: Brush" with Refine selected, and one painted stroke reached the engine as a refine component with one stroke; the segment fit with no truncated label; no layout shift, no page errors. The test's masks were removed afterwards.

### src/modules/shared/captions.ts · code replacements and required fields in the window (v0.22.0)
- refers-to: src/modules/shared/captions.ts :: registerCaptions, warnMissing, fieldLabel; src/modules/shared/export.ts :: exportWith, library.exportPrevious; src/modules/library/inspect.ts :: run, DetailCache.forget; src/app.ts :: Metadata menu
- kind: rationale, removed-bug
- logged: v0.22.0 · 2026-10-14

Five Metadata menu commands over the engine's `codes.*`: Code Replacements (edit or create the active set, the delimiter, on or off), Choose Code Set (switch or delete), Import Code Replacements (a file path, since the window cannot read local files by itself), Required Fields (checkboxes for the 16 fields agencies ask for most, plus Refuse Export), and Check Required Fields. All use `askForm`, so no new dialog code. Export from the dialog or with Previous first asks the engine which photos miss required fields; with Refuse Export off it asks "Export them anyway?", with it on the engine refuses and its message is shown. The Metadata panel toasts `unknownCodes` after a save.

Found while testing: after a metadata edit the panel kept showing the text as typed, because `DetailCache` is keyed by the library revision and the panel re-read before the revision moved. That was invisible while the stored text always equalled the typed text; with codes the stored text differs. `run` now forgets the edited photos' cached details and reloads, so the panel shows the expanded caption. Verified under 4x CPU and slow network: the dialog listed the saved set (4 lines) and saved it; typing `=23= scores on the =bos= at =crypto= on {date} =zzz=` in Caption showed the full roster text and date in the panel, with a toast naming `zzz`; Required Fields saved Caption, Headline and City; Export with Previous on all 7 photos asked "7 of 7 photos are missing Headline (7), City (7), Caption (6). Export them anyway?"; no page errors.

### src/modules/library/cull-view.ts · the Cull view (v0.21.0)
- refers-to: src/modules/library/cull-view.ts :: CullView; src/modules/library/index.ts :: View 'cull', view.cull (K), setView, selectionChanged, onKey; src/styles/lit-library.css :: .fl-lib-cull, .fl-kw-chips; src/ui/icons-lit.ts :: viewCull
- kind: rationale, removed-bug
- logged: v0.21.0 · 2026-10-14

Phase 1 item 2 of the research plan: culling was the most-cited chore (S14, S16, S17, S19, S43) and pros named speed between frames and per-face eye and focus checks as why they pay for outside cullers (S32). The view walks the photos in burst order from `cull.groups`, not grid order, so each burst is reviewed together; Up and Down land on a burst's best frame. P, X and the ratings flag only the frame on screen (`photo.flag` with that one id, never the selection) and always advance, unlike the global auto-advance setting, because a cull pass is one decision per frame. Shift+P keeps the frame on screen as a pick, rejects the rest of its burst and jumps to the next burst. Speed comes from preloading: the previews two behind and five ahead are decoded off-screen through `Image.decode()`, and the Viewer swaps only decoded images, so the old frame stays until the new one is ready. Face tiles are CSS background crops of the same preview at 1.6 times the face box, so they cost no request. Every region has a fixed size (34 px head, 148 px face column, 84 px strip, 26 px key row, the best badge reserved with `visibility`), so moving between photos with and without faces changes nothing outside the view.

Verified under 4x CPU and a 150 ms, 200 KB/s network on the 7-photo test catalog. Bursts and best frames matched the engine. Frame to frame took 61 to 136 ms including the test's 10 ms polling. P picked and advanced; Shift+P picked one frame, rejected the other and moved on; the engine's flags matched the window. Escape returned to the grid. No page errors and no layout shift without input. The one slow step (about 1 s) came when keys were pressed every 80 ms faster than the emulated 200 KB/s link could deliver a 2560 px preview. Face tiles were checked with a synthetic face list written into one test photo, because the faces model download was refused in the test sandbox; the fixture was replaced by a real analysis afterwards.

Found while measuring: the Keywording panel's suggestion chips wrapped from one row to three as the active photo changed, pushing the Keyword Set and the next panel down by 52 px (a layout shift without input, in Loupe too). `.fl-kw-chips` is now a fixed three-row box (74 px), as Lightroom's 3 by 3 suggestion grid is.

### src/ui/shell.ts · filmstrip collapse, top or bottom, and the hidden-row fix (v0.20.0)
- refers-to: src/ui/shell.ts :: AREAS, ShellArea, ShellLayout.stripCollapsed, stripTop, stripResizer; src/styles/lit-shell.css :: --fl-strip-row, is-filmstrip-collapsed, is-filmstrip-top; src/ui/filmstrip.ts :: head buttons; src/app.ts :: view.filmstripCollapse, view.filmstripTop; src/modules/shared/workspace.ts :: filmstrip head menu
- kind: rationale, removed-bug
- logged: v0.20.0 · 2026-10-13

Bug found while adding this: the v0.19.0 handle writes `--fl-filmstrip-h` inline on `.fl-app`, and an inline custom property beats the `.is-filmstrip-hidden` rule that set it to 0, so after any resize F6 hid the filmstrip but left its row empty. The app grid now sizes the row from `--fl-strip-row`, which defaults to `--fl-filmstrip-h` and is overridden by the classes (28 px collapsed, 0 hidden); the inline height stays untouched, so expanding or showing again returns to the dragged height.

Collapse keeps the strip laid out at its full height inside a clipped 28 px box (`visibility: hidden`), so expanding never rebuilds or re-measures thumbnails: verified 0 nodes removed from the strip across collapse, reload and expand. Top or bottom is pure grid placement (explicit `grid-row` on the five shell children with the rows reordered), no DOM move, so the grid, its scroll and listeners survive the switch; the handle moves to the bottom edge and the drag direction flips. Both are areas in `formlit_layout` and fields in workspaces; Default resets them, Working with Claude collapses the filmstrip to give the dock room. Verified under 4x CPU and slow network: collapse button, reload, double-click on the header, move to top, resize from the top, right-click menu ticks, F6 with no empty row, Alt+F6, Default, no page errors.

### src/ui/shell.ts · layout in and out
- refers-to: src/ui/shell.ts :: ShellLayout, layout, applyLayout, saveAreas, LAYOUT_KEY
- kind: explainer
- logged: v0.18.0 · 2026-10-13

`layout()` reads the inline width and dock-height variables (null means the stylesheet default) and the hidden-area classes; `applyLayout` sets any subset, clamps widths to the resizers' 200 to 520 px, and writes the same keys the resizers write, so a workspace and a drag agree. Hidden areas are now persisted (`formlit_layout`) and restored in the constructor before first paint, so a restart opens the same layout with no jump.

### src/modules/shared/workspace.ts · workspaces
- refers-to: src/modules/shared/workspace.ts :: BUILTIN, registerWorkspace, workspaceMenu; src/app.ts :: Window menu
- kind: rationale
- logged: v0.18.0 · 2026-10-13

Built-in workspaces change only the layout (and Solo Mode where it is the point, as in Editing), never which panels are hidden or their order, so trying one never loses an arrangement; saved workspaces carry everything. Saved ones live in the engine's preferences so they survive a cleared browser and are shared by every window; each gets a command (`workspace.user.<slug>`) added when it is saved or loaded and removed when deleted, so the Window menu's Workspace submenu is plain command ids. Opening the dock goes through the existing commands (`agent.chat`, `view.terminal`) so the dock mounts its tabs as usual. A MutationObserver on the panel columns applies the saved order when a module mounts its panels, including Develop's, which mount after an await. Verified under 4x CPU and slow network: hiding, dragging, Solo Mode, all built-ins, save, apply, reload and reset, with no layout shifts and no errors.

### src/ui/icons-lit.ts · the AI icons
- refers-to: src/ui/icons-lit.ts :: agent, agentChat, aiChip; src/ui/shell.ts, src/ui/terminal-dock.ts, src/modules/develop/panels.ts
- kind: rationale
- logged: v0.18.0 · 2026-10-13

The owner asked for a better AI icon than the three-star sparkle. Candidates were drawn and compared at 14, 16, 24 and 48 px in the accent and text colours: a robot head, an orbit, a framing reticle and a node graph. The aperture was ruled out because Develop already uses one. The head and a matching speech bubble read clearly at 14 px and say "assistant" without sparkle clichés; Claude Code gets the head, Chat the bubble. Local-model features (Denoise, Build Depth) are not the agent, so they get a processor chip that says "runs on this computer". The vendored `sparkle` in `icons.ts` stays defined but unused.

## src/modules/shared/templates.ts, keyword-sets.ts, export.ts · templates {#shared-templates}

### src/modules/shared/templates.ts · template commands
- refers-to: src/modules/shared/templates.ts :: registerTemplateActions; src/app.ts :: buildMenus (Library, Metadata, Develop); backend/app/engine/cmd_templates.py
- kind: explainer
- logged: v0.11.0 · 2026-10-13

Library, New Shoot from Template (Alt+Shift+Mod+N) and New Smart Collection from Template; Metadata, Apply Metadata Template and Apply Keyword Set; Develop, Noise Reduction by ISO. Each fetches `template.list` for its kind before opening the shared form dialog, so the dialog opens complete, and the form's preview line shows the chosen template's description (or a keyword set's words). Results come back as one toast; collections and keywords appear through the engine's change events.

### src/modules/library/keyword-sets.ts · built-in sets from the engine
- refers-to: src/modules/library/keyword-sets.ts :: KeywordSets.render, loaded
- kind: rationale
- logged: v0.11.0 · 2026-10-13

The built-in keyword sets now come from the engine (one list for the window and agents). Until they arrive, a remembered set that is not loaded yet is kept as the select's only extra option instead of falling back to Recent Keywords, so the visible choice never swaps; checked under 4x CPU and a slow network, the selected text stayed the same throughout.

### src/modules/shared/export.ts · preset groups
- refers-to: src/modules/shared/export.ts :: syncAll
- kind: explainer
- logged: v0.11.0 · 2026-10-13

Each export preset row shows its group (General, Client Delivery, Print, Licensing, Web and Social, or User) and carries its description as the tooltip.

### src/modules/library/importer.ts, shared/photo-dialogs.ts · template lists before paint
- refers-to: src/modules/library/importer.ts :: fillTemplates, show; src/modules/shared/photo-dialogs.ts :: library.rename; src/modules/shared/templates.ts :: patternOptions
- kind: rationale
- logged: v0.12.0 · 2026-10-13

The import dialog's naming and folder selects and the Rename Photos template list come from `template.list` (cached per session by `patternOptions`). The import dialog awaits them before its first `open`, so the selects never change while visible; the old short lists remain as a fallback when the engine call fails, and an old entry is kept only when neither its pattern nor its label is in the engine list (so "Shoot Name - Filename" appears once). Filename (unchanged) maps the engine's `{name}` to the dialog's empty pattern, which stored import preferences use.

## src/modules/develop/view.ts, index.ts · Reference View {#develop-reference}

### src/modules/develop/view.ts · the reference pane
- refers-to: src/modules/develop/view.ts :: Compare 'ref', setReference, refRect, renderReference, referenceChanged; src/styles/lit-develop.css :: .fl-dv-before.is-empty
- kind: rationale
- logged: v0.12.0 · 2026-10-13

Reference View reuses the Before pane: the active photo takes the right half exactly as in Left/Right, and the left half fits the reference photo by its own aspect, rendered with its stored settings at the pane's size. Whenever the pane's content changes source (into or out of Reference View, or a new reference) it is marked `is-empty`, which hides its image until the right render has decoded; so neither a stale Before image nor the previous reference is ever shown, and the pane is resized only after the new image is in (checked under 4x CPU: the pane became visible only with the new image). The tags read Reference and Active. The reference re-renders when its revision changes and the active photo renders.

### src/modules/develop/index.ts · commands and the agent hook
- refers-to: src/modules/develop/index.ts :: develop.referenceView, develop.setReference, develop.matchReference, showReference; src/app.ts :: agent.show
- kind: explainer
- logged: v0.12.0 · 2026-10-13

Reference View (Shift+R, and Reference in the compare segment) uses the active photo as the reference when none is set and says so; Set as Reference Photo fixes the active photo; Match Look to Reference runs the engine's `develop.match` from the reference to the selected photos (not the reference itself) and reports the distance before and after. `show_in_window` with `reference` reaches `showReference` through the `agent.show` event so an agent can put a match and its reference side by side.

### src/modules/develop/index.ts · the reference follows its edits
- refers-to: src/modules/develop/index.ts :: mount (photos.changed); src/modules/develop/view.ts :: referenceChanged
- kind: rationale
- logged: v0.13.0 · 2026-10-13

When the engine reports `develop` or `edited` changing on the reference photo (an agent, Sync, undo, or the person editing it in another window), the reference pane re-renders at once instead of waiting for the active photo's next render. It swaps in place without hiding the pane, so an update never blanks it (checked under 4x CPU: hidden 0 times).

### src/ui/preferences.ts · identity
- refers-to: src/ui/preferences.ts :: identity; backend/app/engine/cmd_templates.py :: identity, keep_identity
- kind: explainer
- logged: v0.13.0 · 2026-10-13

### src/ui/chat-pane.ts, terminal-dock.ts · the Chat tab
- refers-to: src/ui/chat-pane.ts :: ChatPane; src/ui/terminal-dock.ts :: showChat, closeChat, select, send, syncAsk; src/modules/shared/terminal.ts :: agent.chat; src/styles/lit-dock.css :: .fl-chat*
- kind: rationale
- logged: v0.15.0 · 2026-10-13

The Chat tab is a dock tab without a terminal: `select('chat')` hides the terminals and shows the pane, and the Ask line sends to the chat when the Chat tab is on (to the Claude Code tab otherwise). The pane only ever appends: a user bubble on `chat.start`, text appended to the current text node on each `chat.delta`, a chip per `chat.tool` whose class changes on `chat.toolDone`, and a meta line on `chat.done`; nothing already shown is rebuilt (checked under 4x CPU: no nodes removed from the log while an answer streamed, no layout shifts). It scrolls only when the reader is already near the bottom. New Chat is the one place the log is cleared. A user bubble holds the typed words and, when photos are selected, a muted note ("with 7 selected photos") from the dock's `note()`; the ids themselves go only to Claude through `context` (v0.16.0). A tool chip with `photos` is followed by a strip of up to eight thumbnails (`thumbUrl`, so they share the grid's cache) and a +N count; ids the window does not hold are skipped. One delegated click handler on the log selects the strip's photos (`library.select` only, then add) and makes the first active (v0.17.0). `chat.state` restores the transcript once, when the tab first opens after a reload.

Preferences, AI agents also holds Claude Code in formlit (v0.14.0): a status line from `claudecode.status` and three fields (Starts in folder, Claude Code program, Start with message) saved on change, each save refreshing the status line so a bad path is reported at once.

Preferences, Metadata holds Creator, Email and Website: the `identity` preference the metadata templates, New Shoot from Template and agents use for {creator}, {email} and {url}. Saved on change as one object (an emptied field clears it); a field being typed in is not overwritten when the stored values arrive.

---

## src/ui/terminal-dock.ts, src/modules/shared/terminal.ts {#ui-terminal-dock}

### src/ui/terminal-dock.ts · ported from Format
- refers-to: src/ui/terminal-dock.ts :: TerminalDock; Format frontend/src/ui/terminal-dock.ts
- kind: explainer
- logged: v0.7.0 · 2026-10-12

One xterm.js terminal per tab, each mounted once into its own host and shown or hidden with `hidden`, never rebuilt; tabs and hosts are appended and removed one node at a time. The dock adds Format's pieces formlit lacked: a Claude Code button, an Ask line, a resize handle, and an empty note when every tab is closed. Colours come from the theme tokens at mount time. `ensure` adopts tabs the engine already has (a reload keeps its shells), and the socket replays the scrollback first.

### src/ui/terminal-dock.ts · keys inside a terminal
- refers-to: src/ui/terminal-dock.ts :: isToggle, constructor (stage keydown), mount (attachCustomKeyEventHandler); src/app.ts :: onKey
- kind: warning-context
- logged: v0.7.0 · 2026-10-12

xterm types through a textarea, and `App.onKey` still runs shortcuts that include Mod while focus is in a text field, so Ctrl+C, Ctrl+A or Ctrl+Z in a shell on Linux and Windows would have run formlit's Copy Settings, Select All or Undo. The stage stops keydown from bubbling to the document for every key except Mod+J, and xterm is told to ignore Mod+J, so the shell owns its keys and the one dock shortcut still hides it.

### src/ui/terminal-dock.ts · Ask line
- refers-to: src/ui/terminal-dock.ts :: send, claude; src/modules/shared/terminal.ts :: context
- kind: rationale
- logged: v0.7.0 · 2026-10-12

The Ask line goes to `claudecode.open` with the text as `prompt`: the engine starts Claude Code with it as the first message, or types it into the running tab followed by Enter. The selected photo ids are appended on the same line in parentheses (up to 200), because a line break typed into Claude Code's input would not reliably stay part of one message.

### src/ui/shell.ts · the dock row
- refers-to: src/ui/shell.ts :: SHELL (.fl-dock), setDock, dockResizer; src/styles/lit-dock.css; src/styles/lit-tokens.css :: --fl-dock-h, --fl-dock-open-h
- kind: rationale
- logged: v0.7.0 · 2026-10-12

The dock is a fixed row of the app grid between the filmstrip and the status bar, sized by `--fl-dock-h`: 0 while hidden, `--fl-dock-open-h` (280 px by default, dragged and remembered in `formlit_dock_h`) while open. Opening it shrinks the main area in one step at the person's request and nothing else moves; the dock's own rows (head, stage, Ask line) are fixed heights so the terminal never jumps when tabs come and go. Verified under 4x CPU throttling and a 150 ms, 200 KB/s network: no layout shift without input and no node removed from the dock while opening, typing, hiding and starting Claude Code.

---

## v0.36.0 window changes {#v0-36-0}

- modules/shared/ai.ts: Apply My Style... in the Photo menu (amount, photos to learn from), busy line while it runs, toast with how many photos it learned from; Retouch Skin gains Largest spot (% of face).
- modules/library/smart.ts: rule field Shows with looks like and doesn't look like (the engine's describe rule).
- ui/toast.ts: new toasts go on top of the stack (prepend) and the oldest drops from the bottom, so a new toast no longer pushes the ones already showing up the screen.
- i18n: keys3.json and locales3/*.json carry the strings added in v0.36.0 (25 languages, loaded beside the first two catalogs). Plural placeholders glued to a noun become empty at run time, so in Czech, Danish, Norwegian, Polish and Swedish a plural count reads with the singular noun; a native check is still open. Checked in German: the Photo menu shows Meinen Stil anwenden... and the dialog is translated.

---

## v0.37.0 window changes {#v0-37-0}

- library/people.ts: the People list loads at startup and on every people change, open or closed, so opening the panel shows its faces at once. The logged 0.0035 shift came from rows arriving after the panel opened; measured now under 4x CPU and 150 ms / 200 KB/s: none in 4 s after opening.
- shared/tasks.ts actionToast prepends like toast(), so a finishing task's toast no longer pushes the others up. The Enhance-finish shift (0.0055) was logged together with a toast arriving as the new photo became active; a virtual copy added and undone under throttling shows no shift now. The full Enhance run was not repeated.
- shared/export.ts: Send by FTP in Post-Processing (server, user, password, remote folder, TLS). shared/proofing.ts: Most picks.
- i18n plural forms: a translation may write {N:one=...;few=...;other=...}; the form is chosen with Intl.PluralRules for the language and the value of placeholder N, other as the fallback. keys4.json and locales4 hold the 17 counted strings (photo{1} and the like) in all 25 languages with these forms; they are added before the older catalogs so they win. Checked: sv 1 foto, 3 foton; pl 1 zdjęcia, 5 zdjęć; cs 3 fotografie, 22 fotografií; de 3 Fotos; fr, ru, ja as expected. keys5 and locales5 carry the v0.37.0 strings.

## v0.38.0 window changes {#v0-38-0}

- shared/ai.ts: Each window its own exposure in Flash and Window Blend. shared/export.ts: Send by FTP or SFTP with Protocol, Port, Private key file and Trust this server the first time. develop/tools.ts: Sample from (Anywhere, Above, Below, Left, Right) in the Remove row; `sampleArea` turns the choice into a box beside the spot (gap 1.6 brush sizes, span about 6). output/book.ts: Colour (RGB or a CMYK profile from book.options).
- i18n: keys6 and locales6 carry the new strings. keys7 and locales7 are terminology fixes from a review of the 178 most visible strings (menus, menu items, panel titles) against Lightroom's usual terms: 31 in 12 languages (for example it Redo Ripeti, de Presets Vorgaben, zh-Hant Filmstrip 底片列), plus Russian Develop strings moved from разработка (software development) to обработка, which the reviewer had proposed the other way. They are added both first (templates, where the first match wins) and last (exact strings, where the last write wins). This was a machine review, not a native speaker's.

## v0.39.0 window changes {#v0-39-0}

- output/book.ts: PDF/X-1a check box, shown once a CMYK profile is chosen.
- The Enhance-finish shift, measured at last on a 480 x 320 photo so Denoise finishes (4x CPU, 150 ms, 200 KB/s): the shift came from a grid cell being rebound to another photo when the list changed, not from the new photo itself. thumbs.ts dropped the old image on rebind, so the img collapsed to 12 x 12 and grew again (two shifts, 0.0016 together). It now keeps the old box (hidden, is-loaded off) until the new thumbnail decodes: one resize to the new photo's aspect, 0.00014. state/library.ts: refreshSoon bumps the request sequence, so a refresh already in flight is dropped when a newer one is scheduled (the import, the capture-time copy and the stack arrive as three changes). The remaining 0.00014 is a cell showing a different photo with a different aspect.
- i18n keys8 and locales8 (Develop terminology, 22 languages) load with keys7 in `fixes()`.

## v0.40.0 window changes {#v0-40-0}

- shared/ai.ts: Check My Style in the Photo menu (busy line, then a toast with the three error pairs). i18n: keys9 and locales9 are the native reviewers' catalog (written by ./formlit i18n import, loaded last inside `fixes()`); keys10 and locales10 carry the v0.40.0 strings in 25 languages, loaded after keys6.

## v0.41.1 thumbnail boxes sized before load {#v0-41-1}

- A health pass found one shift left on a cold load (4x CPU, 150 ms, 200 KB/s): 6.3e-5, the filmstrip thumbnail of a portrait growing from 12 x 12 to 54 x 69 when its image arrived, every load. `aspect-ratio` with only max-width and max-height does not size an img that has no image yet. lit-library.css: `.fl-cell-frame` is a size container and `.fl-cell-img` takes `width: min(100cqw, 100cqh * var(--fl-aspect))`, so the box is the final size before the image loads. Measured after: no shift on two cold loads; grid and filmstrip thumbnails unchanged (landscape 150 x 100 and portrait 61 x 136 in a 150 x 136 frame).
- The same pass: tsc, Python compile, the engine selfcheck (every command module), counts, agents sync, no em dashes in tracked markdown, all 25 languages load translated; the People panel opens with no shift.

## v0.42.0 window changes {#v0-42-0}

- develop/left.ts: preset context menu Export Group... (preset.exportGroup, downloads the zip); the import picker takes .zip packs.
- develop/masks.ts: Edge Range in the Range menu (Edge Threshold, Feather, Fine Detail, Invert for flat areas); the invert check box writes "Invert Edge Range" or "Invert Radial" to history. Checked: an Edge Range mask with sharpness 60 and clarity 20 changed edge pixels by 0.48 levels on average and flat pixels by 0.02.
- develop/tools.ts: Sample from Same Depth in the Remove row.
- Not yet translated: the 678 new preset names, their descriptions and 49 group names, plus Edge Range, Fine Detail, Edge Threshold, Same Depth, Export Group and the export toast. They show in English in the other 25 languages until the next catalog pass.

## v0.42.1 preset translations, first pass {#v0-42-1}

- keys11.json (729: 42 new group names, 678 preset names, 9 v0.42.0 labels) and keys12.json (678 preset descriptions), loaded after keys10 through locales11 and locales12. Done: locales11 for de, es, es-MX, fr, fr-CA, it, nl, pt-BR, id, ja, ko, th, tr, vi, zh-Hans, zh-Hant; locales12 for de, ja, ko, zh-Hans, zh-Hant, tr, id. es-MX and fr-CA are the es and fr text with regional word swaps; zh-Hant was converted from zh-Hans with OpenCC (s2twp) and hand-fixed for Taiwan terms.
- Held back: the cs, da, fi, hu, nb, pl, ru, sv and uk names were assembled from a word glossary in English word order ("Höst färg", "Осень цвет") and are not shipped; they wait in the scratchpad until a proper pass. Until then those nine languages show the new preset names in English, and the export toast in Russian mixes an older "Exported {0}" template with English.
- Checked in the window: de, ja and fr show the new preset names, group names, Edge Range, Same Depth and the export toast translated.

## v0.42.2 preset translations, second pass {#v0-42-2}

- locales11 now covers all 25 languages: cs, da, fi, hu, nb, pl, ru, sv and uk were translated again phrase by phrase (the glossary drafts from v0.42.1 were discarded), for example Höstfärger, Осенние цвета, Jesienne kolory, Syysvärit, Őszi színek.
- locales12 (descriptions) now covers 19: added es, es-MX, fr, fr-CA, it, nl, pt-BR, vi, sv, ru, pl, uk. Still missing: cs, da, nb, fi, hu, th (their preset descriptions show in English; names and groups are translated). In ru, pl and uk the exposure, tone and white balance descriptions (indices 0 to 59) come from one translated sentence pattern per kind with the variable parts written per entry. fr-CA descriptions equal fr; es-MX adapts es in 20 strings.
- Checked in the window: ru, sv, pl, hu, fi and es show the new preset names, group names, Edge Range, Same Depth and the export toast translated; all 25 languages load.

## v0.43.0 window changes {#v0-43-0}

- shared/ai.ts `photo.controlMaps` (View menu, Show Control Maps...): the maps are fetched first with a busy line, then the dialog opens with all four images at the photo's aspect ratio set on each img, so nothing moves as they decode. lit-control.css holds the two-column grid. Remove's Sample from gains Same Surface.
- i18n: locales12 now complete in all 25 languages (cs, da, fi, hu, nb and th added; Thai reused the 400 strings from the earlier pass and added 278). keys13 and locales13 carry the control map and Same Surface labels. Checked: preset names, descriptions and the new labels show translated in cs, th, da, hu, fi, nb and ja; all 25 languages load.

## v0.44.0 window changes {#v0-44-0}

- develop/tools.ts: Keep Lines checkbox in the Sample from row sends `keepLines` on new Remove spots. syncOpts now hides every `[data-only="remove"]` row; it hid only the first, so Sample from (since v0.38.0) showed in Heal and Clone where it does nothing.
- develop/masks.ts: Edge Snap beside Auto Mask sends `snap` on brush strokes.
- i18n: keys14 and locales14 carry Keep Lines, Edge Snap and their tooltips in all 25 languages, using the terms already in the catalogs (Linien and Kanten in German, Contours in French, Контуры in Russian). Checked in the window: all 25 languages show the four strings translated, text and title; in German the Remove row fits at 1440 px.

## v0.45.0 window changes {#v0-45-0}

- develop/masks.ts: a click on the photo with a Depth Range mask selected calls develop.sampleDepth and sets Near and Far to 0.06 either side of that depth; Shift-click widens the range to include it. A hint line above the sliders says so (rendered with the mask's controls, so nothing moves when a pick lands).
- i18n: keys15 and locales15 carry the hint, the engine's no-depth-map message and the command title in all 25 languages, with each catalog's existing Depth Range term. Checked in the window: all 25 languages show them translated.

## demos/index.ts, demos/specs.ts, public/demos/ · the three demos open inside the app (v0.51.0) {#in-app-demos}

Asked for: every Form app opens all of its demos from inside the app; formlit's three (demo/ library and develop basics, demos/develop masks and presets, demos/share output modules) were browser pages only.

- formlit has no Start page; the place a person sees on a new catalog is the empty library's card, so the Demos section lives there (`demosSectionHtml()` from `demos/index.ts`, mounted inside the existing card, its width raised to 720 px with `:has(.fl-demos)` so the import text keeps its 440 px measure). The same cards open from Help > Demos... in a Dialog, and Help lists each demo. Cards are buttons with `data-cmd="demo.<id>"`, so the window's one click handler runs them; the dialog closes on a card click found by `data-demo-card`. The cover box is a fixed 4:3, titles reserve two lines and the description three, so nothing moves when the cover arrives.
- A demo is a catalog here, not a document: the engine owns all state and the window reloads on `catalog.changed`, so the window cannot build a demo itself. `demo.open` in `backend/app/engine/cmd_demos.py` does it all before the one `catalog.changed` (`_switch_catalog(..., publish=False)` while it builds) and the window reloads once onto the finished demo. A session flag set before the call makes the reloaded window say it is a demo and where the person's catalog is (File, Open Catalog).
- The demos' data is not copied: `demos/specs.ts` imports each demo's own data module (demo/src/data/library.ts with its presets resolved, demos/develop/src/data.ts with its masks, demos/share/src/data.ts with its rows, locations and the output settings that moved there from seed.ts), and `scripts/demo-media.mjs` bundles it with the build's rolldown into each `public/demos/<id>/demo.json`. The window bundle never imports specs.ts.
- Media: only what the demos ship and credit, decoded from their packs; the develop demo's nine photos are byte for byte demo 1's, so its demo.json points at `library/` (14.2 MB in all). The share demo's NASA basemap is not shipped: the app's Map module has its own tiles.
- Not carried over: the develop demo's two seeded My Looks presets (user presets are global, outside the demo catalog, so seeding them would change the person's presets) and the browser-only procedural sample scenes of demo 1.
- `ui/menu.ts`: each command row gets `data-menu-cmd` so tests find menu items by command id, never by text.
- i18n: keys16 and locales16 carry the 14 new strings in all 25 languages.

## App icon: lens, iris and bokeh {#app-icon}

- ui/brand.ts MARK, public/favicon.svg, public/splash.html, src-tauri/icons/*, assets/formlit_icon*.png: the flat aperture with a white dot became a lens in the redrawn Form family construction: a gunmetal barrel with a lit chamfer, a seven-blade iris in the family paint (blue, violet, pink, amber) cut from exact geometry (each blade the exterior wedge at one vertex of the opening, clipped to the glass and inset for the gaps) and shaded by a key light from the top left, a deep violet opening, and a glass crescent reflection. The dot is replaced by real bokeh: soft out-of-focus discs with lighter centres and brighter rims, screen-blended so overlaps glow, clustered top right in amber and pink, with three blue and violet discs tucked close to the lens at the bottom left, one drifting over the lens edge, all softened with a light blur. Family tile, bloom, rim and drop shadow; the macOS .icns uses the 824 px tile inside a 1024 canvas with a 100 px margin, .ico and PNGs full bleed. Every size and every place (the app icons, MARK, favicon.svg and the splash) uses the same full design, at the owner's request, so the splash matches the Dock icon exactly. assets/icon_src/ regenerates every file (needs shapely).

## v0.51.2 review fixes {#v0-51-2}

### src/modules/develop/tools.ts, masks.ts · async results stay with their photo
- refers-to: src/modules/develop/tools.ts :: CropTool.autoStraighten, SpotTool.distraction, SpotTool.fill; src/modules/develop/masks.ts :: addPoint, createParts, create, objectFrom, sampleColor, sampleDepth
- kind: fix
- logged: v0.51.2 · 2026-11-10

These handlers ask the engine about the open photo and take seconds (Remove People, Dust, a Remove fill, Auto Straighten, AI masks, Objects, point colour, Color and Depth Range samples). They kept the photo id for the request but, when the answer came, read and patched `develop.settings` of whatever photo was open by then, so a person who moved to the next photo got the first photo's spots, fill patch, straighten angle or mask written into the second. Each handler now returns without writing when `develop.id` is no longer the id it asked about; the AI mask and Objects paths remove their ghost and resync first, as their error path does. `fill` now takes the id before `develop.flush()` and sends that id, and its error path rewrites the spots only for the same photo. The `seq` guard in the two samplers stays: it orders clicks on one photo. Checked: `tsc --noEmit` passes. Not run: the switch-during-request case in a running window.

### src/modules/shared/catalog-commands.ts · openSecondWindow
- refers-to: src/modules/shared/catalog-commands.ts :: openSecondWindow
- kind: fix
- logged: v0.51.2 · 2026-11-10

In the desktop app the main window is loaded from the engine (`WebviewUrl::External`, http://127.0.0.1:<port>), but the second window was created with the path `/?second=1`. Tauri resolves a path against the app's own URL (the bundled frontendDist), not against the creating window, so the second window came up on another origin: its `/api` fetches and event stream went nowhere and BroadcastChannel, which is per origin, never carried the main window's state, leaving it on "Select a photo in the main window". The URL now starts with `window.location.origin`, which is the engine in the desktop app and Vite's origin in development; `window.open` takes the absolute URL the same way, and the capability's remote list `http://127.0.0.1:*` already names the `second` window. The reviewer marked this likely (the Tauri sources were not stepped through); the absolute URL is right whichever way Tauri resolves a path. Checked: `tsc --noEmit` passes. Not run: the desktop build.

### src/second-modes.ts · SecondModes.setMode, paintSlide
- refers-to: src/second-modes.ts :: SecondModes.setMode, paintSlide
- kind: fix
- logged: v0.51.2 · 2026-11-10

Leaving Slideshow in the second window left its 4 s timer running, and the timer's callback rescheduled itself without looking at the mode, so every tick loaded the next slide in the hidden slideshow viewer and called `onShown(p, 'slideshow')`: the bar highlighted Slideshow, hid the Loupe segment and the Grid size slider, and named the slideshow photo while another mode was on the stage, and a preview downloaded every 4 s for as long as the window stayed open. `setMode` now clears the timer for every mode but Slideshow, and the callback returns when the mode is no longer Slideshow (the belt to the braces, for a tick already queued). Checked: `tsc --noEmit` passes. Not run: the window by hand.

### src/ui/viewer.ts · Viewer.show(null)
- refers-to: src/ui/viewer.ts :: Viewer.show, the `!p` branch
- kind: fix
- logged: v0.51.2 · 2026-11-10

`show(null)` removed the image's `src` but kept `img.dataset.src`, the `is-loaded` class and `loadSeq`. Showing the same photo again then hit `dataset.src === url` and returned without setting `src`, so the Loupe (after a Text filter that matched nothing was cleared) or a second-window Compare pane stayed on an empty frame, still drawn with its shadow because `is-loaded` kept it opaque; and a decode still in flight could land after `show(null)` and put the old photo back while `photo` was null. The empty branch now bumps `loadSeq` (so a late decode is dropped), ends the pending spinner, forgets `dataset.src` and takes `is-loaded` off. Only the image node changes; nothing is rebuilt and the box keeps its size. Checked: `tsc --noEmit` passes. Not run: the two repros by hand.

### src/state/library.ts · Library.patch, the number on a stack
- refers-to: src/state/library.ts :: Library.patch
- kind: fix
- logged: v0.64.2 · 2026-12-25

`patch` kept the old stack number whenever the engine's answer had none, and the engine leaves it out exactly when the photo is in no stack any more. After the master of an open stack of two was removed or deleted, the copy that was left still showed "2" until the window was loaded again. The old number now stays only while the photo is in a stack (`st`).

### src/state/library.ts · Library.select, toggle
- refers-to: src/state/library.ts :: Library.select, the toggle branch
- kind: fix
- logged: v0.51.2 · 2026-11-10

Cmd or Ctrl-clicking a selected photo that was not the active one took it out of the selection, then fell through to `this.active = id`, so the photo just removed became the active one: Loupe and Develop switched to it, the grid drew it active but unselected, and `targets()` left it out, so a rating or preset by shortcut went to the other photos instead of the one on screen. Removing now always returns after the removal; the active photo moves only when it was the one removed (to the first still selected, as before). Checked: `tsc --noEmit` passes, and the branch copied into a node script gives select 1, toggle 2, toggle 3, toggle 2: active 3, selection [1, 3]; then toggle 3: active 1.

### src/state/develop.ts · DevelopSession.open; src/modules/develop/index.ts · DevelopModule.open
- refers-to: src/state/develop.ts :: DevelopSession.open, openSeq; src/modules/develop/index.ts :: DevelopModule.open
- kind: fix
- logged: v0.51.2 · 2026-11-10

Switching photos quickly (A to B to C, with B's answer slower than C's, or within the 350 ms commit delay of an edit) let an older open finish last. `DevelopModule.open` for B resumed after `await develop.open(B)`, which returns even when its reload was dropped as stale, and called `view.setPhoto(B)` after C was open, so the view drew B's pixels with C's settings and slider edits went to C. In `DevelopSession.open` two opens waited on `flush()` together and whichever resumed last set `this.id`, so the session could end on B while the library's active photo was C. `DevelopSession.open` now takes a token (`openSeq`) on entry, before `init()`, and an open that is no longer the latest returns without touching `id` after either wait; taking it before the same-photo check means a quick return to the open photo also cancels an open still flushing. `DevelopModule.open` returns after the await when `library.active` is no longer the photo it opened; the newer open paints the view. Two concurrent `flush()` calls can still send the same `develop.update` twice, as before. The reviewer marked this likely; reading the two functions confirmed both interleavings. Checked: `tsc --noEmit` passes. Not run: the throttled arrow-key repro.

### vite.config.ts · BACKEND_PORT
- refers-to: vite.config.ts :: BACKEND_PORT (the dev and preview proxy for /api and /mcp)
- kind: fix
- logged: v0.51.2 · 2026-11-10

The dev engine honours `FORMLIT_PORT` (documented in the wiki's Getting Started, and `boot_all` prints the engine URL with it), but the Vite proxy was fixed to 8390, so `FORMLIT_PORT=8391 ./formlit boot` left the window on :5390 talking to nothing, or to another engine on 8390. The proxy now takes `FORMLIT_PORT` when it is a number and 8390 otherwise. `server.host` stays `false`. Checked by loading the config with Vite's `loadConfigFromFile`: with `FORMLIT_PORT=8391` the `/api` target is http://127.0.0.1:8391, without it http://127.0.0.1:8390.

## v0.51.3 QA fixes {#v0-51-3}

### src/modules/develop/index.ts · DevelopModule.open
- refers-to: src/modules/develop/index.ts :: DevelopModule.open; src/state/develop.ts :: DevelopSession.open
- kind: fix
- logged: v0.51.3 · 2026-11-11

`DevelopModule.open` called `develop.open(id)` only when `develop.id !== id`. Going A to B to A while B's open was still waiting on `flush()` (an edit on A being saved) found `develop.id` still A, skipped the call, and B's open finished last: the session ended on B while the library and the view showed A, and the next edit was saved to B. Now `develop.open` is called on every open; `DevelopSession.open` takes a new `openSeq` token before its same-photo check, so a return to the open photo returns at once and the older open drops out after its wait. `view.setPhoto(p, false)` still runs only when the photo changes. Test: `tests/window/test_window.py::test_develop_returning_to_the_open_photo_cancels_the_pending_switch` (holds `develop.update` with a Playwright route, switches next then previous, releases it, and checks the next edit goes to the first photo; it failed on 0.51.2 with the edit sent to the second photo).

## Review gaps (unreleased, after v0.51.3) {#review-gaps}

The window half of four gaps found while preparing a press review; the engine half is in the backend log under the same anchor. The version is not bumped. The new strings are in keys17 and locales17, all 25 languages (entry below).

### src/ui/slider.ts · hold, setHold; src/modules/develop/panels.ts · SHARPEN_VIEWS, the Sharpening hint; src/modules/develop/view.ts · setSharpenView
- refers-to: src/ui/slider.ts :: SliderEvents.hold, Slider.setHold, Slider.wire; src/modules/develop/panels.ts :: SHARPEN_VIEWS, SliderSet.make, the Detail panel; src/modules/develop/view.ts :: SharpenView, setSharpenView, body, run
- kind: feature
- logged: unreleased · 2026-11-17

Holding Alt (Option on a Mac) while dragging a Sharpening slider shows what it changes: Masking the edge mask (white is sharpened), Amount the sharpened result in greyscale, Radius and Detail the halo band on mid grey. Releasing the mouse or Alt brings back the normal view. A slider with a `hold` callback reports Alt from the pointerdown and every pointermove, and from Alt keydown and keyup while it is dragging, so pressing or letting go of Alt mid-drag switches too; only those sliders add the two window key listeners, the hundreds of others add none. The keydown's default is prevented during the drag so Windows does not move focus to the menu bar when Alt goes up. On release `hold(false)` runs before the final `end`, so the last render is the normal one. `setSharpenView` sends `overlay.sharpen` with every render and also asks for a region render, and a finished base render asks for one while the view is on even mid-drag, so at 1:1 the zoomed region shows the view too, not a stale photo. HDR display is turned off while the view is on, as for tool overlays. `is-sharpen-view` on the view root marks the state (the window test waits on it). The hint under the four sliders is static and built with the panel, so nothing moves. Test: `tests/window/test_window.py::test_alt_drag_on_sharpening_shows_its_view_and_release_restores` (Alt-drags Masking then Amount, checks a render asked for each view and the last render after release had none; it failed before with no `sharpen` in any render).

### src/modules/shared/model-install.ts (new); src/modules/develop/masks.ts · create, objectFrom, loadPeople, parts
- refers-to: src/modules/shared/model-install.ts :: missingModel, installModel, offerModel, withModel; src/modules/develop/masks.ts :: MaskTool.create, objectFrom, loadPeople, the parts Create Mask
- kind: feature
- logged: unreleased · 2026-11-17

The Subject, Sky, Background, People, Objects, Depth Range and part masks used to fail with "is not installed yet ... Install it in Preferences". `withModel` runs the command, and when the engine answers with `missingModel` it asks "Install Now (176 MB)" in the confirm dialog; Install Now runs `ai.download` (the Preferences download, SHA-256 checked), waits for its task, checks `ai.models` says it is ready and runs the command again, so the mask is made without a second click. Cancel throws the original error, which shows the same toast as before. Up to three installs in a row are offered, because People needs the people model and then the faces model. The busy indicator names the model while it downloads; the masks' existing photo checks (`develop.id !== id`) still drop a result for a photo that is no longer open. Test: `tests/window/test_window.py::test_missing_ai_model_offers_install_with_its_size` (Sky shows Install Now (176 MB), Cancel gives the old toast and downloads nothing, Install Now on Subject sends `ai.download` for `subject`; the download is routed to fail, so the run-again path after a real download is not covered here).

### src/modules/shared/model-install.ts · ModelChoice, describeOffer; src/ui/preferences.ts · model roles
- refers-to: src/modules/shared/model-install.ts :: ModelChoice, describeOffer, offerModel; src/ui/preferences.ts :: the AI Models rows (fl-model-role); src/styles/lit-library.css :: .fl-model-role
- kind: feature
- logged: unreleased · 2026-11-17

When the engine's `missingModel` lists two choices (Subject, Background, Objects), the offer is a three-button dialog: Install Now (the recommended model and its size, the default button), Small and Fast (the small model and its size) and Cancel. A family with one model (Sky, People, Depth) keeps the one-button wording and hides Small and Fast. Whatever is installed, the mask then runs on the best installed model. Preferences marks the four rows Recommended or Small and fast under the model name. Test: `tests/window/test_window.py::test_missing_ai_model_offers_install_with_its_size` (Subject shows Install Now (224 MB) and BiRefNet, Small and Fast sends `subject`; Objects shows Small and Fast (155 MB) and Install Now (328 MB) sends `objectsHq`).

### src/modules/shared/merge-dialog.ts · EnhanceDialog install row; src/modules/shared/ai.ts · photo.enhance
- refers-to: src/modules/shared/merge-dialog.ts :: EnhanceDialog (fl-enh-model, install, syncModel, ask, values.install); src/modules/shared/ai.ts :: photo.enhance
- kind: feature
- logged: unreleased · 2026-11-17

Denoise never failed without its model: it falls back to the classic denoiser. The Enhance dialog now reads `ai.models` before it opens and, when SCUNet is missing, shows a row under Super Resolution: "Uses the classic denoiser. The learned denoiser (77 MB) keeps more detail." with Install Now (77 MB). The row's state is set before the dialog opens, so it never appears after the dialog is on screen. Install Now downloads in place, then refreshes the preview with the learned denoiser; pressing Enhance during the download waits for it before `ai.denoise` starts. Not installing leaves Enhance exactly as before.

### src/modules/develop/panels.ts · Update Lens Profiles (fl-lens-db, showDb, lensDbText)
- refers-to: src/modules/develop/panels.ts :: LensDbSource, lensDbText, the Lens Corrections dbRow, showDb; src/styles/lit-develop.css :: .fl-lens-db-note
- kind: feature, removed-code
- logged: unreleased · 2026-11-17

The first pass showed a once-per-session toast, "Download lens profiles for automatic lens correction (3 MB)", with Not Now kept in the `askLensProfiles` preference. With the Lensfun database bundled (the merged camera-import branch) that prompt could never fire, so it is removed with `askDownload`, `LENS_ASK_MS` and the preference. Lens Corrections now always shows the database in use under the profile rows, from `develop.lensProfileInfo`'s `databaseSource`: "Lensfun lens profiles, bundled with formlit (2026-11-04)" or "downloaded 2026-11-17", and an Update Lens Profiles button (Download Lens Profiles when there is none) that runs the existing `lens.database` download as an updater, re-reads the source, reloads the photo's profile match and says "Lens profiles updated"; a failure keeps the current profiles and says so. The note is one line with an ellipsis and the full text in its title, so a long translation (German, Finnish) cannot change the row's height when it arrives; the row is built with the panel. Test: `tests/window/test_window.py::test_lens_corrections_show_the_bundled_profiles_and_update_them` (the bundled date shows, Update sends `lens.database` with `download: true`, the row says it is updating, and no lens prompt toast appears).

### src/i18n/keys17.json, locales17, index.ts · the strings of this branch and the camera-import branch
- refers-to: src/i18n/keys17.json; src/i18n/locales17/*.json; src/i18n/index.ts :: loaders17, initLanguage; setup/i18n_review.py :: PLAIN
- kind: feature
- logged: unreleased · 2026-11-17

39 strings in all 25 languages: the Sharpening hint (Alt and Option forms), the Install Now offers and their dialog (with "The {0} mask" and "This mask", which the offer sentences capture and translate in turn), the Enhance dialog's learned-denoiser row, Recommended and Small and fast in Preferences and the two new model names, the Update Lens Profiles row, and the camera-import engine messages a person can see in a toast (camera disconnected, no answer, a file that did not arrive or was refused, Copy and Move needing a destination). The camera-import branch added no window strings of its own; its mode hint reuses an existing key. Written the way the earlier catalogs were (model-written per language with each catalog's existing terms: Schärfen and Maskierung in German, シャープ and マスク in Japanese, Резкость and Маскирование in Russian), checked by script for every index and placeholder and no em dash, and with `./formlit i18n` (`setup/i18n_review.py`) now listing keys17 for the native-review round trip. The two-choice offer sentence was reworded to "{1}, a {2} MB download" because a model name with brackets ("BiRefNet (subject and background) (224 MB)") made the lazy placeholders split the name in two and the name came out untranslated. Not native-reviewed. Tests: `tests/window/test_window.py::test_every_new_string_has_a_translation_in_each_catalog` and `::test_the_new_develop_strings_show_translated` (de, ja, ru: the hint and the Update button read translated). Checked in a screenshot: the German offer dialog (widened to 600 px so three German buttons fit) and the German lens row.

### src/modules/library/importer.ts · removableRoots, show
- refers-to: src/modules/library/importer.ts :: Root, removableRoots, ImportDialog.show
- kind: fix
- logged: unreleased · 2026-11-17

The dialog counted only roots of kind `volume` as removable, so on Windows, where every drive is kind `drive`, Eject after import never showed and the import never ejected. `removableRoots` takes the engine's `removable` flag and falls back to kind `volume` for an engine without it. When a root is a card (a DCIM folder at its root) the dialog opens on it, unless the last folder is already inside it; that is also new on macOS and Linux. Test: `tests/window/test_window.py::test_windows_card_drive_is_removable_for_import_and_eject` (Windows-shaped roots routed in; Eject after import shows and the card row is selected; it failed before with Eject hidden).

## Unreleased: import from a camera {#camera-import}

### src/modules/library/importer.ts · show, browse, sync
- refers-to: src/modules/library/importer.ts :: ImportDialog.show (root icon), browse (crumbs), sync (mode hint, destination)
- kind: feature
- logged: unreleased · 2026-11-17

The engine lists a connected camera as a root of kind `camera` with a `camera://` path, and the dialog already browses, scans, shows thumbnails and imports any path the engine gives it, so three small changes are enough: a camera row uses the tether icon; breadcrumbs come from the listing's `crumbs` when it sends them, because splitting a `camera://` path on slashes gives a `camera:` crumb; and with a camera as the source, Add shows the destination and the Copy hint, because Add from a camera copies (the engine has no files on a drive to add in place). No new strings: the hint reuses "Copy photos to a new location and add them". Kept additive beside the drive-detection work on the `fix/review-gaps` branch: the root icon line and the start of `sync` are the only lines both touch. Not checked in a throttled browser here.

## Review fixes on fix/review-gaps (unreleased) {#review-fixes}

### src/modules/develop/view.ts · SHARPEN_REGION_MS, sharpenRegionAt, run
- refers-to: src/modules/develop/view.ts :: SHARPEN_REGION_MS, DevelopView.sharpenRegionAt, run
- kind: fix
- logged: unreleased · 2026-11-17

With a sharpening view on, every base render during a drag asked for a new 1:1 region render too, so a zoomed drag sent two full-resolution renders per frame. The region is now re-rendered at most every 500 ms while dragging (the base render still follows every frame), and once more when the drag ends, as before. Not covered by a window test: the test photos are too small for the view to need a region.

### src/modules/library/importer.ts · show, browse (quiet, the fallback)
- refers-to: src/modules/library/importer.ts :: ImportDialog.show, browse
- kind: fix
- logged: unreleased · 2026-11-17

A remembered or detected start folder that no longer lists (most often a `camera://` path after the camera was unplugged) left the dialog empty with an error toast. `browse` now answers whether it listed, and `show` tries the first choice quietly (unless the caller named the folder) and then opens the Pictures root, or the first root. The line that chose the start folder is split into `fallback` and `first`. Test: `tests/window/test_window.py::test_an_unplugged_camera_start_folder_falls_back_without_an_error`.

### src/modules/shared/model-install.ts · ModelChoice.ask
- refers-to: src/modules/shared/model-install.ts :: ModelChoice.ask
- kind: fix
- logged: unreleased · 2026-11-17

A second offer while the first was still open (two masks clicked quickly) replaced the stored resolver, so the first caller's promise never settled. `ask` now settles any pending one with null (Cancel) before it opens the new offer.

### src/modules/shared/ai.ts · photo.enhance denoise toast; src/modules/develop/panels.ts · Remove Chromatic Aberration note
- refers-to: src/modules/shared/ai.ts :: photo.enhance; src/modules/develop/panels.ts :: the caRow done handler
- kind: fix
- logged: unreleased · 2026-11-17

From the Windows run of 0.51.2. The Denoise toast now names the denoiser the engine chose ("Denoising 1 photo · Classic denoiser" or "· Learned denoiser (SCUNet)"), from `ai.denoise`'s `denoiser`. When Auto CA answers `fromProfile` (the lens profile already corrects TCA), the note says "Corrected by the lens profile" instead of "None found", and only `autoCaRed` and `autoCaBlue` are written to the optics settings (the spread had copied `fromProfile` in too). keys17 grows to 49 strings for these, the two history labels and the five camera refusals from the gphoto2 numbering fix, all in 25 languages.

### src/modules/develop/panels.ts · formatting
- refers-to: src/modules/develop/panels.ts :: RAW_ONLY_WB, lensDbText
- kind: fix
- logged: unreleased · 2026-11-17

A missing space after `=` on `RAW_ONLY_WB` and a missing blank line after `lensDbText`; no behaviour change.

## The window key (unreleased, after v0.51.3) {#window-key}

### src/io/window-key.ts (new); src/main.ts; src/io/api.ts · post, upload, blob; src/modules/develop/view.ts · the four render fetches; src/ui/terminal-dock.ts · connect, attach
- refers-to: src/io/window-key.ts :: loadWindowKey, keyHeaders, socketTicket; src/main.ts; src/io/api.ts :: Api.post, Api.upload, Api.blob; src/modules/develop/view.ts :: the POST /render fetches; src/ui/terminal-dock.ts :: TerminalDock.connect, TerminalDock.attach
- kind: explainer
- logged: unreleased · 2026-11-19

The engine now refuses every write without `X-Formlit-Window-Key` (backend log, #window-key). `main.ts` waits for `loadWindowKey()` beside `initLanguage()` before mounting, so no request goes out without it. The key comes from `window.__FORMLIT_WINDOW_KEY` (set by the desktop shell's initialization script only on the engine's own origin; read once and deleted), else from `POST /api/window/key` (development, once per engine launch), else from `sessionStorage` (a reload of the same tab, and the second window, which `window.open` gives a copy of the opener's session storage). It is kept in a module variable and also remembered in `sessionStorage` so the second window, which loads `library` state and runs commands, has it. Every write goes through `Api.post`, `Api.upload` or `Api.blob` with `keyHeaders()`; the four raw `fetch` calls to `/api/photos/{id}/render` in the Develop view send it too. GETs, the `EventSource` and image URLs need no key. A terminal tab asks `POST /api/window/ticket` for a one-time ticket and opens its WebSocket with `?ticket=`; `attach` drops the answer if the tab closed meanwhile. Nothing is drawn differently. Verified in headless Chrome against the Vite dev server and an engine: the page took the key (200), sent it on all 46 POSTs with none refused, set a rating with the 5 key (`photo.rate` 200), and after a reload used the remembered key (the bootstrap answered 409, which the console logs as a failed resource).

### src/io/window-key.ts · loadWindowKey
- refers-to: src/io/window-key.ts :: loadWindowKey, socketTicket
- kind: fix
- logged: unreleased · 2026-11-19

In development a reload asked `POST /api/window/key` first, which the engine refuses after the first claim (409) and logs as a second claim that never happened. The order is now the packaged global, then the key kept in `sessionStorage` if the engine still accepts it (one `POST /api/window/ticket` with it; the ticket is not used and expires with the rest), and only then the bootstrap. The order is the one in formpath's `window-key.ts`. Ran it in headless Chrome against the engine and the Vite dev server: load and two reloads, the engine log shows one `POST /api/window/key` (200) and no 409 or 403, the page made two ticket checks (one per reload), and a `photo.rate` from the page after the load and after each reload answered 200 with the key header.

### src/ui/themes.ts · THEMES.amoled, applyTheme; index.html · OLED, PROFILES.amoled, critical style; src/styles/tokens.css · :root[data-oled]; src/styles/lit-tokens.css · :root[data-oled]
- refers-to: src/ui/themes.ts :: ThemeProfile.oled, THEMES.amoled, applyTheme; index.html :: OLED, PROFILES.amoled, html[data-oled] body; src/styles/tokens.css :: :root[data-oled]; src/styles/lit-tokens.css :: :root[data-oled]
- kind: explainer
- logged: unreleased · 2026-11-19

AMOLED Black (id `amoled`) is a true-black profile for OLED screens, in the owner's spec: `--bg-primary`, `--bg-secondary`, `--bg-node` and `--canvas-bg` are `#000000`, `--bg-tertiary` `#141414` (inputs, menus and selected rows use it as their only fill), `--border-color` `#262626`, `--border-light` `#3a3a3a`, text `#ededed`, `#a6a6a6` and `#858585` (17.9, 8.6 and 5.7 to 1 on black). `--grid-color` is `#262626`. The accent is formlit's own. formlit's names for the tokens are the formvis names, so no crosswalk was needed. The theme picker, the swatches in Preferences and the name label all read THEMES, so the profile is listed with no other change.

Two copies of the table: `THEMES` here and the pre-paint `PROFILES` in `index.html` (11 columns, the last is `--bg-node`). A theme in one and not the other paints Studio Dark first and then switches. The `OLED` table in the boot script sets `data-oled` on `html` beside the colours before first paint, and `applyTheme` sets and removes it, touching the attribute only when it changes, so a live switch changes colours in place. The critical inline style paints `html, body` `#0a0a0a`; the boot script repaints only `html`, so `html[data-oled] body` is `#000000` for the frames while `#app` is hidden and the stylesheets load.

Rules on `data-oled`, never on the theme id, so another OLED profile needs only the flag. `tokens.css`: `--bg-hover` 10% white and `--border-soft` 12% white (the usual 6% and 8% are too near black to read); `--surface-1` is `--bg-primary` (it mixes 55% of `--bg-primary` with `--bg-tertiary`, which is `#090909` here, and fills the title bar, the grid and filmstrip cells and the tool strips); `--line-0` is `--border-color` (it mixes `--bg-primary` with black and was black on black, so the dividers between the title bar and panels vanished). `lit-tokens.css`: `--fl-matte` is `#000000` (it is `#0c0c0e`, and Lights Dim and Lights Out paint the window with it under panels at 16% opacity, so the image surround stayed grey). Left as they are on purpose, because they mark something: `--surface-raised` (the selected cell, the active module button, the selected layer row), the active tree row and icon button accent tints, and the `#141414` inputs.

Found by measuring, in headless Chrome at 1440 by 900, the library grid, the loupe and Develop with three photos, listing every element over 500 px2 with a fill (computed colours that are not `rgb()` included, because `color-mix` reads back as `color(srgb ...)`): the title bar (a black to black gradient), the selected cell and filmstrip cell, the active module button, the selected layer row, the active tree row, accent-tinted icon buttons and the `#141414` inputs. Everything else, including the viewer surround, the filmstrip bar, the histogram box, the left and right columns and the status bar, is `#000000` with no rule. Verification result is in the commit message.

### src/ui/preferences.ts · Preferences.sealNote, show; src/styles/lit-library.css · .fl-seal-note
- refers-to: src/ui/preferences.ts :: Preferences.sealNote, Preferences.show, the agents.changed handler; src/styles/lit-library.css :: .fl-seal-note
- kind: explainer
- logged: unreleased · 2026-11-19

When the engine reports `sealBroken` (the stored agent choice was changed outside the app and has been reset to Ask, backend log, #window-key), Preferences shows one sentence under Agent access: "The saved agent permission was changed outside formlit, so it is back to Ask." The slot is a `cv-note` paragraph that is always in the dialog, built with it, and `.fl-seal-note` reserves one line (`min-height: 1lh`), so filling it moves nothing; `show()` sets its text from `prefs.get` and the `agents.changed` handler empties it once the person has chosen (the engine re-seals on that write). The string is English in the source and in no translation table yet (the window falls back to the English text), see the build report: the tables keep each batch complete in 25 languages and that batch was not made here. Ran it with a stand-in keyring against the engine and the dev server in headless Chrome: intact seal, the slot empty; the stored file edited by hand, the engine reported `broken`, the choice `ask`, and Preferences showed the sentence; the row below the slot kept the same position (427, 795.97) with the sentence and without it, and between the first frame of the dialog and 2.5 s later; choosing a value in the dialog emptied the slot and the engine reported `ok`.

### src/i18n/keys17.json, locales17 · the seal sentence in 24 languages
- refers-to: src/i18n/keys17.json; src/i18n/locales17/*.json; src/ui/preferences.ts :: Preferences.show
- kind: feature
- logged: unreleased · 2026-11-19

Completes the entry above: "The saved agent permission was changed outside formlit, so it is back to Ask." is now key 49 of keys17 and entry "49" of each of the 24 files in locales17 (English is the source text, so 25 languages in all), added one entry per file by hand. Each translation follows the words that language's catalog already uses next to it: its "Agent access" label for the permission (so Agentenzugriff, accès des agents, エージェントのアクセス), its "Ask me" option label for "Ask" (so "Nachfragen", "Me demander", "確認する"; the sentence names the option the way the dropdown shows it), "changed outside formlit" as in the metadata-conflict tooltip, and each catalog's own quotation marks (guillemets in French, Norwegian, Russian and Ukrainian, „ “ in German and Czech, 「 」 in Japanese and Traditional Chinese, straight quotes in Danish, Finnish, Korean, Dutch, Swedish, Thai and Turkish). The wording is model-written, as in the earlier catalogs, and not read by a native speaker; the least certain are Finnish, Hungarian, Thai, Korean, Turkish, Japanese and the two Chinese catalogs (particles, politeness level and the word for "permission"), and `./formlit i18n export LANG FILE.csv` gives a reviewer the row with the rest of the language. Checked: every table has 50 entries, none empty or equal to the English, JSON parses, `test_every_new_string_has_a_translation_in_each_catalog` passes, and `./formlit i18n export` lists the sentence for German, Japanese, Korean and Traditional Chinese.

### src/ui/preferences.ts, src/i18n/keys17.json · the seal sentence names the option by its label
- refers-to: src/ui/preferences.ts :: Preferences.show (sealNote); src/i18n/keys17.json (key 49); the access select in src/ui/preferences.ts (option "Ask me")
- kind: fix
- logged: unreleased · 2026-11-18

The sentence said "back to Ask" while the option in Agent access is labelled "Ask me", and the translations already used each language's real label. It now reads: The saved agent permission was changed outside formlit, so it is back to "Ask me". The text is the English source in `preferences.ts` and, character for character, the key 49 of `keys17.json` that the translation lookup matches it against, so both changed together and the 24 locale files, keyed by number, needed no change. If the label of the option changes, change the sentence in both places. Not run: the window (no node_modules here, so no tsc and no browser); checked that keys17.json parses, has 50 entries, and that its last key equals the string in `preferences.ts`.

## The family's shared dock, module 2.0.1 (unreleased, after v0.51.3) {#family-dock}

### src/dock/ (new, 15 files) · the shared module, copied whole
- refers-to: src/dock/*; src/dock/MANIFEST.json; setup/agents.py :: dock_module_drift
- kind: rationale
- logged: unreleased · 2026-11-19

`src/dock/` is the family's dock module 2.0.1, taken byte for byte from formvis commit 1ee307fc (`git archive 1ee307fc frontend/src/dock`). It is another repository's code: nothing in it is edited here, not even for a type error, and nothing in it imports from formlit. `MANIFEST.json` lists the SHA-256 of the other 14 files and is never written in this repository. `./formlit agents sync --check` fails and names the file when a file in the folder differs from the manifest, is missing, is extra, or imports anything other than `./...` and `@xterm/...`; the plain sync refuses to run in that state. What an engine owes the adapter is in `src/dock/CONTRACT.md`. When the module does not fit, `src/dock-adapter.ts` absorbs it; what it could not absorb is listed in the entry below.

### src/dock-adapter.ts (new); src/styles/dock-tokens.css (new); src/modules/shared/terminal.ts · registerTerminal, dockOpen
- refers-to: src/dock-adapter.ts :: formlitDock, windowContext, DOCK_KEY; src/styles/dock-tokens.css; src/modules/shared/terminal.ts :: registerTerminal, dockOpen; src/modules/shared/workspace.ts :: apply, snapshot
- kind: feature
- logged: unreleased · 2026-11-19

formlit's own dock (`ui/terminal-dock.ts`) and its own outside-agent question (`modules/shared/agent-consent.ts`) are replaced by the module, driven through one adapter. `registerTerminal` builds `new Dock(formlitDock(ctx, () => dock))` and mounts it in `.fl-app` before the status bar; the four commands (`view.terminal`, `view.newTerminal`, `agent.claude`, `agent.chat`) and the two title bar buttons call the module.

Keys are the reason for the port. The old dock stopped keys only at its stage, and `App.onKey` runs any chord with Mod even while the focus is in an input, so Ctrl+Z typed in the ask line also undid a photo edit, and a key pressed on a dock tab reached every single-key command. The module stops every key at the dock's root. `isDockChord` is Cmd+J on macOS and Ctrl+J elsewhere, without Shift or Alt, and not while one of formlit's own dialogs is open unless the key was pressed inside the dock. `passKey` names exactly two chords, Shift+Mod+J (Claude Code) and Alt+Mod+J (Chat), which are formlit commands the person must be able to use from inside a terminal. On macOS Ctrl+J is not a formlit chord at all (`comboOf` counts only Cmd as Mod there, so Ctrl+J outside the dock is plain J, Show Clipping in Develop) and inside the dock it reaches the shell as a line feed.

Storage: `formlit.dock` (no other formlit store uses that name; the old ones are `formlit_cols`, `formlit_layout`, `formlit_filmstrip_h`, `formlit_modules_hidden`, `formlit_workspace`, `formlit_module`). The old dock kept only its height, as a bare number in `formlit_dock_h`; `placement.storage.legacy` reads it as `{ h }`, the module writes the new key once and removes the old one. The dock now remembers whether it is open and its side, which the old one never did.

Chat stays formlit's own (`ui/chat-pane.ts`, unchanged) through `chat: { pane(host) }`: Markdown replies, the photo strips that select in the window, the images Claude looked at, "From Claude Code...", the usage meter and the engine-kept conversation have no counterpart in the module's Chat. Two things had to be absorbed. First, the module hides its ask line for every tab when an app gives its own pane (`dock/dock.css`, the rule `.ft-dock.has-own-chat .ft-dock-ask`), but formlit's Chat has no input of its own (the ask line was its input) and the ask line also starts Claude Code with the window's context from a terminal tab. `lit-dock.css` shows it again with `.fl-app > .ft-dock.has-own-chat .ft-dock-ask { display: flex; }`, and the pane's `focus` and its busy case find the input by `input.ft-dock-ask-input` under `dock.root`. Both names are the module's internals; `backend/tests/test_dock_module.py` pins the module version so a new copy makes someone look. Second, `OwnChat.isBusy()` is always false, so the module clears the line and calls `send` while Claude is still answering; the pane's `send` puts the text back in that case, as the old dock kept it. The window's context (module, active photo, up to 200 selected ids) is appended in `terminal.open('claude', { prompt })` and in the pane's `send`, as before.

Consent: `agents.consent` and `agents.status` `pending` become `ConsentRequest`s (id is the engine's request id, `offers` from `answers`, `always: 'all'` because the engine has one setting for every outside agent, `expires` from `expiresAt`, `escape: 'deny'` because closing the old question was Not now). The paragraph of limits and scope from the old question travels as `notes`, word for word, so its 25 translations still match. Deny is `agents.respond {choice: 'later', request}`, Allow once `{choice: 'once', request}`, Always allow `{choice: 'allow'}`; a 409 (the request ended meanwhile) is silent. `agents.withdrawn` and a setting that left Ask call `withdraw`; `hello` and `resync` on the event stream re-read what is waiting, so a reload or a reconnect shows it again and drops what ended. The Block button of the old question is gone by the owner's choice: Blocked is set in Preferences, AI agents (Agent access), which the dock's menu opens through `openSettings`.

Not served by module 2.0.1 and left: a public way to read or set the dock's size, so workspaces still save and restore whether the dock is open but no longer its height (`ShellLayout.dockH` stays in the type for saved workspaces and is always null; "Working with Claude" opens the dock at the height the person last left it, not at 340 px); the grip sits inside the dock's top edge instead of straddling it; tool-card extras and Chat-bar actions are moot because the pane is formlit's own. The module's new sentences (about 60) are not in the 25 language tables yet: they show in English, and the sentences formlit already had (the tab names, the ask line, the scope paragraph, "AI agents", the seal sentence) still translate.

Look: `dock-tokens.css` maps every `--dock-*` token to formlit's tokens with the old dock's numbers (head 34 px, tabs 26 px with a 6 px radius, ask line 40 px, outer edge `--line-1`, dividers `--line-0`, inactive tab text `--text-muted`, terminal 12 px at line height 1.2). Measured at 1440 by 900 against the old dock on the same engine: terminal tab 1,326 differing pixels and Chat tab 1,491, all in the head's right end (the module's Codex, Cursor, menu and side buttons) and a few on the ask mark and send button; dock closed 38,880, which is exactly the 27 px status bar: the old hidden dock left the grid, the status bar fell into the dock's zero-height row and was not painted until the dock was opened, and now it is always there.

Removed code, for the record. From `ui/terminal-dock.ts` (276 lines, the whole file): `this.stage.addEventListener('keydown', (e) => { if (!isToggle(e)) e.stopPropagation(); });` (the only containment there was), `function isToggle(e) { return (isMac ? e.metaKey : e.ctrlKey) && !e.altKey && e.code === 'KeyJ'; }`, the exit line ``t.term.write(`\r\n\x1b[2m[${t.kind === 'claude' ? 'Claude Code' : 'shell'} exited · Restart runs it again]\x1b[0m\r\n`)`` keyed on the text frame `{"type": "exit"}`, and the socket `new WebSocket(`${proto}//${location.host}/api/terminal/${id}?ticket=${ticket}`)`. From `modules/shared/agent-consent.ts` (69 lines, the whole file): `this.button('Block', 'ghost', () => this.reply('block'))`, `this.later = this.button('Not now', 'ghost', () => this.reply('later'))`, `this.button('Allow', 'primary', () => this.reply('allow'))`, `this.onClose = () => { if (!this.done) this.send('later'); }`. From `ui/shell.ts`: `<section class="fl-dock" aria-label="Terminal" hidden></section>`, `const DOCK_KEY = 'formlit_dock_h'`, `dockOpen()`, `setDock(open)` (`setHidden(this.dock, !open); setClass(this.app, 'is-dock-open', open);`) and `dockResizer()` (height between 140 px and 70% of the window, written to `--fl-dock-open-h`). From `lit-dock.css`: every `.fl-dock*` and `.fl-term` rule except `.fl-dock-spacer`, which the Chat bar uses. From `lit-tokens.css`: `--fl-dock-open-h: 280px`.

### index.html · the dock's pre-paint script; src/styles/lit-dock.css · the dock's tracks
- refers-to: index.html (second inline script); src/styles/lit-dock.css :: the `:root[data-ft-dock...]` rules; src/styles/lit-shell.css :: .fl-app; src/dock-adapter.ts :: placement.sizes
- kind: rationale
- logged: unreleased · 2026-11-19

Zero flash: the dock's row or column is reserved before the first paint. A second inline script after the theme boot reads `formlit.dock` (or, when it is absent, the old bare height in `formlit_dock_h`) and writes `data-ft-dock`, `data-ft-dock-side`, `data-ft-dock-h`, `data-ft-dock-w`, `--ft-dock-size` and `--ft-dock-wsize` on `html`, clamped exactly as the module clamps them (height 140 px to 70% of the window, width 320 px to 40%). `lit-dock.css` turns those into `--fl-dock-h` (the fourth row of `.fl-app`, as before) or `--fl-dock-w` (a second column that exists only while the side is right; the title bar and status bar span both columns, the dock spans the main area and the filmstrip rows, in both filmstrip arrangements). The three places that hold the limits must change together: the script, `placement.sizes` in `dock-adapter.ts`, and the `min()` in `lit-dock.css`. The sizes use shares only (no `keepWidth`, no `canDockRight`), so the script never has to decide whether the right side is available. With the dock closed the page asks the engine nothing for it and the terminal emulator is not loaded (`dock/terminal.ts` is a lazy import of the module's).

### src/dock/ · module 2.1.0; src/dock-adapter.ts · chatPane, chat.ask, legacy; src/ui/chat-pane.ts · shown, hidden, closed, send; src/styles/lit-dock.css
- refers-to: src/dock/* (formvis commit 8bbdf61b); src/dock-adapter.ts :: formlitDock (chatPane, chat, placement.storage.legacy); src/ui/chat-pane.ts :: shown, hidden, closed, send, scroll, nearEnd; src/styles/lit-dock.css
- kind: change
- logged: unreleased · 2026-11-19

`src/dock/` is now module 2.1.0, byte for byte from formvis commit 8bbdf61b (`git archive 8bbdf61b frontend/src/dock`); the same 15 file names, 11 of them changed, none added or removed. The entries above describe 2.0.1 and what the adapter had to absorb; the two absorbed things are gone.

The ask line. 2.1.0 lets an app with its own Chat pane keep the module's line: `chat: { pane: chatPane, ask: 'line' }`. On Chat the text goes to the pane's `send`; on a terminal tab it opens Claude Code through `terminal.open('claude', { prompt })`, where the adapter adds the window's context as before. The pane's object now returns `busy` (the module leaves the typed text in the line while Claude answers), `shown`, `hidden` and `closed`, and no `focus`: with the line kept the module focuses its own input. `ChatPane.send` answers whether the engine took the message, so a refused send also leaves the text in the line. No rule and no selector in formlit names a module class outside `DOCK_PUBLIC` any more; the ones left are `.ft-dock` (four rules in `lit-dock.css` and `lit-shell.css`, the token map, and `closest('.ft-dock')` in `isDockChord`).

What the pane does with the calls. `shown()` reads the conversation (`load()`, once; it used to run when the pane was built) and, when the log was at its end the last time it was on screen, puts it at the end again. `hidden()` marks the pane away: a hidden log has no box, so `scroll()` no longer measures it. `closed()` (the tab's cross) also forgets the reading place, so the reopened tab starts at the newest message. The rule while the pane is on screen is unchanged: a message is followed when the log is within 80 px of its end. Seen: with the log at its end, a message that arrived while a terminal tab was in front left the log 257 px short of the end on return under 2.0.1, and 0 px under this change.

The guide. `placement.storage.legacy.read` answers `{ h, seen: true }`: a person who has the old `formlit_dock_h` has used the dock, so the moved layout does not start the first-run guide. A person with nothing stored still gets it.

Removed code, for the record. From `src/styles/lit-dock.css`: `.fl-app > .ft-dock.has-own-chat .ft-dock-ask { display: flex; }`. From `chatPane` in `src/dock-adapter.ts`: `const askLine = (): HTMLInputElement | null => dock().root.querySelector<HTMLInputElement>('input.ft-dock-ask-input');`, `void pane.load();`, `send: (text) => { if (pane.isBusy()) { const line = askLine(); if (line && !line.value) line.value = text; return; } void pane.send(text, windowContext(ctx), selectionNote()); },` and `focus: () => askLine()?.focus({ preventScroll: true }),`; from the adapter's result `chat: { pane: chatPane },`; from the legacy reader `return h > 0 ? { h } : null;`. From `src/ui/chat-pane.ts`: `async send(text: string, context = '', note = ''): Promise<void> { try { await this.api.cmd('chat.send', { text, context, note }); } catch (err) { this.onFail(err); } }` and `private scroll(): void { const l = this.log; if (l.scrollHeight - l.scrollTop - l.clientHeight < 80) l.scrollTop = l.scrollHeight; }`.

Measured at 1440 by 900 against captures taken on 2.0.1 before the change (dock closed, open on a terminal with its text hidden, open on Chat): 0 differing pixels in the terminal and Chat captures in both runs; the closed capture 0 in one run and 164 in the other, all inside the welcome page's demo thumbnails (rows 402 to 410 and 543 to 550), three levels in a channel at most, nowhere near the dock. Under 4x CPU, one layout in every frame across four tab switches (ask line 0, 832, 1440 by 40 on a terminal tab and on Chat). Still not served by 2.1.0 for formlit: a public way to read or set the dock's size, and the grip inside the top edge.

## The family's agent finder (unreleased, after v0.52.0) {#agent-finder}

### src/dock-adapter.ts · errorKind
- refers-to: src/dock-adapter.ts :: errorKind
- kind: change
- logged: unreleased · 2026-11-19

The engine now refuses to open a tab or to send in Chat with the finder's own sentence (backend log, #agent-finder): "Codex was not found. Looked in: ..." or "... was found at ... but does not start: ...". Neither holds the words "not installed", so `errorKind` answers `notInstalled` for those two shapes as well, and the dock does what it did before: it reads the programs again and opens its menu with the install line. Removed, for the record: `if (/not installed/i.test(err.message)) return 'notInstalled';`.

Left as it was, on purpose: the sentences the panel itself shows in that menu and in Chat's first line (`notInstalled`, `programMissing`) are the dock module's own, and nothing in `src/dock/` is edited here. Showing the finder's sentence there takes the adapter's `t` answering per program, as FormVis's adapter does (`tell`, `ownWords`), which is more than one change. `agentStatus` passes on `installed`, `version`, `install` and `signedIn` only, for `claude`, `codex` and `cursor`; the engine's fourth program, `antigravity`, is not read, so no tab or label appears for it. `src/ui/preferences.ts` still writes its own "Claude Code is not installed" line when `claudecode.status` says `installed: false`; the status now also carries `said`, which that line could show.

Checked: `npx tsc --noEmit` passes. Not seen in a window or a browser.

## Four agent programs (unreleased, after v0.52.0) {#four-agent-programs}

### src/dock/ at module 2.2.1
- refers-to: src/dock/ (every file); ../backend/tests/test_dock_module.py :: test_the_shared_dock_folder_is_the_one_its_manifest_describes
- kind: explainer
- logged: v0.55.0 · 2026-11-20

`src/dock/` is FormVis's folder at formvis commit 23b01889, module 2.2.1, each of its 16 files written out with `git show` and none edited here. Only the guide changed: its two sentences for a computer that has Claude Code end with "Codex, Cursor and Antigravity each get a button of their own here when they are on this computer." formlit's language tables carry no translation of the panel's sentences, so nothing else changed. The adapter is unchanged. `./formlit agents sync --check` says in step; `tests/test_dock_module.py` 8 passed.

### src/dock/ at module 2.2.0 · src/dock-adapter.ts · src/modules/shared/terminal.ts
- refers-to: src/dock/ (16 entries with MANIFEST.json, copied unchanged); src/dock-adapter.ts :: EngineProgram, record, formlitDock (its type, tabs, agentStatus); src/modules/shared/terminal.ts :: mounted, registerTerminal
- kind: feat
- logged: unreleased · 2026-11-19

`src/dock/` is FormVis's folder at formvis commit ddc893ae, module 2.2.0, each file written out with `git show` and none edited here; `agents.ts` is new in it. In 2.2.0 the panel takes its agent kinds from the adapter, so a fourth program needs no change inside the folder. Known difference in the DOM against 2.1.0, not in the look: every control carries `data-dock-part`, agent tabs carry `is-program`.

The adapter is `DockAdapter<'antigravity'>`: `tabs().builtin` lists `antigravity` after `cursor`; `record` passes the engine's kind `antigravity` through; `agentStatus` reads the fourth key of `terminal.agents` and, when Antigravity is not found or does not start, gives the engine's own sentence as the row's `note` (where it looked and how to install it). `terminal.open('antigravity', ...)` goes to `terminal.openAgent`, as Codex and Cursor do. The dock is held as `Dock<'antigravity'>`. The rows of Claude Code, Codex and Cursor are as they were: no `note` for them, which would be steps 2 to 5 of the move and more than one change.

Checked: `npx tsc --noEmit` passes. Not seen in a window or a browser: the fourth button, its row and the tab were not looked at; the engine side was seen through the routes (backend log, #four-agent-programs).

### src/ui/preferences.ts · Preferences.claude; src/styles/lit-library.css · .fl-claude-state; src/i18n/keys17.json · locales17 {#prefs-four-programs}
- refers-to: src/ui/preferences.ts :: Preferences.claude (codexBin, cursorBin, antigravityBin), the constructor's field rows; src/styles/lit-library.css :: .fl-claude-state; src/i18n/keys17.json :: entries 50 to 52; src/i18n/locales17/*.json :: "50" to "52"
- kind: feat
- logged: unreleased · 2026-11-20

The engine has stored, sealed and handed to the finder a path for Codex, Cursor and Antigravity since 0.55.0 (backend log, #window-key); Preferences now has a field for each, right under "Claude Code program": "Codex program", "Cursor program", "Antigravity program". They are three more entries of the same `claude` record, so they are the same row (`Dialog.field`), the same control (`cv-input`, no spellcheck, placeholder "found automatically"), are saved by the same `change` handler through `prefs.set` and filled by the same loop in `show()` from `prefs.get`. An empty field is an empty setting and the finder looks on its own, as for Claude Code.

`.fl-claude-state` reserves three lines (`min-height: 3lh`). Measured before this change under 4x CPU throttle in headless Chromium at 1440 by 900: saving an unusable Claude Code path made the status paragraph above the fields grow from one line to two ("... is not a program formlit can run, so it uses the one found on this computer"), and every row under it moved down 14.9 px. In German the "Checking for Claude Code..." line is replaced on open by a status that needs more lines. With the reservation, measured again (frame by frame for 5 s after opening and 4 s after each save, every row of the dialog's body, plus the layout-shift observer): no row moved and no shift on opening in English, German and Japanese, none on saving each of the four paths in English; the only movement was the dialog body scrolling to the next field that Tab focused. A status of four lines or more (a very long path) would still push the rows down.

The three labels are appended to the newest batch (keys17 and locales17, entries 50 to 52), so `test_every_new_string_has_a_translation_in_each_catalog` covers them: 1 passed. Each follows the language's own form of "Claude Code program" (keys.json 420); Hungarian writes "Codex-program" with a hyphen, as Hungarian joins a foreign name to a noun, which also keeps it from equalling the English. No native speaker has read them. Seen translated in the window in German and Japanese.

### src/styles/tokens.css · the FormVis names formlit lacked {#design-v}
- refers-to: src/styles/tokens.css :: --z-under, --z-local-2, --z-local-4, --z-local-5, --cv-tabs-h, --cv-action-blue, --cv-action-violet, --z-split, --z-flyout-col, --z-col-handle
- kind: feat
- logged: unreleased · 2026-11-20

The family's design alignment (decisions 1, 2, 4 and 5 of the design pass; formlit's rows in the design fact base: 147 FormVis names shared, none with another value, 7 missing). The token file now defines the 7 FormVis names it lacked, with FormVis's values: `--z-under` -1, `--z-local-2` 2, `--z-local-4` 4, `--z-local-5` 5 in the stacking scale, `--cv-tabs-h` 34px, `--cv-action-blue` #3b82f6 and `--cv-action-violet` #8b5cf6 in the app block. formlit's own `--z-split`, `--z-flyout-col` and `--z-col-handle` are the same three local layers FormVis names `--z-local-2`, `-4` and `-5` (a split, an open column over its neighbours, its resize edge), so each is now defined once as an alias of that name, with the value it had. No rule, literal or layout was touched; no value of a shared name changed, so the accent, the base font size and the z-index values are as they were.

Checked in headless Chromium at 1440 by 900, before and after, the seven modules in Studio Dark and Light: the resolved values of every custom property on `:root` (241 before, 248 after) differ only by the 7 added names; the screenshots are identical pixel for pixel, except one 256 px map tile that had not loaded yet in one Light capture of Map. A cold load under 4x CPU throttle, with the browser's blank page painted magenta so that an unpainted frame can be told apart: the first painted frame is the theme's ground (#111111 dark, #ecebe6 light), before and after; no white frame in dark and none in the old colours.

### src/ui/about-dialog.ts · thirdPartyNotices; src/styles/lit-shell.css · .fl-about-third-text
- refers-to: src/ui/about-dialog.ts :: AboutDialog, noticesText, thirdPartyNotices; src/styles/lit-shell.css :: .fl-about-third-text
- kind: feat
- logged: unreleased · 2026-11-29

The About box holds a second disclosure under Licences and notices, Third-party notices, which shows THIRD-PARTY-NOTICES.txt as the engine serves it (`/api/notices`). The text is fetched the first time the section opens, not with the dialog, because it is about 1.6 MB. The box has a fixed 280 px height from the start and scrolls inside itself, so the arrival of the text moves nothing; a failed fetch says so in the same box and is retried on the next opening. The `pre` is skipped by the translator (`SKIP`), so the licence texts stay as written; the three new strings have no translations yet and show in English. Colours, spacing, radius and font use tokens. Verified with `tsc --noEmit`; not verified in the window under throttling.

### src/state/develop.ts · loading, edits
- refers-to: src/state/develop.ts :: DevelopSession.loading, DevelopSession.edits, open, reload, set, patch, replace, toggleSection, changed
- kind: fix
- logged: unreleased · 2026-11-30

An edit made while a photo's settings were still loading was lost. `open` sets the new id and then awaits `develop.get`; in that gap `settings` still held the previous photo's values, and when the answer arrived `reload` replaced them and cleared `dirty`, so the edit was dropped without a save. The window test for a switch cancelled by returning to the open photo failed about half the time for this reason (it pressed the slider key during that gap; its `networkidle` wait returns at once on a loaded page). Now `loading` is true from the id change until that photo's settings arrive, and `set`, `patch`, `replace` and `toggleSection` ignore input while it is true, since the values on screen belong to the previous photo; the `photo` event that follows puts the sliders back. A refresh of the same photo (a `photos.changed` or undo reload) that started before an edit no longer overwrites it: `reload` compares the `edits` count from before its request and, when an edit came in between, keeps the local settings, takes the server's copy as `committed` and leaves the pending save to write the edit. The test now waits for the `develop.history` request that the `photo` event makes for the opened photo, which is the point where its settings are in place.

### src/ui/menu.ts · MENU_SHARE, menuCap, PopupMenu.floor, openUnder, openBeside, MenuBar.open {#menu-under-bar}
- refers-to: src/ui/menu.ts :: menuCap (after isSub); PopupMenu.openUnder (after openAt); PopupMenu.openBeside (the floor, cap and y); MenuBar.open (the open call)
- kind: fix
- logged: v0.57.0 · 2026-11-30

A menu-bar menu taller than the room under the bar covered the bar. `MenuBar.open` used `openAt`, the right-click routine, which puts a menu that does not fit below its point above it and then clamps it into the window, so a long File or Library menu landed at `top: 4px` over the bar; the CSS cap `calc(100vh - 8px)` is taller than the room under the bar. Submenus clamped to 4 px from the window top the same way. Port of FormVis 2.8.3 (FORM-MENU-OVERLAP-FIX 1.2.0, section 3): bar menus open with `openUnder`, top fixed at the button's bottom plus 4, no flip, an inline `max-height` of `menuCap(top)` (75% of the window, never past its bottom less 4 px) set while the card is `visibility: hidden`, before it is measured. `openBeside` reads the top menu's `floor` through `root()`, takes `menuCap(floor)` and never sets its top above the floor. The bar already closes its menu on `resize`, so the cap follows the window. Removed:

```ts
    m.menu.openAt(b.left, b.bottom + 4);
```

```ts
    const w = this.panel.offsetWidth, h = this.panel.offsetHeight, pad = 4;
    const y = Math.max(pad, Math.min(row.top - pad, window.innerHeight - h - pad));
```

### src/ui/menu.ts · PopupMenu.list, showMore; src/styles/panels.css · .cv-menu-list, .cv-menu-more {#menu-more-hint}
- refers-to: src/ui/menu.ts :: PopupMenu constructor (the card markup, `list`, the scroll listener), setItems (rows go into `list`), openAt, openUnder, openBeside (`list.scrollTop`, `showMore(true)` before `visibility = ''`), showMore; src/styles/panels.css :: after .cv-menu-sep
- kind: feat
- logged: v0.57.0 · 2026-11-30

The more-below hint, FormVis 2.8.4 (guide 1.2.0, rule 8 and section 3a). A menu cut off by the cap fades its bottom rows into its own glass and shows a 56 by 12 pill with a down chevron while rows remain below. Menus are see-through glass, so a gradient over the rows would show as a band and a mask on the card would fade its glass, border and shadow: the card (`.cv-menu`) no longer scrolls and holds `.cv-menu-list`, which scrolls and carries the mask, plus `.cv-menu-more`. `max-height` stays on the card. `showMore(true)` sets `has-more` with transitions off (`no-fade`) while the card is still hidden, so a menu opens with the hint in place and never fades it in; the list's `scroll` calls `showMore()` and the fade runs 160 ms out at the last row, 490 ms back in (`--menu-more` is a registered `@property`, so the mask animates). Reduced motion switches with no fade. The list keeps the card's hidden scrollbar (`scrollbar-width: none` and the WebKit rule), so the look is unchanged. The pill uses `--glass-bg`, `--glass-border` and `--text-secondary` and no z-index of its own. Nothing outside menu.ts reads the card's children or `scrollTop` (searched `src/`, `demo/src`, `demos/*/src` and `tests/`). formlit's menus have no arrow-key movement, so there is no focused row to keep out of the fade. Removed:

```ts
    this.panel = el('<div class="cv-menu" role="menu" hidden></div>');
    this.panel.addEventListener('scroll', () => this.closeSub(), { passive: true });
    this.panel.textContent = '';
    this.panel.appendChild(s);
    this.panel.appendChild(node);
    this.panel.scrollTop = 0;
```

### src/ui/menu.ts · barFloor, PopupMenu.openAt {#menu-point-floor}
- refers-to: src/ui/menu.ts :: barFloor (after menuCap); PopupMenu.openAt (floor, cap, top clamp, `showMore(true)`)
- kind: fix
- logged: v0.57.0 · 2026-11-30

Right-click and other point-anchored menus (FormVis 2.8.4, guide 1.2.0 rule 5 and section 3b). `openAt` still clamped to 4 px from the window top with only the stylesheet's `calc(100vh - 8px)` as a cap, so a long right-click menu opened low in the window could cover the menu bar. Now `openAt` takes `barFloor()` (the `.cv-menubar` bottom plus 4, or 4 when the bar has no height, as with the macOS system menus) as the root's `floor`, sets `max-height: menuCap(floor)` while the card is hidden, never places the top above the floor, and opens with the hint in place. It keeps the pointer-corner placement: below and right of the point, flipped above or left when there is no room. Its submenus follow through `openBeside`. Every point-anchored menu in formlit goes through `openAt`: the right-click menus of a photo (`modules/library/index.ts`, the longest, with three submenus), Collections and Folders (`sources.ts`), Keywords (`keyword-list.ts`), Publish Services (`publish.ts`), Presets, Snapshots and History (`modules/develop/left.ts`), and the panel header, module picker and filmstrip header menus (`modules/shared/workspace.ts`), plus the Collections and Publish add buttons. The other `contextmenu` listeners (People, the output template and saved lists, Map locations, Book cells) open dialogs or act at once, with no menu. `.cv-dd-pop` (ui/dropdown.ts) is a select list with its own 60vh cap and was not changed. A standalone menu does not close on `resize`, so its cap is taken when it opens. Removed:

```ts
    const top = Math.max(4, Math.min(fitsBelow ? y : y - h, window.innerHeight - h - 4));
```

## Form suite 0.58.0 {#form-suite-0-58-0}

### src/dock/ at module 2.3.1
- refers-to: src/dock/ (every file, MANIFEST.json included); ../setup/agents.py :: DOCK; ../agents/manifest.json :: dock.tabs; ../backend/tests/test_dock_module.py
- kind: feat
- logged: v0.58.0 · 2026-12-11

`src/dock/` is the family's dock module 2.3.1, every file copied as it is, none edited here. 2.3.0 adds Grok as a further agent kind, Install buttons for a program that is not on the computer (shown only when the adapter gives `install`), and Claude Code as the tab the dock opens on when no tab is open and Chat was not the last one shown; 2.3.1 gives the two Install buttons the adapter's base button class too. The recorded dock tab list in `setup/agents.py` `DOCK` and `agents/manifest.json` names `grok`, and the module test expects 2.3.1. formlit's language tables carry no translation of the panel's own sentences, so the changed and new ones (`programMissing`, `notInstalled`, `install`, `installing`, `installed`, the two guide sentences) show in English in every language, as the panel's other sentences do.

### src/dock-adapter.ts · src/modules/shared/terminal.ts · src/ui/preferences.ts · Grok
- refers-to: src/dock-adapter.ts :: FormlitAgent, OWN_AGENTS, record, formlitDock (tabs, agentStatus); src/modules/shared/terminal.ts :: mounted, registerTerminal; src/ui/preferences.ts :: claude, the Grok program field; src/i18n/keys17.json, locales17/*
- kind: feat
- logged: v0.58.0 · 2026-12-11

The adapter's further kinds are `FormlitAgent` (`antigravity` and `grok`). `tabs().builtin` lists `grok`, `record` keeps a `grok` tab's kind, and `agentStatus` reports Grok with the finder's own sentence as its note when it is not found or does not start, as for Antigravity. Preferences has a Grok program field under Antigravity's, saved as `grokBin`; "Grok program" is translated in all 25 tables (keys17, index 53).

### src/dock-adapter.ts · install · src/modules/shared/terminal.ts · INSTALLS
- refers-to: src/dock-adapter.ts :: formlitDock (install); src/modules/shared/terminal.ts :: INSTALLS, registerTerminal; src/i18n/keys17.json, locales17/* (54 to 58)
- kind: feat
- logged: v0.58.0 · 2026-12-11

The adapter's `install(kind, {cols, rows})` calls `terminal.installAgent` and returns the tab's record, so dock module 2.3.1 shows an Install button for any of the five programs that is not on the computer, runs it with one click in a new tab, and opens the program when the tab ends with it installed. The command palette has "Install Claude Code", "Install Codex", "Install Cursor", "Install Antigravity" and "Install Grok" (`agent.install.<kind>`), which run the same `Dock.install`; the five labels are translated in all 25 tables. The dock's own "Install {program}" button text stays English like the rest of the panel's sentences.

### src/ui/desktop-entry.ts · src/ui/toast.ts · src/ui/preferences.ts · src/app.ts · the applications menu notice
- refers-to: src/ui/desktop-entry.ts :: announceEntry, entryKnown, setEntry; src/ui/toast.ts :: toast (action); src/styles/panels.css :: .cv-toast.has-action, .cv-toast-act; src/ui/preferences.ts :: the AppImage switch; src/app.ts :: start; src/i18n/keys17.json, locales17/* (59, 60)
- kind: feat
- logged: v0.58.0 · 2026-12-11

After the window is revealed, `announceEntry` asks the shell for `desktop_entry_status` (only inside the desktop app) and, when the outcome is `added`, shows one notice through the existing toast: "FormLit was added to your applications menu. You can remove it now or turn this off at any time in Preferences." with a Remove button that calls `desktop_entry_set(false)`. `toast` takes an optional action: the text goes in a span beside a `cv-btn`, the notice stays 12 s, and pressing the button removes only that notice; plain toasts are unchanged. Preferences, Appearance, shows "Add to the applications menu (AppImage)" only when the shell says the app runs as an AppImage; the box shows the shell's answer after each change. Both sentences are translated in all 25 tables. No new overlay and no new stacking level: the notice lives in the toast root.

### src/ui/themes.ts · index.html · styles/tokens.css · panels.css · shell.css · 26 themes, FORM-DARK and the FormLit accent
- refers-to: src/ui/themes.ts :: THEMES, DEFAULT_THEME, DEFAULT_ACCENT, SAVED_DEFAULT_THEME, SAVED_DEFAULT_ACCENT, accentInk, readChoice, applyTheme; index.html :: the boot script (DEFAULT_THEME, DEFAULT_ACCENT, LIGHT, OLED, PROFILES, the saved fallback, --text-on-accent); src/styles/tokens.css :: :root[data-oled] --surface-raised; src/styles/panels.css :: .cv-dock-marker::after, .cv-group.is-tab-target > .cv-group-head::after; src/styles/shell.css :: .cv-vtl-clip; src/i18n/keys17.json, locales17/* (61 to 68)
- kind: feat
- logged: v0.58.0 · 2026-12-11

formlit's 16 themes were FormDeck's 16, so it had no extras of its own; with the family's FORM-DARK (a copy of FormPortal's AMOLED theme) and its nine new themes (Paper, Mist, Sage and Blossom, all light, then Graphite, Dusk, Fjord, Aurora and Cocoa) it offers exactly the family's 26, six of them light. AMOLED Black is true black now: every background, the tertiary one included, is `#000000`, and under `data-oled` (AMOLED Black and FORM-DARK) the raised surface is the node colour instead of a mix toward the text colour.

New users start on FORM-DARK with the FormLit accent `#5cb8ff` (the catalogue hue). A saved choice is read exactly as before and no storage generation moved: a saved choice missing its theme or accent falls back to Studio Dark and orange, the defaults it was saved under (`SAVED_DEFAULT_THEME`, `SAVED_DEFAULT_ACCENT`), in `readChoice` and in the boot script alike, so nobody's look changes on update.

Text drawn on the accent: `--text-on-accent` (the app's existing name; `--accent-ink` here already means accent-coloured text on a dark surface) is now set by `accentInk()` in `applyTheme` and by the same contrast sum in the boot script before first paint, black or white whichever reads better against the accent. The primary buttons and flyout items already used it; the dock marker label, the Add as tab label and the video timeline clip had a fixed white and use it now. The nine new theme names are translated in all 25 tables (Aurora already was).

### src/ui/ui-scale.ts · src/main.ts · index.html · ../src-tauri/src/ui_scale.rs · the interface scale
- refers-to: src/ui/ui-scale.ts (the family's file, unchanged); src/main.ts :: bootScale, syncScale; index.html :: the boot script (zoom); ../src-tauri/src/ui_scale.rs (the family's file, unchanged); ../src-tauri/src/main.rs :: invoke_handler, on_page_load; ../src-tauri/build.rs :: APP_COMMANDS; ../src-tauri/capabilities/default.json
- kind: feat
- logged: v0.58.0 · 2026-12-11

The interface scale is the family's: in the desktop app it is the web view's own page zoom (text stays sharp and each monitor's system scaling still applies), kept by the shell in `ui-scale.json` in its config folder and applied by `on_page_load` to every web view (the splash, the main window, the second window) as each page loads, so the window never paints at the wrong size first. `ui_scale_get` and `ui_scale_set` are app commands allowed in the default capability with `core:webview:allow-set-webview-zoom`. In a browser tab it is CSS `zoom` on the root, kept in `formai.uiScale`; the head's boot script applies it before the body paints and `bootScale()` agrees when the bundle runs. `syncScale()` reads the shell's value into the local copy before the app starts.

### src/ui/preferences.ts · Interface size · src/modules/shared/scale.ts · View, Interface Size
- refers-to: src/ui/preferences.ts :: scale, scaleCustom, syncScale, the Interface size field; src/modules/shared/scale.ts :: SCALE_MENU, registerScale; src/app.ts :: start, buildMenus (View); src/styles/lit-library.css :: .fl-prefs-scale, .fl-scale-custom; src/i18n/keys17.json, locales17/* (69 to 72)
- kind: feat
- logged: v0.58.0 · 2026-12-11

Preferences, Appearance, has Interface size: a list with 75, 90, 100, 110, 125 and 150% and Custom, and beside it a number box from 50 to 200 (%), both always shown so nothing moves when Custom is picked; either one calls `setScale`, and both follow the `formai:ui-scale` event, so a change from the menu shows at once. The View menu ends with an Interface Size submenu holding Zoom In, Zoom Out and Actual Size (`view.uiZoomIn`, `view.uiZoomOut`, `view.uiZoomReset`, also in the command palette), steps of 10%. No keyboard chord: Ctrl or Cmd with = and - already zoom the photo in the Library loupe (`view.zoomIn`, `view.zoomOut`), so `scaleChord` is not used and the interface size is reached from the menu, the palette and Preferences. The new words are translated in all 25 tables. The window test that every keys17 string differs from its English found that "Fjord" (nine tables) and "Graphite" (French) had been left as the English word; they are Fjordblau, Fjordblå, Bleu fjord, Gris graphite and the like now.

Checked in headless Chromium against a running engine, at 75% (1440 x 900) and 150% (1920 x 1200, so the layout is 1280 x 800): Preferences, the View menu and its submenu, no clipping or overlap in the new controls. In a browser tab, CSS zoom leaves media queries on the unzoomed width, so at 150% the title bar shows the module names as on a wide screen and the FormLit name is squeezed out; the desktop app's page zoom does not have this.

### src/styles/tokens.css · :root[data-oled] --surface-raised taken back
- refers-to: src/styles/tokens.css :: :root[data-oled]
- kind: fix
- logged: v0.58.0 · 2026-12-11

The themes change above set `--surface-raised` to the node colour under `data-oled`, so AMOLED Black and FORM-DARK drew it black. It is not a panel surface: it is the hover, selected and active fill (buttons, tabs, the selected grid cell, the active module) and the track of every slider, so on those two themes hovering and selecting showed nothing and the Accent strength track disappeared (seen at 100% in Preferences). The line is gone; every background and panel of AMOLED Black stays `#000000` through the theme's own variables, and the raised fill is again a faint grey mixed from the text colour.

## When the engine stops (v0.60.1) {#engine-lost}

### src/ui/engine-lost.ts · engineStatus, EngineLost · src/app.ts onStatus
- refers-to: src/ui/engine-lost.ts :: engineStatus, EngineLost · src/app.ts :: App events.onStatus
- kind: feat
- logged: v0.60.1 · 2026-12-14

A user on a Mac edited for a while after the engine had stopped, because the only sign was "Engine offline · reconnecting" in the status bar. `engineStatus(false)` waits three seconds (a reconnect after sleep is not a stop), then opens The engine stopped: what happened, that the last change may not be saved, where the two logs are, and Restart FormLit (`invoke('app_restart')` in the desktop app) or Reload in a browser, with Keep Waiting. `engineStatus(true)` closes it with a toast when the stream comes back. The status line stays as it was. Checked under 4x CPU and network throttling by stopping the engine with the window open: the dialog appears once after the grace, nothing behind it moves.

## External drives (v0.60.0) {#external-drives}

### src/ui/places.ts · system, example, driveNote, checkPlace
- refers-to: src/ui/places.ts :: the module
- kind: feat
- logged: v0.60.0 · 2026-12-14

Example paths in each system's own form (`/Volumes/Photos Drive/...`, `D:\...`, `/media/you/Photos Drive/...`), replacing `/Users/you/...` placeholders that misled Windows and Linux. `driveNote` is the short line beside a drive: "NTFS, read only on a Mac", "Read only", "Network", "exFAT" or "FAT". `checkPlace` calls `/api/files/check`.

### src/ui/folder-picker.ts · FolderPicker status, choose, newFolder, roots · pickFolder write
- refers-to: src/ui/folder-picker.ts :: FolderPicker, pickFolder
- kind: feat, fix
- logged: v0.60.0 · 2026-12-14

Drives show `label` with the `drive` icon (they had the `download` icon) and their note. The status line holds three lines of space from the start, so a message never moves the dialog; a listing that fails now says why there (it was swallowed). New Folder, kept left with `cv-btn-apart`, asks a name and calls `files.newFolder`, then opens the new folder. With `write`, Choose checks the folder first and stays open with the reason when it cannot be written. DOM: the rows keep `patchList`; text changes go through `setText`.

### src/ui/form.ts · FieldKind folder, FieldSpec.pick
- refers-to: src/ui/form.ts :: FieldKind, FieldSpec, Form.add
- kind: feat
- logged: v0.60.0 · 2026-12-14

Kind `folder` is the text box with Browse... beside it; Browse opens the picker at the typed folder (or the folder of a typed `.fldb`) and writes the choice into the field. `sync` treats it like a text field.

### src/modules/shared/catalog-commands.ts · Open, New, Export and Import Catalog, start notice
- refers-to: src/modules/shared/catalog-commands.ts :: registerCatalogCommands
- kind: feat
- logged: v0.60.0 · 2026-12-14

The catalog dialogs use `folder` fields; New Catalog, Export as Catalog and Copy to check the folder can be written. Open Catalog lists recent catalogs whose drive is not connected as "(T7 not connected)"; opening one gives the engine's sentence. At start the window asks `catalog.recent` once and shows its `notice`.

### src/modules/library/importer.ts · roots, Browse for To and Second Copy To
- refers-to: src/modules/library/importer.ts :: ImportDialog constructor, show
- kind: feat
- logged: v0.60.0 · 2026-12-14

Browse buttons beside the destination and second copy fields open the picker with `write`. The fields sit in `.fl-opt-pick` rows; `data-pref` still drives saving. Drives show label, icon and note as in the picker.

### src/modules/library/importer.ts · scan(everything), SHOWN, List All
- refers-to: src/modules/library/importer.ts :: ImportDialog.scan, renderFiles, look, rest, SHOWN; backend/app/engine/cmd_library.py :: scan
- kind: fix
- logged: v0.64.2 · 2026-12-25

The dialog imports the paths it holds, so a listing that stopped early left photos behind without a word. The status line now says where the listing stopped and that the rest is not imported, and List All asks for the whole folder, however long it takes. All of those files are then held and imported; only the first 5000 (`SHOWN`) get a cell, and the line says so. Files the person had unchecked stay unchecked. `look` counts scans, because a long List All can end after a newer scan of the same folder. The button sits in the bar before the spacer, so nothing beside it moves.

### src/i18n/keys21.json, locales21, index.ts · the sentences of 0.64.2
- refers-to: src/i18n/keys21.json; src/i18n/locales21/*.json; src/i18n/index.ts :: loaders21, initLanguage; setup/i18n_review.py :: PLAIN
- kind: feat
- logged: v0.64.2 · 2026-12-25

Eleven strings in all 25 languages: the import listing, the files Delete from Disk keeps, metadata that could not be saved, and the engine's two answers when a catalog cannot be changed yet. What a running job is called inside such an answer is translated by itself, like any other text. Where a language changes the noun with the number, the sentence is built around the number instead.

### src/modules/library/sources.ts · home, folderNodes, lib.volumeReconnect · src/state/catalog.ts · VolumeRow.movedTo
- refers-to: src/modules/library/sources.ts :: home, folderNodes, SourcePanels.folders onContext, commands · src/state/catalog.ts :: VolumeRow
- kind: feat
- logged: v0.60.0 · 2026-12-14

An offline drive's row says "Not connected", or "Found as [name]" when the engine found its folders on a plugged-in drive. Its context menu has Reconnect Drive...: with one candidate it asks to confirm; otherwise the picker opens at the first candidate or empty. The volume is looked up by the row's key (`volume:[mount]`) rather than put in the node's `data`, because a head row with data would be picked as a folder. `home` shows `C:\Users\[name]` as `~` too.

### src/ui/preferences.ts · modelsFolder, moveModels
- refers-to: src/ui/preferences.ts :: Preferences constructor, moveModels, show
- kind: feat
- logged: v0.60.0 · 2026-12-14

AI Models has a Folder row (the folder in use, Browse..., Use Default) and a status line with its space kept. A move runs as the engine's task; the line follows its `task` event and the dialog refreshes when it ends. When the chosen folder's drive is not connected, the row's tooltip says the default folder is in use.

### src/styles/lit-library.css · .fl-fp-status, .fl-fp-note, .fl-form-pick, .fl-opt-pick, .fl-models-folder
- refers-to: src/styles/lit-library.css :: the new rules
- kind: feat
- logged: v0.60.0 · 2026-12-14

Status lines reserve three lines at the 12 px size in `--warn`; picks are flex rows whose text box takes the room.

## Files with no entries {#no-entries}

No logged content at v0.1.0 for the remaining files in the map, including `app.ts`, `main.ts`, `second.ts`, `second-modes.ts`, `io/*`, `state/*`, the rest of `modules/library`, `modules/develop`, `modules/output` and `modules/shared`, the rest of `ui/`, and the remaining `lit-*.css` sheets.

### package.json · vite 8.3.8
- refers-to: package.json :: devDependencies.vite; package-lock.json
- kind: fix
- logged: after v0.61.1 · 2026-12-17 · no version change

GHSA-p4f5-76q4-ffq7 (critical): Vite 8.3.0 to 8.3.6 lets a dev server exposed to the network run code sent to it, and `npm audit` failed CI on 8.3.5. Vite moves to 8.3.8, still an exact pin (`npm install --save-exact vite@8.3.8`); 8.3.8 is the newest 8.3 release, so the window stays on the minor it was built and checked with. The dev server was never exposed (`server.host` is false) and Vite does not ship in the app. The lockfile is npm's output; it also moves rolldown 1.2.15 to 1.2.19 and @rolldown/pluginutils 1.0.1 to 1.1.2. Checked: `npm ci`, `npm audit --audit-level=low` (0 vulnerabilities), `npm run build`, `python setup/notices.py --check`.

### package.json · vite 8.3.5
- refers-to: package.json :: devDependencies.vite; package-lock.json
- kind: rationale
- logged: v0.46.7 · 2026-10-25

Family rule from `FAMILY_DEV_PLAN.md` v0.4.x Phase 2b (formai_dev sidecar): every frontend installs with zero `npm audit` findings. Vite 8.3.0 carries a `launch-editor` with two command-injection advisories in the dev server (ledger FB-004); 8.3.5 clears them. Dev dependency only, nothing in the shipped bundle changed. Verified: `npm install` then `npm audit` reports 0 vulnerabilities, `npm run typecheck` passes, `vite build` succeeds, and the dev server starts as VITE v8.3.5, answers 200 on localhost and prints no Network address.

## v0.61.0 · titlebar, menus, providers, the dock and Android (2026-12-15) {#android-suite}

- refers-to: index.html :: the chrome boot script; src/ui/caption-buttons.ts (new); src/ui/native-menu.ts (new); src/ui/providers.ts (new); src/ui/assistant.ts (new); src/io/android.ts (new); src/styles/lit-android.css (new); src/styles/lit-shell.css :: .fl-caption, .fl-resize-edge, .fl-providers, .fl-assistant-*; src/ui/shell.ts :: .fl-title-gap, CaptionButtons; src/ui/preferences.ts :: Providers, the Linux titlebar box, Android rows; src/app.ts :: buildMenus, app.assistant, followPlatform, listenAndroid, saveExports; src/dock-adapter.ts :: NAMES, providersTab, termuxTab, tabs; src/modules/shared/terminal.ts :: INSTALLS; src/i18n/keys18.json and locales18/ (new)
- kind: explainer

Chrome. The boot script decides `data-chrome` before the first paint from what the shell injected: `mac` (Tauri's `__FORMLIT_TITLEBAR`, or the platform when a window has none), `own` (Linux and Windows built undecorated), `desktop` (Linux's desktop titlebar kept on), `android` (from `__FORM_PLATFORM__`, with `data-form`) or `browser`. `mac` also sets `has-native-menus`, which the vendored sheet already uses to hide `.cv-menubar`, so no menu bar is ever drawn in a Mac window, not for one frame and not when building the system menu fails. The caption controls are built once in the header and shown by CSS only for `own`; they and the resize edges never re-render, only the Maximise icon and its labels change. Drag and double-click act on the header, the empty gap, the menu bar's empty space and the module strip's padding.

macOS menus. `NativeMenus` builds the system menu bar from the same `MenuDef` list and `Commands` registry as the in-window bar. Only shortcuts with Cmd become key equivalents: a plain-key shortcut (L, T, Tab) as a key equivalent would swallow typing in fields. Cut, Copy and Paste are the system's items at the top of Edit, because replacing Tauri's default menu removes them and WKWebView then loses Cmd+C in fields; Undo, Redo and Select All act on a focused text field instead of the catalog. The bar is rebuilt only when the catalog's path changes (File's recent list), not on every catalog event.

Providers and the Assistant. One section built once in Preferences; a change rewrites the fields it touches and the select's options only when the list changes (`setHtml` key). A key is written to the engine and the field cleared at once; what comes back is presence and the last four characters. The Assistant offers the model one tool, `run_command`, over the window's own command list less the dock, delete and catalog-switch commands, runs each call as the menu does, and appends lines to its log.

Dock. The shared module is hash-locked, so new kinds are only named here (`NAMES` for the module's label lookups; unknown kinds fall back to the terminal icon) and the Providers and Termux Agents entries are `own` tabs. On Android the built-in tabs are empty: no shell, Chat or desktop programs, only Termux's agents and the providers.

Android. `lit-android.css` keeps the full menu row on every form factor, scrolling sideways, touch-sized on tablets and phones; a phone hides the side panels and the module strip (the modules are in Window). Every export leaves through the shell's save sheet: `saveExports` takes the file paths from a finished export, book, slideshow, web, print, proof or catalog-export task and hands them to `FormlitAndroid.saveFiles`, which accepts only files inside the app's own storage.

AI models on Android (src/io/infer.ts, new; app.ts imports it only when `onAndroid()`). It listens for the engine's `infer` event, claims the run, loads onnxruntime-web 1.31.1 (`onnxruntime-web/webgpu`, pinned) the first time, keeps one session per model file, tries WebGPU and falls back to WebAssembly, and posts the outputs with the window key. No DOM is touched, so nothing on screen moves. Vite emits the WebAssembly file into every build; a computer never fetches it.

Translations. Every new string is in `keys18.json` with all 25 languages in `locales18/`; the page translator matches them in the DOM, and the patterned ones carry `{0}` and `{1}`.
