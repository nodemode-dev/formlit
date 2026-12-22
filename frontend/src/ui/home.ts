import type { Ctx } from '../app';
import { DEMOS } from '../demos';
import { locale } from '../i18n';
import { importDropped } from '../modules/library/importer';
import { catalog, type CollectionRow } from '../state/catalog';
import { library, type Photo } from '../state/library';
import { events } from '../io/events';
import { brandMark } from './brand';
import { el, escapeHtml, patchList, q, setClass, setHidden, setStyleVar, setText, setTitle } from './dom';
import { icon } from './icons';
import { loadInto, thumbUrl } from './thumbs';
import { toast } from './toast';

interface CatalogEntry { path: string; name: string; current: boolean }
interface HomeData { recent: Photo[]; recentCount: number; covers: Record<string, Photo>; catalogs: CatalogEntry[]; atStart: boolean; nav: number; navHidden: boolean }
type Page = 'start' | 'recent' | 'collections';

const NAV_MIN = 180, NAV_MAX = 420, NAV_DEFAULT = 232, NAV_COLLAPSE = 120;
const ROW = 5;
const WAIT_MS = 2500;
const FORMATS = ['CR3', 'NEF', 'ARW', 'RAF', 'RW2', 'DNG', 'HEIC', 'JPEG', 'TIFF', 'PNG', 'MOV', 'MP4'];
const KINDS: Record<string, string> = { collection: 'Collection', smart: 'Intelligent Collection', book: 'Book', slideshow: 'Slideshow', print: 'Print', web: 'Web Gallery' };

const pageRow = (page: Page, glyph: string, label: string, count: boolean): string =>
  `<button class="fl-home-row" type="button" data-page="${page}">${icon(glyph, 16)}<span>${label}</span>${count ? `<span class="fl-home-count" data-count="${page}">0</span>` : ''}</button>`;
const PAGES = `${pageRow('start', 'home', 'Start', false)}<button class="fl-home-row" type="button" data-do="library">${icon('modLibrary', 16)}<span>Library</span><span class="fl-home-count" data-count="library">0</span></button>${pageRow('recent', 'history', 'Recent', true)}${pageRow('collections', 'collection', 'Collections', true)}`;
const HANDLES = `<div class="fl-home-seam" role="separator" aria-orientation="vertical" aria-label="Resize the side panel" tabindex="0" aria-valuemin="${NAV_MIN}" aria-valuemax="${NAV_MAX}" aria-valuenow="${NAV_DEFAULT}" title="Drag to resize, double-click to reset"></div>
<button class="fl-home-tab fl-home-hide" type="button" title="Hide the side panel" aria-label="Hide the side panel">${icon('chevronLeft', 14)}</button>
<button class="fl-home-tab fl-home-show" type="button" title="Show the side panel" aria-label="Show the side panel">${icon('chevronRight', 14)}</button>`;
const blank = (glyph: string, name: string, line: string): string =>
  `<div class="fl-home-card is-empty"><span class="fl-home-pic">${icon(glyph, 26)}</span><span class="fl-home-name">${name}</span><span class="fl-home-line">${line}</span></div>`;

const HTML = `<section class="fl-home" aria-label="Home" hidden>
<nav class="fl-home-nav" aria-label="Home">
<div class="fl-home-brand">${brandMark(26)}<span class="fl-home-brand-text" translate="no"><b>formlit</b><span>by nodemode.ai</span></span></div>
${PAGES}
<div class="fl-home-sep"></div><div class="fl-home-head">Create</div>
<button class="fl-home-row" type="button" data-cmd="library.import">${icon('importLit', 16)}<span>Import Photos</span></button>
<button class="fl-home-row" type="button" data-cmd="workflow.newShoot">${icon('plus', 16)}<span>New Shoot</span></button>
<button class="fl-home-row" type="button" data-cmd="library.newCatalog">${icon('catalog', 16)}<span>New Catalog</span></button>
<div class="fl-home-sep"></div><div class="fl-home-head">Catalogs</div><div class="fl-home-catalogs"></div>
<div class="fl-home-sep"></div><div class="fl-home-head">Agents</div>
<button class="fl-home-row fl-home-agents" type="button" data-cmd="app.agents">${icon('agent', 16)}<span translate="no">Claude Code, Codex, Cursor, Antigravity, Grok Build</span></button>
<div class="fl-home-foot">
<button class="fl-home-row" type="button" data-do="local" title="Your photos and catalogs stay on this computer.">${icon('localOnly', 16)}<span>Local only</span></button>
<button class="fl-home-row" type="button" data-cmd="app.preferences" data-prefs-open aria-haspopup="dialog" aria-expanded="false">${icon('settings', 16)}<span>Preferences</span></button>
</div>
</nav>
${HANDLES}
<div class="fl-home-main">
<div class="fl-home-back"><button class="cv-btn" type="button" data-do="back">${icon('chevronLeft', 14)}<span></span></button></div>
<div class="fl-home-narrow">${PAGES}</div>
<div class="fl-home-page" data-view="start">
<header class="fl-home-top"><div><h1></h1><p>Import, sort and develop your photos on this computer.</p></div>
<div class="fl-home-top-tools"><button class="cv-btn" type="button" data-cmd="library.openCatalog">Open Catalog...</button><button class="cv-btn" type="button" data-cmd="library.newCatalog">New Catalog...</button></div></header>
<section class="fl-home-hero">
<span class="fl-home-hero-icon">${icon('image', 26)}</span>
<div class="fl-home-hero-text"><h2>Start from your photos</h2><p>Drop photos anywhere on this page, or choose a folder, a card or a camera. formlit reads raw files from every major camera and never changes your originals.</p>
<div class="fl-home-formats" translate="no">${FORMATS.map((f) => `<span>${f}</span>`).join('')}</div></div>
<div class="fl-home-hero-tools"><button class="cv-btn fl-btn-cta" type="button" data-cmd="library.import">${icon('importLit', 16)}<span>Import Photos</span></button><button class="cv-btn" type="button" data-do="library">${icon('modLibrary', 16)}<span>Open the Library</span></button><button class="cv-btn is-quiet" type="button" data-cmd="app.agents">${icon('agent', 16)}<span>Use your agent</span></button></div>
</section>
<section class="fl-home-part"><div class="fl-home-part-head"><h2>Recent photos</h2><button class="cv-btn" type="button" data-page="recent">See all</button></div>
<div class="fl-home-cards fl-home-one-row" data-list="row"></div><div class="fl-home-cards" data-none="row" hidden>${blank('image', 'No photos yet', 'Photos you import appear here.')}</div></section>
<section class="fl-home-part"><div class="fl-home-part-head"><h2>Demos</h2><span>Each demo opens as a new demo catalog with sample photos. Your own catalog is not changed.</span></div>
<div class="fl-home-cards">${DEMOS.map((d) => `<button class="fl-home-card is-demo" type="button" data-cmd="demo.${d.id}"><span class="fl-home-pic"><img class="is-loaded" src="${d.cover}" alt="" decoding="async" draggable="false"></span><span class="fl-home-name">${escapeHtml(d.title)}</span><span class="fl-home-line">${escapeHtml(d.line)}</span></button>`).join('')}</div></section>
</div>
<div class="fl-home-page" data-view="recent" hidden>
<header class="fl-home-top"><div><h1>Recent photos</h1><p>The newest imports in this catalog.</p></div><div class="fl-home-top-tools"><button class="cv-btn" type="button" data-do="recent">Show in Library</button></div></header>
<div class="fl-home-cards" data-list="recent"></div><div class="fl-home-cards" data-none="recent" hidden>${blank('image', 'No photos yet', 'Photos you import appear here.')}</div>
</div>
<div class="fl-home-page" data-view="collections" hidden>
<header class="fl-home-top"><div><h1>Collections</h1><p>Open one to see its photos in the Library.</p></div></header>
<div class="fl-home-cards" data-list="collections"></div><div class="fl-home-cards" data-none="collections" hidden>${blank('collection', 'No collections yet', 'Collections you make in the Library appear here.')}</div>
</div>
</div>
</section>`;

export class Home {
  readonly root = el(HTML);
  atStart = true;
  private data: HomeData = { recent: [], recentCount: 0, covers: {}, catalogs: [], atStart: true, nav: NAV_DEFAULT, navHidden: false };
  private page: Page = 'start';
  private width = NAV_DEFAULT;
  private loaded = false;
  private timer = 0;
  private seq = 0;

  constructor(private readonly ctx: Ctx, private readonly back: () => void) {
    ctx.shell.filmstrip.after(this.root);
    this.root.addEventListener('click', (e) => this.click(e));
    this.sidePanel();
    this.dropping();
    catalog.listen(() => { if (this.shown) this.paintCatalog(); });
    for (const t of ['photos.added', 'photos.removed', 'photos.changed', 'list.changed', 'resync']) events.on(t, () => this.soon());
    library.listen('render', (id, size) => { if (size === 't') this.soon(id); });
    this.greet();
  }

  get shown(): boolean { return !this.root.hidden; }

  show(from: string): void {
    this.greet();
    setText(q(this.root, '.fl-home-back span:last-child'), `Back to ${from}`);
    this.open('start');
    this.paintCatalog();
    setHidden(this.root, false);
    if (this.loaded) void this.load();
  }

  hide(): void { setHidden(this.root, true); }

  async load(): Promise<void> {
    const seq = ++this.seq;
    const first = !this.loaded;
    const asked = this.ctx.api.cmd<HomeData>('home.start').then((d) => d, () => null);
    const got = await (first ? Promise.race([asked, new Promise<null>((done) => { window.setTimeout(() => done(null), WAIT_MS); })]) : asked);
    this.loaded = true;
    if (seq !== this.seq) return;
    if (!got) { if (first) void asked.then((d) => { if (d && seq === this.seq) this.take(d); }); return; }
    if (first) {
      this.atStart = got.atStart;
      this.setWidth(got.nav);
      setClass(this.root, 'is-nav-hidden', got.navHidden);
    }
    this.take(got);
  }

  private take(d: HomeData): void {
    this.data = d;
    this.photos('row', d.recent.slice(0, ROW));
    if (this.page === 'recent') this.photos('recent', d.recent);
    this.count('recent', d.recentCount);
    this.catalogs(d.catalogs);
    this.paintCatalog();
  }

  private soon(id?: number): void {
    if (!this.shown || !this.loaded || (id !== undefined && !this.root.querySelector(`[data-photo="${id}"]`))) return;
    window.clearTimeout(this.timer);
    this.timer = window.setTimeout(() => { if (this.shown) void this.load(); }, 250);
  }

  private greet(): void {
    const h = new Date().getHours();
    setText(q(this.root, '[data-view="start"] h1'), h < 12 ? 'Good morning' : h < 18 ? 'Good afternoon' : 'Good evening');
  }

  private open(page: Page): void {
    this.page = page;
    if (page === 'recent') this.photos('recent', this.data.recent);
    if (page === 'collections') this.paintCatalog();
    for (const n of Array.from(this.root.querySelectorAll<HTMLElement>('.fl-home-page'))) setHidden(n, n.dataset.view !== page);
    for (const b of Array.from(this.root.querySelectorAll<HTMLElement>('.fl-home-row[data-page]'))) {
      setClass(b, 'is-active', b.dataset.page === page);
      if (b.dataset.page === page) b.setAttribute('aria-current', 'page'); else b.removeAttribute('aria-current');
    }
    q(this.root, '.fl-home-main').scrollTop = 0;
  }

  private count(name: string, n: number): void {
    const text = n.toLocaleString(locale());
    for (const b of Array.from(this.root.querySelectorAll<HTMLElement>(`[data-count="${name}"]`))) setText(b, text);
  }

  private card(attr: string): HTMLElement {
    return el(`<button class="fl-home-card" type="button" ${attr}><span class="fl-home-pic"><img alt="" decoding="async" draggable="false"></span><span class="fl-home-name" translate="no"></span><span class="fl-home-line"></span></button>`);
  }

  private photos(list: string, items: Photo[]): void {
    const host = q(this.root, `[data-list="${list}"]`);
    patchList(host, items, {
      key: (p) => String(p.id),
      create: (p) => { const n = this.card(`data-photo="${p.id}"`); this.photo(n, p); return n; },
      update: (n, p) => this.photo(n, p),
    });
    setHidden(host, !items.length);
    setHidden(q(this.root, `[data-none="${list}"]`), items.length > 0);
  }

  private photo(n: HTMLElement, p: Photo): void {
    void loadInto(q<HTMLImageElement>(n, 'img'), thumbUrl(p));
    setText(q(n, '.fl-home-name'), p.file);
    const taken = p.t ? new Date(p.t) : null;
    setText(q(n, '.fl-home-line'), taken && !Number.isNaN(taken.getTime()) ? taken.toLocaleDateString(locale(), { year: 'numeric', month: 'short', day: 'numeric' }) : p.fmt.toUpperCase());
    setTitle(n, p.file);
  }

  private catalogs(items: CatalogEntry[]): void {
    patchList(q(this.root, '.fl-home-catalogs'), items, {
      key: (c) => c.path,
      create: (c) => {
        const n = el(`<button class="fl-home-row" type="button" data-catalog>${icon('catalog', 16)}<span translate="no"></span></button>`);
        n.dataset.catalog = c.path;
        setText(q(n, 'span[translate]'), c.name);
        setTitle(n, c.path);
        if (c.current) n.setAttribute('aria-current', 'true');
        return n;
      },
      update: (n, c) => { if (c.current) n.setAttribute('aria-current', 'true'); else n.removeAttribute('aria-current'); },
    });
  }

  private paintCatalog(): void {
    const rows = catalog.tree.collections.filter((c) => c.kind in KINDS);
    this.count('library', catalog.tree.catalog.total);
    this.count('collections', rows.length);
    if (this.page !== 'collections') return;
    const host = q(this.root, '[data-list="collections"]');
    patchList(host, rows, {
      key: (c) => String(c.id),
      create: (c) => { const n = this.card(`data-collection="${c.id}"`); this.collection(n, c); return n; },
      update: (n, c) => this.collection(n, c),
    });
    setHidden(host, !rows.length);
    setHidden(q(this.root, '[data-none="collections"]'), rows.length > 0);
  }

  private collection(n: HTMLElement, c: CollectionRow): void {
    const cover = this.data.covers[c.id];
    if (cover) void loadInto(q<HTMLImageElement>(n, 'img'), thumbUrl(cover));
    setText(q(n, '.fl-home-name'), c.name);
    setText(q(n, '.fl-home-line'), `${KINDS[c.kind]} · ${c.count === 1 ? '1 photo' : `${c.count} photos`}`);
    setTitle(n, c.name);
  }

  private click(e: MouseEvent): void {
    const n = (e.target as HTMLElement).closest<HTMLElement>('[data-page], [data-do], [data-photo], [data-collection], [data-catalog]');
    if (!n) return;
    const { page, photo, collection, catalog: path } = n.dataset;
    if (page) this.open(page as Page);
    else if (photo) this.openPhoto(Number(photo));
    else if (collection) {
      const c = catalog.tree.collections.find((x) => x.id === Number(collection));
      if (c) this.browse(() => library.setSource({ kind: 'collection', id: c.id, label: c.name }));
    } else if (path) {
      if (n.getAttribute('aria-current')) this.ctx.toModule('library');
      else void this.ctx.api.cmd('catalog.open', { path }).catch((err) => this.ctx.fail(err));
    } else if (n.dataset.do === 'back') this.back();
    else if (n.dataset.do === 'library') this.ctx.toModule('library');
    else if (n.dataset.do === 'recent') this.browse(() => this.recentSource());
    else if (n.dataset.do === 'local') toast('Your photos and catalogs stay on this computer.');
  }

  private browse(set: () => void): void {
    set();
    this.ctx.run('view.grid');
  }

  private recentSource(): void {
    library.setSource({ kind: 'recent', label: 'Recent' });
    if (library.hasFilter()) library.setFilter({}, true);
  }

  private openPhoto(id: number): void {
    const p = this.data.recent.find((x) => x.id === id);
    if (!p) return;
    this.recentSource();
    library.photos.set(id, p);
    library.setActive(id);
    this.ctx.run('view.loupe');
  }

  private dropping(): void {
    const hero = q(this.root, '.fl-home-hero');
    const files = (e: DragEvent): boolean => !!e.dataTransfer?.types.includes('Files');
    this.root.addEventListener('dragover', (e) => { if (files(e)) { e.preventDefault(); setClass(hero, 'is-drop', true); } });
    this.root.addEventListener('dragleave', (e) => { if (!this.root.contains(e.relatedTarget as Node)) setClass(hero, 'is-drop', false); });
    this.root.addEventListener('drop', (e) => {
      setClass(hero, 'is-drop', false);
      if (!e.dataTransfer?.files.length) return;
      e.preventDefault();
      void importDropped(this.ctx, e.dataTransfer.files);
    });
  }

  private setWidth(w: number): void {
    this.width = Math.round(Math.max(NAV_MIN, Math.min(NAV_MAX, w)));
    setStyleVar(this.root, '--fl-home-nav-w', `${this.width}px`);
    const bar = q(this.root, '.fl-home-seam');
    if (bar.getAttribute('aria-valuenow') !== String(this.width)) bar.setAttribute('aria-valuenow', String(this.width));
  }

  private save(): void {
    void this.ctx.api.cmd('prefs.set', { values: { homeNav: this.width, homeNavHidden: this.root.classList.contains('is-nav-hidden') } }).catch((err) => this.ctx.fail(err));
  }

  private sidePanel(): void {
    const bar = q(this.root, '.fl-home-seam'), hideTab = q(this.root, '.fl-home-hide'), showTab = q(this.root, '.fl-home-show');
    const fold = (on: boolean): void => { setClass(this.root, 'is-nav-hidden', on); this.save(); };
    hideTab.addEventListener('click', () => { fold(true); showTab.focus({ preventScroll: true }); });
    showTab.addEventListener('click', () => { fold(false); hideTab.focus({ preventScroll: true }); });
    bar.addEventListener('pointerdown', (e) => {
      if (e.button !== 0) return;
      e.preventDefault();
      bar.setPointerCapture(e.pointerId);
      const x0 = e.clientX, from = this.width;
      setClass(bar, 'is-dragging', true);
      const end = (): void => {
        setClass(bar, 'is-dragging', false);
        bar.removeEventListener('pointermove', move);
        bar.removeEventListener('pointerup', done);
        bar.removeEventListener('pointercancel', done);
      };
      const done = (): void => { end(); this.save(); };
      const move = (ev: PointerEvent): void => {
        const raw = from + ev.clientX - x0;
        if (raw < NAV_COLLAPSE) { this.setWidth(from); end(); fold(true); return; }
        this.setWidth(raw);
      };
      bar.addEventListener('pointermove', move);
      bar.addEventListener('pointerup', done);
      bar.addEventListener('pointercancel', done);
    });
    bar.addEventListener('dblclick', () => { this.setWidth(NAV_DEFAULT); this.save(); });
    bar.addEventListener('keydown', (e) => {
      const step = e.shiftKey ? 32 : 8;
      const to = e.key === 'ArrowRight' ? this.width + step : e.key === 'ArrowLeft' ? this.width - step : e.key === 'Home' ? NAV_MIN : e.key === 'End' ? NAV_MAX : e.key === 'Enter' ? NAV_DEFAULT : NaN;
      if (Number.isNaN(to)) return;
      e.preventDefault();
      e.stopPropagation();
      this.setWidth(to);
      this.save();
    });
  }
}
