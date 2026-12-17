# Manual: Develop

The Develop module is where a photo gets its look. Press D, or choose Develop in the module picker. Nothing you do here changes the original file: the edits are settings in the catalog, and the preview, the 1:1 view and every export come from the same engine, so what you see is what you export.

## Left panels

| Panel | What it does |
| --- | --- |
| Navigator | The whole photo with the zoomed area |
| Presets | Built-in and your own presets in groups, with an Amount slider. Resting the pointer on a preset previews it; clicking applies it. Right-click your preset for Rename..., Update with Current Settings, Export..., Export Group... and Delete |
| Snapshots | Named states of the photo. Develop > New Snapshot... (Mod+N); right-click for Rename..., Update with Current Settings, Copy Snapshot Settings to Before, Delete |
| History | Every change, newest on top. Click a step to go back to it; right-click for Copy History Step Settings to Before |

Develop > New Develop Preset... (Shift+Mod+N) saves the current settings as a preset, with a choice of which groups it includes. File > Import Develop Profiles and Presets... brings in .xmp presets and profiles, .cube looks and .dcp camera profiles.

## Right panels

| Panel | Controls |
| --- | --- |
| Histogram | The tones of the photo as developed. Develop > Show Clipping (J) marks clipped highlights and shadows |
| Basic | Profile and Profile Amount; Temp and Tint (with the White Balance Selector, W); Exposure, Contrast, Highlights, Shadows, Whites, Blacks; Texture, Clarity, Dehaze; Vibrance, Saturation |
| Tone Curve | Highlights, Lights, Darks and Shadows regions with their splits, and point curves |
| Color Mixer | Hue, Saturation and Luminance for eight bands (Red, Orange, Yellow, Green, Aqua, Blue, Purple, Magenta), Point Color, and the B&W mix for a black and white look |
| Color Grading | Shadows, Midtones, Highlights and Global wheels, with Blending and Balance |
| Detail | Sharpening (Amount, Radius, Detail, Masking) and Noise Reduction (Luminance, Detail, Contrast, Color, Color Detail, Color Smoothness) |
| Lens Corrections | Profile corrections (distortion and vignetting from the bundled lens database), manual Distortion and Vignetting, and defringe (purple and green fringe, with the Fringe Color Selector) |
| Transform | Upright, Guided Upright (Shift+T), Vertical, Horizontal, Rotate, Aspect, Scale and offsets |
| Effects | Post-crop vignette (Amount, Midpoint, Roundness, Feather, Highlights) and Grain (Amount, Size, Roughness) |
| Lens Blur | Blur Amount, Focal Distance, Focal Range, Boost; Build Depth Map, Visualize Depth, Lens Blur Focus and Brushes |
| Calibration | Shadows Tint and the Red, Green and Blue primaries |
| Layers | Masks and their order |

Each panel's switch turns that group off and on so you can compare. Develop > Profile Browser... shows every profile with a preview.

## Tools

| Tool | Where | Key |
| --- | --- | --- |
| Crop and Straighten | Tool strip under the histogram | R |
| Healing (heal, clone, remove) | Tool strip | Q |
| Red Eye Correction | Tool strip | Shift+E |
| Masking | Tool strip | Shift+W |
| White Balance Selector | The eyedropper in Basic, and the Develop toolbar | W |
| Targeted Adjustment: Tone Curve, Hue, Saturation, Luminance, B&W Mix | The target buttons in Tone Curve and Color Mixer | Alt+Shift+Mod+T, H, S, L, G |
| Point Color, Skin Tone Selector | Color Mixer | |
| Fringe Color Selector | Lens Corrections, Defringe | |

## Masks

Open Masking (Shift+W) and add a mask: Brush, Linear Gradient, Radial Gradient, Color Range, Luminance Range, Depth Range, Edge Range, or an AI mask (Subject, Sky, Background, People, Objects, Landscape). People masks can pick parts: Face Skin, Body Skin, Eyebrows, Eye Sclera, Iris and Pupil, Lips, Teeth, Hair, Clothes. Landscape masks pick Sky, Water, Vegetation, Mountains and more. Each mask has its own sliders, color tint and curve. AI masks need their model; FormLit offers to download it the first time.

## Before and After

- View > Before/After Left/Right (Y) shows both; Show Before (\\) flips to the original.
- Develop > Copy After's Settings to Before, Copy Before's Settings to After, Swap Before and After Settings, Reset Before to Defaults.
- Develop > Reference View (Shift+R) shows a fixed reference photo beside the one you edit; Set as Reference Photo picks it, and Match Look to Reference fits this photo's tone and color to it.

## Copying settings between photos

Develop > Copy Settings... (Shift+Mod+C), Paste Settings (Shift+Mod+V), Paste Settings from Previous (Alt+Mod+V), Sync Settings... (Shift+Mod+S) and Auto Sync (Alt+Shift+Mod+A), which applies every change to all selected photos. Auto Settings (Shift+Mod+U) sets the basic tones for you; Reset All Settings (Shift+Mod+R) goes back to the defaults. Match Total Exposures (Alt+Shift+Mod+M) evens out the brightness of a set, Noise Reduction by ISO sets noise reduction from each photo's ISO, and Auto B&W Mix sets the black and white mix.

## Soft proofing

Develop > Soft Proofing shows the photo as it will print or export in another color space; Destination Gamut Warning marks colors that fall outside it, and Create Proof Copy makes a virtual copy to edit for that output.

## Merges and AI

From the Photo menu, with the right photos selected:

| Command | Key | Makes |
| --- | --- | --- |
| HDR Merge... | Mod+H | One HDR photo from bracketed exposures |
| Panorama Merge... | Mod+M | One panorama |
| HDR Panorama Merge... | Shift+Mod+M | A panorama from bracketed sets |
| Focus Stack... | Alt+Mod+M | One sharp photo from a focus series |
| Astro Stack... | | A cleaner night sky from a series |
| Flash and Window Blend... | | A blend of flash and ambient frames |
| Enhance... | Alt+Shift+Mod+I | Raw Details and Super Resolution |
| Denoise... | Alt+Mod+D | AI noise reduction (in Develop) |
| Retouch Skin... | | Skin smoothing on people |
| Apply My Style..., Check My Style | | Your own look learned from your edits |

Merged and enhanced results are new photos beside the originals. Photo > Show Control Maps... shows what the AI saw. The merges, faces and Remove are not available on Android.

## Related

[[User-Manual]] · [[Manual-Export-and-Publish]] · [[Keyboard-Shortcuts]] · [[Pipeline]]
