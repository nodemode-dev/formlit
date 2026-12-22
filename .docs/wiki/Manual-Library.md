# Manual: Library

The Library module is where photos come in and get organized. Open it with Alt+Mod+1, the module picker or Library on Home.

## Catalogs

A catalog is the file that holds your photos' records and edits. The default one is in the Formlit folder in your home folder.

- File > New Catalog... makes an empty one; File > Open Catalog... opens another (recent catalogs are listed, and those on a drive that is not connected are marked).
- File > Import from Another Catalog... brings photos and their edits in from a second catalog.
- File > Export as Catalog... writes the selected photos into a new catalog.
- Every folder field has Browse...; the picker lists plugged-in drives by name and marks read-only, network, exFAT and FAT ones. New Folder makes a folder there.

## Importing

File > Import Photos and Videos... (Shift+Mod+I), or drop files on the window.

1. **Source**: pick folders or a card. Check All and Uncheck All choose which photos come in.
2. **How**: Add (keep the files where they are), Copy, Copy as DNG, or Move.
3. **File Handling**: Build Previews (None, Embedded and Sidecar, Standard), Second Copy To for a backup, and skipping duplicates.
4. **File Renaming**: Filename (unchanged), Date - Sequence, Date - Camera Name, Name - Sequence, Shoot Name - Filename or Custom, with Custom Text and a start number.
5. **Apply During Import**: Develop Settings, Metadata (Creator, Copyright) and Keywords.
6. **Destination**: Import To, Organize (By date in three patterns, Into one folder, or Custom) and Put in subfolder.
7. Press Import. Save Current Settings as New Preset... keeps these choices as an import preset.

File > Enable Auto Import watches a folder and imports what lands there (Auto Import Settings... sets the folder). Library > New Shoot from Template... (Alt+Shift+Mod+N) makes a collection set for a job with its intelligent collections, then imports.

## Sources: the left panels

| Panel | What it does |
| --- | --- |
| Navigator | A small view of the photo with the zoomed area; click to move |
| Session | A capture session: a folder with Capture, Selects, Output and Trash folders. Tethered shots land in Capture and exports go to Output. File > New Session..., Open Session..., Close Session; Library > Move to Selects (Alt+Shift+J), Move to Session Trash, Move Back to Capture |
| Catalog | All Photographs, Quick Collection and Previous Import |
| Folders | The folders on disk. Right-click a folder for Create Folder inside..., Rename..., Move Folder Into..., Update Folder Location..., Synchronize Folder..., Show Parent Folder, Hide This Parent, Remove from Catalog... and, on a drive, Reconnect Drive... |
| Collections | Your own groups. Create Collection... (Mod+N), Create Intelligent Collection... (filled by rules), Create Collection Set...; right-click for Rename..., Edit Intelligent Collection..., Set as Target Collection, Delete... |
| People | Faces found in the catalog, grouped by person |
| Publish Services | Destinations kept in step with a collection; see [[Manual-Export-and-Publish]] |

## Views

| View | Key | Use |
| --- | --- | --- |
| Grid | G | Thumbnails; the toolbar's Thumbnails slider sets the size |
| Loupe | E | One photo; Z toggles zoom, I cycles the info overlay |
| Compare | C | Select and Candidate side by side; Make Candidate the Select, Swap Select and Candidate |
| Survey | N | Several photos at once; remove one with its close button |
| Cull | K | One frame at a time, grouped into bursts, with sharpness, exposure and eyes-open hints |

View > Show Filter Bar (\\) filters by Text, Attribute (Flag, Rating, Color, Kind, Edited or Unedited), Metadata or Describe ("What is in the photo", which needs the search model and indexing). Filters Off is Mod+L. Edit > Find... (Mod+F) and Find by Description... (Alt+Mod+F) search directly, and Find Similar Photos finds look-alikes of the selected one.

## Rating, flags and labels

| Do this | Menu | Key |
| --- | --- | --- |
| Pick or reject | Photo > Flag as Pick, Set Flag: Rejected, Unflag | P, X, U |
| Rate | Photo > No Rating, 1 Star to 5 Stars | 0 to 5; [ and ] step |
| Color label | Photo > Red, Yellow, Green, Blue, Purple, No Color Label | 6 to 9 |
| Quick Collection | Photo > Add to Quick Collection, Clear Quick Collection | B, Shift+Mod+B |
| Target collection | Photo > Add to Target Collection | Shift+B |

Photo > Auto Advance moves to the next photo after each rating or flag. Metadata > Edit Color Label Set... renames the labels. Library > Painter (Alt+Mod+K) applies one thing to every photo you click: Keywords, Label, Flag, Rating, Rotation, a Develop Preset or the Target Collection.

## Culling with help

Library > Assisted Culling... (Alt+Shift+C) groups similar frames and suggests the best of each by sharpness, exposure and open eyes. Library > Refine Photos... (Alt+Mod+R) runs a multi-pass cull over the selection. In the Cull view, Shift+P keeps the frame as a pick, rejects the rest of its burst and moves on.

## Keywords and metadata

- **Keywording** (right panel): type keywords for the selected photos; keyword sets give nine shortcuts (Alt+1 to Alt+9).
- **Keyword List**: every keyword. Right-click for Create Keyword Tag..., Create Keyword Tag inside..., Edit Keyword Tag..., Merge Into..., Move to Top Level, Assign to Selected Photos, Remove from Selected Photos, Show Photos with This Keyword, Delete... and Purge Unused Keywords...
- **Metadata** (right panel): title, caption, copyright, location and the camera's data.
- **Metadata menu**: Save Metadata to Files (Mod+S), Read Metadata from Files, Apply Metadata Template..., Apply Keyword Set..., Code Replacements..., Choose Code Set..., Import Code Replacements..., Required Fields..., Check Required Fields, Sync Metadata, Edit Capture Time..., Rename Photos... (F2).

## Faces

Library > Find Faces looks for faces in the selection (the model downloads the first time). View > Show Face Regions draws them; Library > Draw Face Region adds one by hand. Name people in the People panel.

## Stacks and copies

Photo > Group into Stack (Mod+G), Unstack (Shift+Mod+G), Collapse or Expand Stack (S), Move to Top of Stack (Shift+S), Auto-Stack by Capture Time... Photo > Create Virtual Copy (Mod+') makes a second version of a photo with its own edits; Set Copy as Master swaps them.

## Removing photos

Photo > Remove Photos... (Backspace) takes photos out of the catalog and leaves the files. Delete Rejected Photos... (Mod+Backspace) and Delete Photos from Disk... (Alt+Shift+Mod+Backspace) also delete the files, after asking.

## Keeping the catalog in step with the disk

Library > Synchronize Folder..., Check for Changed Files, Find Missing Photos, Locate Missing Photo..., Build Standard-Sized Previews, Build Intelligent Previews (smaller stand-ins so you can edit while the originals are offline) and Discard Intelligent Previews.

## Tethered capture

File > Start Tethered Capture... connects a camera (gphoto2 on macOS and Linux, digiCamControl on Windows). Trigger Capture is F12; Live View shows the camera's view; Stop Tethered Capture ends it. Tethering is a desktop feature.

## Related

[[User-Manual]] · [[Manual-Develop]] · [[Keyboard-Shortcuts]]
