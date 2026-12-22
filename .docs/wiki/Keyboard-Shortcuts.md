# Keyboard Shortcuts

Mod is Command on macOS and Ctrl elsewhere. Help > Keyboard Shortcuts (Mod+/) lists every shortcut in the app. Single-letter keys do nothing while you type in a field.

## Modules and views

| Keys | Action |
| --- | --- |
| Alt+Mod+0 | Home. Single-letter photo keys do nothing there; the module and view keys leave it |
| Alt+Mod+1 | Library |
| D | Develop |
| Alt+Mod+3 to Alt+Mod+7 | Map, Book, Slideshow, Print, Web |
| G, E, C, N | Grid, Loupe, Compare, Survey |
| Z | Toggle zoom |
| I | Cycle the info overlay |
| Tab, Shift+Tab, Shift+F6 | Side panels, left panels, hide all panels |
| F6, T, \\ | Filmstrip, toolbar, filter bar |
| Alt+F6 | Collapse or expand the filmstrip |
| K | Cull view (Library) |
| Alt+Ctrl or Cmd+M | Focus Stack |
| In the Cull view: P, X, U, 0 to 5 | Pick, reject, unflag or rate the frame on screen, then move on (U stays) |
| In the Cull view: Shift+P | Keep this frame as a pick, reject the rest of its burst, go to the next burst |
| In the Cull view: Left, Right, Up, Down | Previous or next frame; previous or next burst, on its best frame |
| L, Shift+F | Lights Out, full screen |
| F11 | Second window |
| Shift+G, Shift+C, Shift+N | Second Window: Grid, Compare, Survey |
| Mod+= , Mod+- | Zoom In, Zoom Out (photo) |
| Mod+F, Alt+Mod+F | Find, Find by Description |
| Mod+L | Filters Off |
| Mod+J | Show Terminal |
| Shift+Mod+J | Claude Code in the dock |

## Rating and selection

| Keys | Action |
| --- | --- |
| P, X, U, \` | Pick, reject, unflag, toggle flag |
| 0 to 5, [ and ] | Rating, decrease and increase |
| 6 to 9 | Red, yellow, green and blue labels |
| B, Shift+B | Quick collection, target collection |
| Left, Right | Previous and next photo |
| Mod+A, Mod+D | Select all, select none |
| Shift+Left, Shift+Right | Add Previous or Next to Selection |
| Alt+Mod+A, Alt+Shift+Mod+D | Select Flagged Photos, Deselect Unflagged Photos |
| Mod+Up, Mod+Down | Increase or Decrease Flag Status |
| Mod+G, Shift+Mod+G, S | Stack, unstack, collapse or expand a stack |
| Shift+S | Move to Top of Stack |
| Mod+[, Mod+] | Rotate Left (CCW), Rotate Right (CW) |
| Mod+' | Create Virtual Copy |
| Shift+Mod+B | Clear Quick Collection |
| Alt+1 to Alt+9 | Apply Keyword Shortcut 1 to 9 (the keyword set's keywords) |
| Alt+Mod+K | Painter |
| Alt+Shift+J | Move to Selects (session) |
| Backspace or Delete | Remove Photos... |
| Mod+Backspace | Delete Rejected Photos... |
| Alt+Shift+Mod+Backspace | Delete Photos from Disk... |
| F2 | Rename photos |

## Develop

| Keys | Action |
| --- | --- |
| R, Q, Shift+E, Shift+W, W | Crop, healing, red eye, masking, white balance selector |
| Shift+T | Guided Upright |
| J | Clipping |
| Y, \\ | Before and after side by side, show Before |
| Shift+R | Reference View: a fixed reference photo beside the one you edit |
| Shift+Mod+C, Shift+Mod+V, Alt+Mod+V | Copy, paste, paste from previous |
| Shift+Mod+S, Alt+Shift+Mod+A | Sync settings, auto sync |
| Shift+Mod+U, Shift+Mod+R | Auto settings, reset all settings |
| Mod+N, Shift+Mod+N | New snapshot, new develop preset |
| Alt+Shift+Mod+Up | Swap Before and After settings |
| Alt+Shift+Mod+Left, Alt+Shift+Mod+Right | Copy After's Settings to Before, Copy Before's Settings to After |
| Alt+Shift+Mod+M | Match Total Exposures |
| Alt+Shift+Mod+T, H, S, L, G | Targeted Adjustment: Tone Curve, Hue, Saturation, Luminance, B&W Mix |
| Z | Toggle Zoom |

## Photo and file

| Keys | Action |
| --- | --- |
| Shift+Mod+I | Import |
| Alt+Shift+Mod+N | New Shoot from Template |
| Alt+Mod+J | Chat with Claude in the dock |
| Alt+Mod+R | Refine Photos |
| Shift+Mod+E, Alt+Shift+Mod+E | Export, export with previous |
| Mod+E | Edit In |
| Mod+H, Mod+M, Shift+Mod+M | HDR, panorama and HDR panorama merge |
| Alt+Shift+Mod+I, Alt+Mod+D | Enhance, denoise |
| Alt+Shift+C | Assisted culling |
| Mod+S | Save metadata to files |
| F12 | Trigger a tethered capture |
| Mod+Enter | Impromptu slideshow |
| Mod+Z, Shift+Mod+Z or Mod+Y | Undo, redo |
| Mod+, | Preferences |
| Alt+Shift+Mod+, | Plug-in Manager |
| Mod+/ | Keyboard Shortcuts |

## Changing a shortcut

Help > Keyboard Shortcuts lists every command that has keys, grouped (Application, Develop, Edit, Library, Modules, Photo, View, Other) and sorted by name. It is a list only: formlit has no place in the window to change a shortcut yet. The command registry can rebind keys (`setKeys` and `resetKeys` in `frontend/src/ui/commands.ts`), but nothing in the window calls it, so treat rebinding as a known gap. Shortcuts follow the physical key, so they work the same on any keyboard layout.

## Related

[[User-Manual]] · [[Manual-Library]] · [[Manual-Develop]]
