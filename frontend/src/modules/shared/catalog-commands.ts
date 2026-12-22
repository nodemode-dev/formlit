import { PLACE_KEY, type Ctx } from '../../app';
import { events } from '../../io/events';
import { catalog } from '../../state/catalog';
import { library, type Photo } from '../../state/library';
import { synchronizeFolder } from '../library/folder-sync';
import type { SecondMode, SecondMsg } from '../../second-modes';
import { askForm } from '../../ui/askform';
import { Dialog } from '../../ui/dialogs';
import { el, escapeHtml } from '../../ui/dom';
import { example } from '../../ui/places';
import { openPreferences } from '../../ui/preferences';
import { toast } from '../../ui/toast';
import { SECOND_CHANNEL } from '../../second';
import { whenDone } from './tasks';

class ShortcutsDialog extends Dialog {
  private readonly list = el('<div class="fl-keys"></div>');
  constructor(private readonly ctx: Ctx) {
    super('Keyboard Shortcuts', 640);
    this.body.appendChild(this.list);
    this.button('Done', 'primary', () => this.close());
  }
  show(): void {
    const groups = new Map<string, Array<[string, string]>>();
    for (const c of this.ctx.commands.all()) {
      const keys = this.ctx.commands.keyLabel(c);
      if (!keys) continue;
      const g = c.id.split('.')[0];
      const name = { app: 'Application', view: 'View', photo: 'Photo', develop: 'Develop', library: 'Library', edit: 'Edit', module: 'Modules', lib: 'Library' }[g] ?? 'Other';
      if (!groups.has(name)) groups.set(name, []);
      groups.get(name)?.push([this.ctx.commands.label(c), keys]);
    }
    const html = [...groups.entries()].sort((a, b) => a[0].localeCompare(b[0])).map(([g, rows]) => `<div class="fl-sub">${escapeHtml(g)}</div>${rows.sort((a, b) => a[0].localeCompare(b[0])).map(([l, k]) => `<div class="fl-keys-row"><span>${escapeHtml(l)}</span><kbd>${escapeHtml(k)}</kbd></div>`).join('')}`).join('');
    if (this.list.dataset.key !== html) { this.list.dataset.key = html; this.list.innerHTML = html; }
    this.open();
  }
}

let secondRef: Window | null = null;
const secondCh = new BroadcastChannel(SECOND_CHANNEL);

async function openSecondWindow(mode?: SecondMode): Promise<void> {
  const url = `${window.location.origin}${window.location.pathname}?second=1${mode ? `&mode=${mode}` : ''}`;
  if ('__TAURI_INTERNALS__' in window) {
    const { WebviewWindow } = await import('@tauri-apps/api/webviewWindow');
    const existing = await WebviewWindow.getByLabel('second');
    if (existing) { if (mode) secondCh.postMessage({ kind: 'mode', mode } satisfies SecondMsg); await existing.setFocus(); return; }
    new WebviewWindow('second', { url, title: 'FormLit · Second Window', width: 1200, height: 800 });
    return;
  }
  if (secondRef && !secondRef.closed) { if (mode) secondCh.postMessage({ kind: 'mode', mode } satisfies SecondMsg); secondRef.focus(); return; }
  secondRef = window.open(url, 'formlit-second', 'popup,width=1200,height=800');
}

function broadcastActive(): void {
  const ch = secondCh;
  let hover: number | null = null;
  const send = () => {
    const sel = library.selected();
    const photos: Record<string, Photo> = {};
    for (const id of sel.slice(0, 24)) { const p = library.photo(id); if (p) photos[id] = p; }
    ch.postMessage({ kind: 'state', photo: library.photo(library.active) ?? null, photos, sel, active: library.active, view: { source: library.source, filter: library.filter, sort: library.sort } } satisfies SecondMsg);
  };
  library.listen('selection', send);
  library.listen('list', send);
  library.listen('photos', (ids) => { if (ids.some((id) => library.selection.has(id) || id === library.active)) send(); });
  document.addEventListener('pointerover', (e) => {
    const cell = (e.target as HTMLElement).closest?.<HTMLElement>('.fl-cell[data-id]');
    const id = cell ? Number(cell.dataset.id) : null;
    if (id === hover) return;
    hover = id;
    ch.postMessage({ kind: 'hover', id, photo: library.photo(id) ?? null } satisfies SecondMsg);
  }, { passive: true });
  ch.onmessage = (e: MessageEvent) => {
    const d = e.data as SecondMsg;
    if (d.hello) { send(); return; }
    if (d.kind !== 'select') return;
    const ids = (d.sel ?? []).filter((id) => library.photos.has(id));
    if (!ids.length) return;
    library.selection.clear();
    for (const id of ids) library.selection.add(id);
    library.active = d.active !== null && d.active !== undefined && ids.includes(d.active) ? d.active : ids[0];
    library.anchor = library.active;
    library.emitSelection();
  };
}

interface AutoImport { enabled: boolean; watch: string; destination: string; folderTemplate: string; renameTemplate: string; keywords: string[]; preset: string }

export function registerCatalogCommands(ctx: Ctx): void {
  let shortcuts: ShortcutsDialog | null = null;
  let autoOn = false;
  broadcastActive();
  void ctx.api.cmd<AutoImport>('autoImport.get').then((s) => { autoOn = !!s.enabled; }, () => undefined);
  void ctx.api.cmd<{ notice?: string }>('catalog.recent').then((r) => { if (r.notice) toast(r.notice, 'error'); }, () => undefined);
  events.on('autoImport', (e) => {
    if (e.error) toast(`Auto Import: ${String(e.error)}`, 'error');
    else if (e.count) toast(`Auto imported ${String(e.count)} ${Number(e.count) === 1 ? 'photo' : 'photos'}`);
  });
  events.on('catalog.changed', () => {
    try { localStorage.removeItem('formlit_library_view'); sessionStorage.setItem(PLACE_KEY, 'work'); } finally { window.location.reload(); }
  });
  let lastCheck = 0;
  const checkFiles = (force = false) => {
    if (!force && (document.visibilityState !== 'visible' || Date.now() - lastCheck < 4000)) return Promise.resolve(null);
    lastCheck = Date.now();
    const ids = [...new Set([...(library.active !== null ? [library.active] : []), ...library.selected(), ...library.ids.slice(0, 3000)])];
    return ctx.api.cmd<{ changed: number[]; conflicts: number[] }>('library.checkFiles', { ids }).then((r) => {
      if (r.changed.length) toast(`${r.changed.length} ${r.changed.length === 1 ? 'photo was' : 'photos were'} changed on disk and reloaded`);
      return r;
    }, () => null);
  };
  window.addEventListener('focus', () => void checkFiles());
  document.addEventListener('visibilitychange', () => void checkFiles());
  ctx.commands.add(
    {
      id: 'library.syncFolder', label: 'Synchronize Folder...', enabled: () => library.source.kind === 'folder',
      run: () => {
        const f = catalog.tree.folders.find((x) => x.id === library.source.id);
        if (f) void synchronizeFolder(ctx, f);
      },
    },
    {
      id: 'library.checkFiles', label: 'Check for Changed Files',
      run: async () => {
        const r = await checkFiles(true);
        if (r && !r.changed.length) toast(r.conflicts.length ? `${r.conflicts.length} ${r.conflicts.length === 1 ? 'photo has' : 'photos have'} newer metadata on disk` : 'No files changed on disk');
      },
    },
    {
      id: 'library.openCatalog', label: 'Open Catalog...',
      run: async () => {
        let recent: string[] = [];
        let offline: Array<{ path: string; drive: string }> = [];
        let current = '';
        try { const r = await ctx.api.cmd<{ current: string; recent: string[]; offline?: Array<{ path: string; drive: string }> }>('catalog.recent'); recent = r.recent.filter((p) => p !== r.current); offline = r.offline ?? []; current = r.current; } catch (err) { ctx.fail(err); return; }
        const short = (p: string) => p.split(/[\\/]/).slice(-2).join('/');
        const v = await askForm('Open Catalog', `formlit restarts its window on the catalog you open. Now open: ${current}`, [
          { path: 'recent', label: 'Recent', kind: 'select', options: [['', recent.length || offline.length ? 'Choose...' : 'No other recent catalogs'], ...recent.map((p) => [p, short(p)] as [string, string]), ...offline.map((o) => [o.path, `${short(o.path)} (${o.drive} not connected)`] as [string, string])] },
          { path: 'path', label: 'Or a catalog', kind: 'folder', placeholder: example('catalog'), pick: { title: 'Open Catalog', lead: 'Choose the folder that holds the catalog (the .fldb file). Drives you plugged in are listed on the left.' } },
        ], { recent: '', path: '' }, 'Open');
        const path = String(v?.path || v?.recent || '');
        if (!path) return;
        try { await ctx.api.cmd('catalog.open', { path }); } catch (err) { ctx.fail(err); }
      },
    },
    {
      id: 'library.newCatalog', label: 'New Catalog...',
      run: async () => {
        const v = await askForm('New Catalog', 'Creates an empty catalog in its own folder and switches to it, on this computer or on an external drive. Your photos stay where they are; import them into the new catalog.', [
          { path: 'folder', label: 'Folder', kind: 'folder', placeholder: example('folder'), pick: { title: 'New Catalog', lead: 'Choose where the catalog\'s folder goes. Drives you plugged in are listed on the left.', write: true } },
          { path: 'name', label: 'Name', kind: 'text' },
        ], { folder: '', name: 'formlit Catalog' }, 'Create');
        if (!v?.folder) return;
        try { await ctx.api.cmd('catalog.create', { folder: v.folder, name: v.name }); } catch (err) { ctx.fail(err); }
      },
    },
    {
      id: 'library.exportCatalog', label: 'Export as Catalog...', enabled: () => library.targets().length > 0,
      run: async () => {
        const ids = library.targets();
        const v = await askForm('Export as Catalog', `Writes a new catalog with ${ids.length} ${ids.length === 1 ? 'photo' : 'photos'}, their settings, keywords, collections, history and masks. Virtual copies bring their masters.`, [
          { path: 'folder', label: 'Folder', kind: 'folder', placeholder: example('folder'), pick: { title: 'Export as Catalog', lead: 'Choose where the new catalog\'s folder goes.', write: true } },
          { path: 'name', label: 'Name', kind: 'text' },
          { path: 'negatives', label: 'Export negative files', kind: 'check' },
          { path: 'smart', label: 'Build / include intelligent previews', kind: 'check' },
          { path: 'previews', label: 'Include available previews', kind: 'check' },
        ], { folder: '', name: 'Exported Catalog', negatives: false, smart: false, previews: true }, 'Export Catalog');
        if (!v?.folder) return;
        try {
          const start = await ctx.api.cmd<{ task: number }>('catalog.exportAs', { ids, folder: v.folder, name: v.name, negatives: !!v.negatives, smart: !!v.smart, previews: !!v.previews });
          const r = await whenDone(start.task);
          toast(`Exported ${String(r.photos)} photos to ${String(r.path)}`);
        } catch (err) { ctx.fail(err, 'Export as Catalog'); }
      },
    },
    {
      id: 'library.importCatalog', label: 'Import from Another Catalog...',
      run: async () => {
        const v = await askForm('Import from Another Catalog', 'Adds the photos of another formlit catalog, with their settings, keywords, collections, history and masks. Photos already here can take the other catalog\'s settings.', [
          { path: 'path', label: 'Catalog', kind: 'folder', placeholder: example('catalog'), pick: { title: 'Import from Another Catalog', lead: 'Choose the folder that holds the other catalog (the .fldb file).' } },
          { path: 'mode', label: 'File handling', kind: 'select', options: [['add', 'Add photos to the catalog without moving'], ['copy', 'Copy photos to a new location and import']] },
          { path: 'destination', label: 'Copy to', kind: 'folder', placeholder: example('folder'), show: (g) => g('mode') === 'copy', pick: { title: 'Copy Photos To', lead: 'Choose where the photos are copied.', write: true } },
          { path: 'replace', label: 'Replace metadata and develop settings of photos already here', kind: 'check' },
        ], { path: '', mode: 'add', destination: '', replace: true }, 'Import');
        if (!v?.path) return;
        try {
          const start = await ctx.api.cmd<{ task: number }>('catalog.importFrom', { path: v.path, mode: v.mode, destination: v.destination, replace: !!v.replace });
          const r = await whenDone(start.task);
          toast(`Imported ${(r.added as number[]).length} new and updated ${(r.updated as number[]).length} photos`);
        } catch (err) { ctx.fail(err, 'Import from Catalog'); }
      },
    },
    {
      id: 'library.buildPreviews', label: 'Build Standard-Sized Previews',
      run: async () => {
        const ids = library.selected().length ? library.selected() : library.ids.slice();
        try {
          const r = await ctx.api.cmd<{ task: number }>('library.buildPreviews', { ids, size: 'standard' });
          await whenDone(r.task);
          toast(`Built previews for ${ids.length} ${ids.length === 1 ? 'photo' : 'photos'}`);
        } catch (err) { ctx.fail(err); }
      },
    },
    {
      id: 'library.buildSmartPreviews', label: 'Build Intelligent Previews',
      run: async () => {
        const ids = library.selected().length ? library.selected() : library.ids.slice();
        try {
          const r = await ctx.api.cmd<{ task: number }>('library.buildSmartPreviews', { ids });
          const done = await whenDone(r.task);
          toast(`Built ${String(done.built ?? 0)} intelligent previews: these photos stay editable when their originals are offline`);
        } catch (err) { ctx.fail(err); }
      },
    },
    {
      id: 'library.discardSmartPreviews', label: 'Discard Intelligent Previews',
      run: () => void ctx.api.cmd('library.discardSmartPreviews', { ids: library.targets() }).then(() => toast('Discarded intelligent previews'), (err) => ctx.fail(err)),
      enabled: () => library.targets().length > 0,
    },
    {
      id: 'library.findMissing', label: 'Find Missing Photos',
      run: async () => {
        try {
          const r = await ctx.api.cmd<{ missing: number[] | number }>('library.findMissing');
          const n = Array.isArray(r.missing) ? r.missing.length : Number(r.missing ?? 0);
          if (n) { library.setSource({ kind: 'missing', label: 'Missing Photographs' }); toast(`${n} ${n === 1 ? 'photo is' : 'photos are'} missing. Right-click a folder to synchronize, or relink from the Library.`); }
          else toast('No photos are missing');
        } catch (err) { ctx.fail(err); }
      },
    },
    {
      id: 'library.autoImportSettings', label: 'Auto Import Settings...',
      run: async () => {
        let s: AutoImport;
        let presets: Array<{ id: string; name: string; group: string }> = [];
        try {
          [s, presets] = await Promise.all([ctx.api.cmd<AutoImport>('autoImport.get'), ctx.api.cmd<{ presets: typeof presets }>('preset.list').then((r) => r.presets)]);
        } catch (err) { ctx.fail(err); return; }
        const v = await askForm('Auto Import', 'Watches a folder and imports what lands in it, moving the files to the destination. Point tethering software (or a card reader script) at the watched folder for tethered capture.', [
          { path: 'enabled', label: 'Enable', kind: 'check' },
          { path: 'watch', label: 'Watched folder', kind: 'text', placeholder: '/Users/you/Pictures/Tether' },
          { path: 'destination', label: 'Destination', kind: 'text', placeholder: '/Users/you/Pictures/Imported' },
          { path: 'folderTemplate', label: 'Subfolders', kind: 'text', placeholder: '{date:%Y}/{date:%Y-%m-%d}' },
          { path: 'renameTemplate', label: 'Rename to', kind: 'text', placeholder: '{custom}-{seq:4} (leave empty to keep names)' },
          { path: 'keywords', label: 'Keywords', kind: 'text', placeholder: 'Studio, Client|Acme' },
          { path: 'preset', label: 'Develop preset', kind: 'select', options: [['', 'None'], ...presets.map((p) => [p.id, `${p.group}: ${p.name}`] as [string, string])] },
        ], { ...s, keywords: (s.keywords ?? []).join(', ') }, 'Save');
        if (!v) return;
        try {
          const r = await ctx.api.cmd<AutoImport & { running: boolean }>('autoImport.set', { ...v, keywords: String(v.keywords ?? '').split(',').map((k) => k.trim()).filter(Boolean) });
          autoOn = r.running;
          toast(r.running ? `Watching ${r.watch}` : 'Auto Import is off');
        } catch (err) { ctx.fail(err); }
      },
    },
    {
      id: 'library.autoImport', label: 'Enable Auto Import', checked: () => autoOn,
      run: async () => {
        try {
          const r = await ctx.api.cmd<AutoImport & { running: boolean }>('autoImport.set', { enabled: !autoOn });
          autoOn = r.running;
          toast(autoOn ? `Watching ${r.watch}` : 'Auto Import is off');
        } catch (err) { ctx.fail(err); }
      },
    },
    { id: 'view.secondWindow', label: 'Second Window', keys: ['F11'], run: () => void openSecondWindow() },
    { id: 'view.second.grid', label: 'Second Window: Grid', keys: ['Shift+G'], run: () => void openSecondWindow('grid') },
    { id: 'view.second.loupe', label: 'Second Window: Loupe', run: () => void openSecondWindow('loupe') },
    { id: 'view.second.compare', label: 'Second Window: Compare', keys: ['Shift+C'], run: () => void openSecondWindow('compare') },
    { id: 'view.second.survey', label: 'Second Window: Survey', keys: ['Shift+N'], run: () => void openSecondWindow('survey') },
    { id: 'view.second.slideshow', label: 'Second Window: Slideshow', run: () => void openSecondWindow('slideshow') },
    { id: 'app.shortcuts', label: 'Keyboard Shortcuts', keys: ['Mod+/'], run: () => { shortcuts ??= new ShortcutsDialog(ctx); shortcuts.show(); } },
    { id: 'app.agents', label: 'AI Agents...', run: () => openPreferences(ctx, 'agents') },
  );
}
