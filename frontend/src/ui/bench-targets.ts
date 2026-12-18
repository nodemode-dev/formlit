export interface BenchTarget {
  id: string;
  commands: string[];
  label: string;
  where: string;
  module?: string;
  menu?: string;
  panel?: string;
  open?: string;
  needs?: string[];
  none?: string[];
  cmds?: string[];
}

const TOOLS = ['develop.tool.crop', 'develop.tool.spot', 'develop.tool.redeye', 'develop.tool.masks', 'develop.tool.skin', 'develop.tool.guided'];
const GRID = ['view.grid'];

const T =(id: string, commands: string[], label: string, where: string, more: Partial<BenchTarget> = {}): BenchTarget => ({ id, commands, label, where, ...(more.open && TOOLS.includes(more.open) ? { none: TOOLS } : {}), ...more });
const one = (id: string, label: string, where: string, more: Partial<BenchTarget> = {}): BenchTarget => T(id, [id], label, where, more);

export const BENCH_TARGETS: BenchTarget[] = [
  one('library.import', 'Import Photos and Videos', 'Library, Import', { module: 'library', menu: 'File', cmds: ['library.import'] }),
  one('folder.synchronize', 'Synchronize Folder', 'Library menu, Synchronize Folder', { menu: 'Library', cmds: ['library.syncFolder', 'lib.folderSync'] }),
  one('library.findMissing', 'Find Missing Photos', 'Library menu, Find Missing Photos', { menu: 'Library', cmds: ['library.findMissing'] }),
  one('photo.relink', 'Locate Missing Photo', 'Library menu, Locate Missing Photo', { menu: 'Library', cmds: ['library.locate'] }),
  one('library.buildSmartPreviews', 'Build Intelligent Previews', 'Library menu, Build Intelligent Previews', { menu: 'Library', cmds: ['library.buildSmartPreviews'] }),
  one('autoImport.set', 'Auto Import Settings', 'File menu, Auto Import Settings', { menu: 'File', cmds: ['library.autoImportSettings', 'library.autoImport'] }),
  one('tether.start', 'Start Tethered Capture', 'File menu, Start Tethered Capture', { menu: 'File', cmds: ['library.tether'] }),
  one('tether.capture', 'Trigger Capture', 'Library, Tethered Capture bar, Shutter', { module: 'library', menu: 'File', cmds: ['library.tetherCapture'] }),
  one('photo.saveMetadata', 'Save Metadata to Files', 'Metadata menu, Save Metadata to Files', { menu: 'Metadata', cmds: ['photo.saveMetadata'] }),
  one('photo.rate', 'Star rating', 'Library, Toolbar, Stars', { module: 'library', menu: 'Photo', cmds: ['photo.rate0', 'photo.rate1', 'photo.rate2', 'photo.rate3', 'photo.rate4', 'photo.rate5'] }),
  one('photo.flag', 'Flag as Pick', 'Library, Toolbar, Pick', { module: 'library', menu: 'Photo', cmds: ['photo.pick', 'photo.reject', 'photo.unflag'] }),
  one('photo.label', 'Colour label', 'Library, Toolbar, Colour labels', { module: 'library', menu: 'Photo', cmds: ['photo.label.red', 'photo.label.yellow', 'photo.label.green', 'photo.label.blue', 'photo.label.purple', 'photo.label.none'] }),
  one('collection.create', 'New Collection', 'Library, Collections, New Collection', { module: 'library', menu: 'Library', cmds: ['lib.colNew', 'lib.colNewSmart', 'lib.colNewSet'] }),
  one('keyword.create', 'Create Keyword Tag', 'Library, Keyword List, Create Keyword Tag', { module: 'library', cmds: ['kw.create', 'kw.createInside'] }),
  one('keyword.merge', 'Merge Into', 'Library, Keyword List, right-click a keyword, Merge Into', { module: 'library', panel: 'lib.keywordList', cmds: ['kw.merge'] }),
  one('template.applyMetadata', 'Apply Metadata Template', 'Metadata menu, Apply Metadata Template', { menu: 'Metadata', cmds: ['template.metadata'] }),
  one('stack.group', 'Group into Stack', 'Photo menu, Group into Stack', { menu: 'Photo', cmds: ['photo.stack'] }),
  one('stack.auto', 'Auto-Stack by Capture Time', 'Photo menu, Auto-Stack by Capture Time', { menu: 'Photo', cmds: ['photo.autoStack'] }),
  one('photo.virtualCopy', 'Create Virtual Copy', 'Photo menu, Create Virtual Copy', { menu: 'Photo', cmds: ['photo.virtualCopy'] }),
  one('library.query', 'Library Filter, Text', 'Library, Filter Bar, Text', { module: 'library', open: 'view.filterBar', needs: GRID, menu: 'Library', cmds: ['view.filterBar'] }),
  one('library.facetColumns', 'Library Filter, Metadata', 'Library, Filter Bar, Metadata', { module: 'library', open: 'view.filterBar', needs: GRID }),
  one('library.filterPresetSave', 'Filter preset', 'Library, Filter Bar, Preset, Save Current Settings as New Preset', { module: 'library', open: 'view.filterBar', needs: GRID }),
  one('photo.rename', 'Rename Photos', 'Metadata menu, Rename Photos', { menu: 'Metadata', cmds: ['library.rename'] }),
  one('photo.setCaptureTime', 'Edit Capture Time', 'Metadata menu, Edit Capture Time', { menu: 'Metadata', cmds: ['library.captureTime'] }),
  one('ai.findFaces', 'Find Faces', 'Library, People, Find Faces', { module: 'library', menu: 'Library', cmds: ['library.findFaces'] }),
  one('people.name', 'Unnamed faces', 'Library, People, Unnamed', { module: 'library', panel: 'lib.people' }),
  one('people.confirm', 'Named people', 'Library, People, Named', { module: 'library', panel: 'lib.people' }),
  one('gps.search', 'Search Map', 'Map, Search', { module: 'map' }),
  one('gps.tracklog', 'Load GPX', 'Map, Track Log, Load GPX', { module: 'map', panel: 'map.tracklog' }),
  one('location.save', 'Save Location', 'Map, Saved Locations, Save Location', { module: 'map', panel: 'map.locations' }),
  one('develop.before', 'Before and After', 'Develop, Toolbar, Before and After', { module: 'develop', cmds: ['develop.beforeAfter', 'develop.before'] }),
  one('develop.setBefore', "Copy After's Settings to Before", "Develop menu, Copy After's Settings to Before", { menu: 'Develop', cmds: ['develop.copyAfterToBefore', 'develop.resetBefore', 'dev.snapBefore', 'dev.histBefore'] }),
  one('develop.beforeToAfter', "Copy Before's Settings to After", "Develop menu, Copy Before's Settings to After", { menu: 'Develop', cmds: ['develop.copyBeforeToAfter', 'develop.swapBeforeAfter'] }),
  one('develop.proofProfiles', 'Soft Proofing', 'Develop, Toolbar, Soft Proofing', { module: 'develop', cmds: ['develop.softProof'] }),
  one('develop.auto', 'Auto Settings', 'Develop, Basic, Tone, Auto', { module: 'develop', menu: 'Develop', cmds: ['develop.auto'] }),
  one('develop.whiteBalancePick', 'White Balance Selector', 'Develop, Toolbar, White Balance Selector', { module: 'develop', cmds: ['develop.wbPicker'] }),
  one('develop.update', 'Basic', 'Develop, Basic', { module: 'develop', panel: 'dev.basic' }),
  one('develop.set', 'Quick Develop', 'Library, Quick Develop', { module: 'library', panel: 'lib.quick' }),
  one('develop.autoBw', 'Auto B&W Mix', 'Develop, B&W, Auto', { module: 'develop', menu: 'Develop', cmds: ['develop.autoBw'] }),
  one('preset.import', 'Import Develop Profiles and Presets', 'File menu, Import Develop Profiles and Presets', { menu: 'File', cmds: ['preset.importFiles'] }),
  one('preset.apply', 'Presets', 'Develop, Presets', { module: 'develop', panel: 'dev.presets' }),
  one('preset.exportGroup', 'Export Group', 'Develop, Presets, right-click a preset, Export Group', { module: 'develop', panel: 'dev.presets', cmds: ['dev.presetExportGroup'] }),
  one('develop.history', 'History', 'Develop, History', { module: 'develop', panel: 'dev.history' }),
  one('develop.historyRestore', 'History steps', 'Develop, History, a step', { module: 'develop', panel: 'dev.history' }),
  one('snapshot.create', 'New Snapshot', 'Develop, Snapshots, New Snapshot', { module: 'develop', menu: 'Develop', cmds: ['develop.snapshot'] }),
  one('develop.reset', 'Reset All Settings', 'Develop, Reset', { module: 'develop', menu: 'Develop', cmds: ['develop.reset'] }),
  one('develop.copy', 'Copy Settings', 'Develop, Copy', { module: 'develop', menu: 'Develop', cmds: ['develop.copy'] }),
  one('develop.paste', 'Paste Settings', 'Develop, Paste', { module: 'develop', menu: 'Develop', cmds: ['develop.paste'] }),
  one('develop.sync', 'Sync Settings', 'Develop, Sync', { module: 'develop', menu: 'Develop', cmds: ['develop.syncSettings'] }),
  one('develop.matchExposure', 'Match Total Exposures', 'Develop menu, Match Total Exposures', { menu: 'Develop', cmds: ['develop.matchExposure'] }),
  one('develop.noiseByIso', 'Noise Reduction by ISO', 'Develop menu, Noise Reduction by ISO', { menu: 'Develop', cmds: ['develop.noiseByIso'] }),
  T('enhance.dialog', ['ai.denoise', 'ai.superResolution'], 'Enhance', 'Photo menu, Enhance', { menu: 'Photo', cmds: ['photo.enhance', 'develop.aiDenoise'] }),
  one('develop.lensProfile', 'Enable Profile Corrections', 'Develop, Lens Corrections, Enable Profile Corrections', { module: 'develop', panel: 'dev.optics' }),
  one('develop.autoCa', 'Remove Chromatic Aberration', 'Develop, Lens Corrections, Remove Chromatic Aberration', { module: 'develop', panel: 'dev.optics' }),
  one('develop.upright', 'Upright', 'Develop, Transform, Upright', { module: 'develop', panel: 'dev.geometry' }),
  one('develop.uprightGuides', 'Guided Upright', 'Develop, Transform, Upright, Guided', { module: 'develop', open: 'develop.tool.guided' }),
  one('develop.autoStraighten', 'Auto Straighten', 'Develop, Crop and Straighten, Auto Straighten', { module: 'develop', open: 'develop.tool.crop' }),
  one('develop.aiMask', 'Subject mask', 'Develop, Masking, Create New Mask, Subject', { module: 'develop', open: 'develop.tool.masks' }),
  one('develop.aiPeople', 'People mask', 'Develop, Masking, Create New Mask, People', { module: 'develop', open: 'develop.tool.masks' }),
  one('develop.aiParts', 'People Parts mask', 'Develop, Masking, Create New Mask, People Parts', { module: 'develop', open: 'develop.tool.masks' }),
  one('develop.sampleDepth', 'Depth Range mask', 'Develop, Masking, Create New Mask, Depth Range', { module: 'develop', open: 'develop.tool.masks' }),
  one('develop.addLayer', 'New Layer', 'Develop, Layers, New Layer', { module: 'develop', panel: 'dev.layers' }),
  one('develop.spotSource', 'Heal', 'Develop, Healing, Mode, Heal', { module: 'develop', open: 'develop.tool.spot' }),
  one('develop.removeFill', 'Remove', 'Develop, Healing, Mode, Remove', { module: 'develop', open: 'develop.tool.spot' }),
  one('develop.findDust', 'Dust', 'Develop, Healing, Distractions, Dust', { module: 'develop', open: 'develop.tool.spot' }),
  one('develop.removePeople', 'People', 'Develop, Healing, Distractions, People', { module: 'develop', open: 'develop.tool.spot' }),
  one('ai.depth', 'Build Depth', 'Develop, Lens Blur, Build Depth', { module: 'develop', panel: 'dev.lensBlur', cmds: ['develop.lensBlurDepth'] }),
  one('develop.lensBlurFocus', 'Focus and Refine', 'Develop, Lens Blur, Focus and Refine', { module: 'develop', panel: 'dev.lensBlur' }),
  one('ai.hdrMerge', 'HDR Merge', 'Photo menu, HDR Merge', { menu: 'Photo', cmds: ['photo.hdr'] }),
  one('ai.panoMerge', 'Panorama Merge', 'Photo menu, Panorama Merge', { menu: 'Photo', cmds: ['photo.pano'] }),
  one('ai.hdrPanoMerge', 'HDR Panorama Merge', 'Photo menu, HDR Panorama Merge', { menu: 'Photo', cmds: ['photo.hdrPano'] }),
  T('cull.dialog', ['cull.analyze', 'cull.apply'], 'Assisted Culling', 'Library menu, Assisted Culling', { menu: 'Library', cmds: ['library.cull'] }),
  one('cull.groups', 'Cull view', 'Library, Toolbar, Cull', { module: 'library', cmds: ['view.cull'] }),
  one('export.run', 'Export', 'Library, Export', { module: 'library', menu: 'File', cmds: ['library.export', 'library.exportPrevious'] }),
  one('print.layout', 'Cells', 'Print, Cells', { module: 'print', panel: 'print.cells' }),
  one('print.run', 'Print', 'Print, Print', { module: 'print' }),
  one('book.autoLayout', 'Auto Layout', 'Book, Auto Layout', { module: 'book' }),
  one('book.export', 'Export Book', 'Book, Export Book', { module: 'book' }),
  one('slideshow.export', 'Export Video or PDF', 'Slideshow, Export Video', { module: 'slideshow' }),
  one('web.export', 'Export or Upload', 'Web, Export', { module: 'web' }),
  one('publish.createService', 'Set Up Publish Service', 'Library, Publish Services, Set Up Publish Service', { module: 'library', panel: 'lib.publish' }),
  one('publish.run', 'Publish Now', 'Library, Publish Services, right-click a collection, Publish Now', { module: 'library', panel: 'lib.publish', cmds: ['pub.publishNow'] }),
  T('editIn.dialog', ['photo.editIn', 'editIn.addApp'], 'Edit In', 'Photo menu, Edit In', { menu: 'Photo', cmds: ['library.editIn'] }),
];

const BY_CMD = new Map<string, string>();
for (const t of BENCH_TARGETS) for (const c of t.cmds ?? []) if (!BY_CMD.has(c)) BY_CMD.set(c, t.id);

export const benchTargetFor =(windowCommand: string): string | undefined => BY_CMD.get(windowCommand);
