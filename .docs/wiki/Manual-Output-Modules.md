# Manual: Map, Book, Slideshow, Print and Web

The five output modules turn a set of photos into something to show. They work on the photos of the current source (a folder or collection) or the filmstrip selection. Every output module has a **Template Browser** on the left (built-in layouts, and Save Template for your own) and a **Saved** panel (Saved Books, Saved Slideshows, Saved Prints, Saved Webs) where Save keeps the current layout with its photos as a collection you can reopen.

| Module | Key |
| --- | --- |
| Map | Alt+Mod+3 |
| Book | Alt+Mod+4 |
| Slideshow | Alt+Mod+5 |
| Print | Alt+Mod+6 |
| Web | Alt+Mod+7 |

## Map

Places photos on a map by their GPS location.

- **Search Map** finds a place; Zoom In and Zoom Out, and the Map style menu changes the map.
- The filter buttons show Tagged, Untagged, Visible or None of the photos on the map. Fit Photos frames all tagged photos.
- Drag photos from the filmstrip onto the map to give them a location. **Location** (right) shows and edits the place, with Look Up Address and Remove Location.
- **Saved Locations** keeps named places, each with a radius and an option to keep it private; Save Location adds one and Use Map Centre puts it at the middle of the map.
- **Track Log** shows a GPS track on the map and matches photos to it by capture time.

## Book

Lays photos out on pages for a printed or PDF book.

- **Book Settings**: the book preset and size, resolution, sharpening and JPEG quality, and print-ready files (an interior PDF and a wrap cover PDF with bleed and a spine sized to the page count, with spine text), optionally as PDF/X-1a.
- **Auto Layout**: fill every page with one press; Reset clears it.
- **Page**: the page template, page numbers and photo captions; Save as Custom Page... keeps your own. View pages as Single Page or Spread.
- **Text** and **Type and Background**: captions, text size and style, alignment, text color and page backgrounds.
- **Export Book...** writes the book.

## Slideshow

- **Options** (Zoom to fill frame, Stroke border, Cast shadow, margins), **Overlays** (Identity plate, Text overlay), **Backdrop** (color), **Titles** (Intro screen, Ending screen and their text), **Playback** (Music, Slide length, Crossfade, Pan and zoom, Fit to music, Random order, Repeat, Audio balance) and **Video Export** (size, frame rate and quality; H.264 MP4 with your music and the sound of video clips).
- **Preview** plays in the window; **Play** plays full screen (Play is also Enter). Next Slide, Previous Slide, Pause and Exit control it.
- **Export PDF...** and **Export Video...** save the slideshow. Video export needs FFmpeg; PDF export works without it.
- Window > Impromptu Slideshow (Mod+Enter) plays the current photos at once with the last settings.

## Print

- **Layout Style**: Grid, Package or Custom.
- **Image Settings**, **Layout** (margins, grid, cell size, Portrait or Landscape), **Cells** (Add Cell, Delete Cell for packages and custom layouts), **Page** (a caption from the Title, Caption, Date, Exposure or Custom Text), **Print Job** (send to the Printer or to a PDF) and **Color Management**.
- **Print...** prints, **Print One** prints one copy, **Printer Settings...** opens the printer's options. Printing to a PDF or page JPEGs saves files instead.

## Web

Builds a web gallery you can upload or keep as files.

- **Site Info** (title, description, contact), **Color Palette**, **Appearance** (layout, grid, image size), **Image Info** (captions), **Output Settings** (size, quality, metadata: Copyright Only, Copyright and Contact, All Except Camera Info, All Metadata or None) and **Upload Settings** (FTP).
- Preview it as Desktop, Tablet or Phone, or with **Preview in Browser**.
- **Export...** writes the gallery to a folder; **Upload** sends it to the server set in Upload Settings.

## On Android

Map, Book, Slideshow, Print and Web open on Android too. Each file they write is offered through Android's save sheet (ACTION_CREATE_DOCUMENT) so you choose the name and place; a gallery with several files goes to a folder you pick. PDF/X output is not available on Android. See [[Manual-Android]].

## Related

[[User-Manual]] · [[Manual-Export-and-Publish]] · [[Keyboard-Shortcuts]]
