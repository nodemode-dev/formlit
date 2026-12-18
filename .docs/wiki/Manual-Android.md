# Manual: FormLit on Android

FormLit for Android is the same window and the same engine as the desktop app, for tablets, Samsung DeX, Chromebooks and phones. It needs Android 14 or later on a 64-bit Arm device. The Android app is new (v0.61.0) and has not been tried on a real device yet, so expect rough edges and report what you find.

## Installing

Download `formlit-<version>-android-arm64.apk` from the FormLit release, open it on the device, and allow installs from that source when Android asks.

## The screen

- The whole menu row (File, Edit, Library, Photo, Metadata, Develop, View, Window, Extensions, Help) shows on every device, sized for touch on tablets and phones, and scrolls sideways when it does not fit.
- On a tablet or with DeX and a mouse, the side panels and module tabs show as on a computer.
- On a phone the grid takes the screen; the side panels and module tabs give way, and the modules are in the Window menu.
- With a keyboard attached, the keyboard shortcuts work as on a computer ([[Keyboard-Shortcuts]]).

## Getting photos in

Open a photo or video from Files, Drive, a mail attachment or any app with FormLit, or share one or several to FormLit. Each is copied into FormLit (up to 4 GB per file) and added to the catalog. Only photos and videos are taken.

## Saving and exporting

Every file FormLit writes leaves through Android's own save sheet (ACTION_CREATE_DOCUMENT), never a silent download:

1. Export as usual (File > Export..., or a Book, Slideshow, Print, Web, proofing gallery or catalog export).
2. When it finishes, Android's save sheet opens. Choose the place and name, and save.
3. If the export wrote several files, Android asks for a folder instead and FormLit saves each file into it.

The originals stay inside FormLit's own storage.

## What is the same

The catalog, folders, collections, keywords, metadata, the Library grid and Loupe, developing photos, exports, Map, publishing, the Assistant and the AI models. Developing is slower than on a computer. The AI models download from Preferences, AI Models as on a computer and run on the GPU where the device's WebView offers WebGPU, otherwise more slowly on the CPU.

## What is not available

These say "Not available on Android" where you would use them, and Preferences, Engine lists them: camera raw files, HEIC and HEIF, JPEG XL, AVIF and compressed TIFF files, finding a healing source automatically, brush edge snapping, HDR, panorama and focus stack merges, faces and Remove, PDF/X output, tethered capture, Edit In, catalogs on external drives, and the dock's terminal and Chat tabs.

## Agents through Termux

Claude Code, Codex, OpenCode and Grok Build can run on the device inside Termux:

1. Install Termux.
2. In FormLit's dock, choose Termux Agents. FormLit asks for Termux's Run commands permission.
3. Install the agents inside Termux. FormLit lists only the ones Termux has, and shows the two setup steps when Termux does not answer.

Ollama is reached by its address, on another computer or in Termux. Cursor and Antigravity have no Android version. This path has not been tested on a device.

## Related

[[User-Manual]] · [[Android]] · [[Manual-Export-and-Publish]]
