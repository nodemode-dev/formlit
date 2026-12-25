# Manual: Export, Edit In and Publish

How photos leave FormLit: as files you export, as a round trip through another editor, as a client proofing gallery, or kept in step with a destination by a publish service.

## Export

1. Select the photos (Edit > Select All, Mod+A, for the whole source).
2. File > Export... (Shift+Mod+E).
3. Pick a preset on the left (web, email, print, client galleries, stock, archive and your own), or set the sections:
   - **Export Location**: Same folder as original, or a Folder; Put in subfolder; Existing files (Choose a new name, Overwrite without warning, Skip); Add to catalog and Stack with original.
   - **File Naming**: Rename with a template, Custom text and Start number; Extensions as Keep case, lower case or UPPER CASE.
   - **File Settings**: Image format (JPEG, PNG, TIFF, PSD, JPEG XL, WebP, AVIF, HEIC, DNG, or Original), Quality, Limit file size, Bit depth, Compression, Color space, and HDR Output with HDR headroom (Ultra HDR JPEG with a gain map, 10-bit PQ for AVIF and JPEG XL, or 32-bit float TIFF). Original exports the untouched file with an XMP sidecar holding your edits; DNG writes a linear DNG of the original plus the sidecar.
   - **Image Sizing**: Resize to fit by Long Edge, Short Edge, Width and Height, Dimensions, Megapixels or Percentage; Don't enlarge; Resolution.
   - **Output Sharpening**: Sharpen for Screen, Matte Paper or Glossy Paper, at Low, Standard or High.
   - **Metadata**: what to Include, Remove person info, Remove location info.
   - **Watermarking**: text or a PNG file, with Size, Opacity, Anchor, Inset, Color and Shadow.
   - **Video**: Include videos, as the Original file or H.264 (MP4) when FFmpeg is present.
   - **After export**: Do nothing, Show in folder, Open in application, or Send by FTP or SFTP.
4. Press Export. Progress shows in the status bar and the export can be cancelled.

File > Export with Previous (Alt+Shift+Mod+E) repeats the last export on the selection without the dialog.

On Android, the finished file is offered through Android's save sheet (ACTION_CREATE_DOCUMENT): you choose the name and place. Several files go to a folder you pick. See [[Manual-Android]].

## Edit In another app

File > Edit In... (Mod+E) sends the selected photo to another program: pick one FormLit found, or Other application... and Choose an application... to add your own. Send a copy with your edits, a copy without them, the original, or layers, and choose the format, color space and bit depth for the copy. Edit In is a desktop feature.

## Proofing galleries for clients

1. File > Export Proofing Gallery... Give it a Title, an Image size, a Note to the client, and whether to Show file names. It writes a gallery the client opens in any browser, with no account.
2. The client marks picks, rejects and stars, and sends back the selections file (or the copied text).
3. File > Import Client Selections... reads it. Choose Apply picks and rejects and Apply stars.

## Publish services

A publish service keeps a destination in step with a published collection: new and edited photos are exported and sent, and photos you remove from the collection are deleted at the destination.

1. In the Library's Publish Services panel, press the plus button and pick a Service: Hard Drive (a Folder), FTP Server (FTP server, Server path, Username, Password), WebDAV or Nextcloud (Folder URL, Username, Password), S3-Compatible Storage (Endpoint, Region, Bucket, Key prefix, Access key, Secret key, Addressing, Public read), or a plug-in you installed. Choose the export preset in Export with. Passwords and keys are never shown again; leaving one empty when editing keeps the stored value.
2. Right-click the service for Create Published Collection..., Create Published Intelligent Collection..., Create Published Collection Set..., Edit Settings... and Remove Service...
3. Drag photos into a published collection, then right-click it and choose Publish Now (or press Publish).
4. Where the service takes comments, the Comments panel (right side of Library) shows them and lets you reply.

File > Plug-in Manager... (Alt+Shift+Mod+,) lists installed publish plug-ins and any that failed to load. Plug-ins run inside FormLit with your permissions, so install only ones you trust. [[Publish-Plug-ins]] is for people writing one.

## Saving edits into the files

Your edits live in the catalog. To let other programs see ratings, keywords and develop settings, choose Metadata > Save Metadata to Files (Mod+S), which writes XMP sidecars (or into JPEG, TIFF and DNG files, if that is chosen in Preferences). A location you took away with Remove Location is then taken out of the file as well. Metadata > Read Metadata from Files brings changes made elsewhere back in. Preferences can write XMP automatically after every change.

## Related

[[User-Manual]] · [[Manual-Library]] · [[Manual-Output-Modules]] · [[Manual-Settings]]
