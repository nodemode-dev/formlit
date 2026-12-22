# User Manual

This manual is for the person using FormLit to organize, develop and deliver photos. It uses the labels exactly as the app shows them. Developer pages start at [[Architecture]].

FormLit keeps your photos in a **catalog**. Importing adds photos to it without changing the files; every edit is stored as settings in the catalog (and, if you choose, in XMP sidecars), so your originals are never touched. Every change can be undone with Edit > Undo, including changes an agent made.

## Home

FormLit opens on Home. The card at the top imports photos (you can also drop them anywhere on the page), opens the Library or sets up your agent. Under it are your newest imports and three demos; click a photo to open it in the Library.

The panel on the left has your Library, Recent photos and Collections with their counts, the commands that start something new, the catalogs you opened lately, agent setup, and Preferences at the foot. Drag its edge to make it 180 to 420 pixels wide, double-click the edge to reset it, or hide it with the arrow tab. FormLit remembers both.

The Home button in the module picker, Window > Home and Alt+Mod+0 bring you back; Back at the top of the page returns to where you were. To start in the module you used last, turn off "Show Home when formlit starts" in Preferences > Appearance.

## The window

| Part | What it does |
| --- | --- |
| Menu bar | File, Edit, Library, Photo, Metadata, Develop, View, Window, Extensions, Help. On macOS these are in the system menu bar; on Windows and Linux FormLit draws them in its own titlebar |
| Module picker | Home, Library, Develop, Map, Book, Slideshow, Print, Web. Right-click it to hide modules you do not use (they stay in the Window menu) |
| Left panels | Sources and presets: Navigator, Session, Catalog, Folders, Collections, People and Publish Services in Library; Navigator, Presets, Snapshots and History in Develop |
| Center | The grid, the photo, the map or the page you are working on, with a toolbar under it (View > Show Toolbar, T) |
| Right panels | Information and controls: Histogram, Quick Develop, Keywording, Keyword List, Metadata, Comments in Library; Basic to Calibration in Develop |
| Filmstrip | The photos of the current source, along the bottom (or the top: View > Filmstrip at Top) |
| Dock | Terminal, Claude Code, Chat and the other agents (Window > Show Terminal) |

Click a panel's header to open or close it; Alt-click opens it alone. Drag a header to reorder panels in their column. Tab hides the side panels, Shift+Tab the left ones, Shift+F6 everything.

## Workspaces

Window > Workspace switches between layouts: Default, Culling: Big Grid, Editing: Wide Panels, One at a Time, Working with Claude and Photo Only. Save Workspace... keeps your own layout (panel order, sizes, the filmstrip), Delete Workspace... removes one of yours, Solo Mode: Left Panels and Solo Mode: Right Panels keep only one panel open per side, and Reset Panels shows every panel again.

## Pages of this manual

| Page | Covers |
| --- | --- |
| [[Manual-Library]] | Catalogs, importing, folders and collections, rating and flagging, keywords and metadata, culling, faces, stacks, sessions, tethering |
| [[Manual-Develop]] | Every Develop panel and tool, masks, presets, snapshots, history, Before and After, merges and AI enhancement |
| [[Manual-Output-Modules]] | Map, Book, Slideshow, Print and Web |
| [[Manual-Export-and-Publish]] | Export, Edit In, proofing galleries, publish services, saving metadata to files |
| [[Manual-Settings]] | Preferences, themes, languages, interface size, the titlebar, AI models |
| [[Manual-AI-and-Agents]] | The Assistant, Providers, the dock, Claude Code, Chat, agent access, extensions |
| [[Manual-Android]] | Using FormLit on an Android tablet, Chromebook or phone |
| [[Keyboard-Shortcuts]] | Every shortcut |

## Common tasks

**Import a shoot, cull it and export the picks**

1. File > Import Photos and Videos... (Shift+Mod+I). Choose the source, then Add, Copy, Copy as DNG or Move, and the destination. Press Import.
2. Press K for the Cull view. Press P to pick, X to reject, 1 to 5 to rate; FormLit moves to the next frame.
3. Library > Show Picks Only.
4. Edit > Select All (Mod+A), then File > Export... (Shift+Mod+E). Pick a preset or set the location and size, and press Export.

**Give a set of photos the same look**

1. Develop one photo (D opens Develop).
2. Select the others in the filmstrip with Shift or Mod clicks.
3. Develop > Sync Settings... (Shift+Mod+S). In Synchronize Settings, tick the groups to copy and press Synchronize.

**Undo something**

Edit > Undo (Mod+Z). Edit > Redo (Shift+Mod+Z or Mod+Y). The Develop History panel also lets you go back to any earlier step of one photo.

## Help menu

Keyboard Shortcuts (Mod+/), Demos... and the three demo catalogs (Library and Develop Demo; Masks and Presets Demo; Map, Book, Slideshow, Print and Web Demo) to try FormLit on sample photos, Chat with Claude, Claude Code, AI Agents... (opens Preferences at the agent settings) and About formlit (version, licences and notices).

## If something goes wrong

If the engine stops, a dialog offers Restart FormLit. More fixes are on [[Troubleshooting]].
