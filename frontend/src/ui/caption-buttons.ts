import { el, q, setHidden, setTitle } from './dom';
import { icon } from './icons';

/** Contract C4 on Windows and Linux: the window is built without the system frame (src-tauri/src/titlebar.rs) and formlit's
 *  title bar carries Minimise, Maximise or Restore and Close at its right end, drags the window from its empty parts,
 *  maximises on a double click and has resize edges on every side. The boot script in index.html sets `data-chrome`
 *  before the first paint ("own", "desktop", "mac", "android" or "browser"); these controls show only for "own". */
type Win = ReturnType<typeof import('@tauri-apps/api/window').getCurrentWindow>;
type Invoke = (cmd: string, args?: Record<string, unknown>) => Promise<unknown>;
export interface TitlebarState { own: boolean; desktop: boolean; setting: boolean }

const root = document.documentElement;
export const chrome = (): string => root.dataset.chrome ?? 'browser';

function invoke(): Invoke | null {
  const internals = (window as unknown as { __TAURI_INTERNALS__?: { invoke?: Invoke } }).__TAURI_INTERNALS__;
  return typeof internals?.invoke === 'function' ? internals.invoke : null;
}

export async function titlebarState(): Promise<TitlebarState | null> {
  const call = invoke();
  if (!call) return null;
  try { return (await call('titlebar_get')) as TitlebarState; } catch { return null; }
}

/** Linux: Use the Desktop's Titlebar, kept for the next start and applied to this window now. */
export async function setDesktopTitlebar(on: boolean): Promise<TitlebarState | null> {
  const call = invoke();
  if (!call) return null;
  const state = (await call('titlebar_set', { desktop: on })) as TitlebarState;
  const next = state.desktop ? 'desktop' : 'own';
  if (root.dataset.chrome !== next) root.dataset.chrome = next;
  return state;
}

export class CaptionButtons {
  private readonly box = el('<div class="fl-caption" role="group" aria-label="Window"></div>');
  private readonly edges = el('<div class="fl-resize-edges" aria-hidden="true"></div>');
  private win: Promise<Win> | null = null;
  private maximized = false;

  constructor(private readonly header: HTMLElement) {
    this.box.innerHTML =
      `<button class="fl-caption-btn" type="button" data-cap="min" title="Minimise" aria-label="Minimise">${icon('capMin', 16)}</button>` +
      `<button class="fl-caption-btn" type="button" data-cap="max" title="Maximise" aria-label="Maximise">${icon('capMax', 16)}</button>` +
      `<button class="fl-caption-btn is-close" type="button" data-cap="close" title="Close" aria-label="Close">${icon('capClose', 16)}</button>`;
    header.append(this.box);
    for (const dir of ['North', 'South', 'East', 'West', 'NorthEast', 'NorthWest', 'SouthEast', 'SouthWest'] as const) {
      const edge = el(`<div class="fl-resize-edge is-${dir.toLowerCase()}"></div>`);
      edge.addEventListener('pointerdown', (e) => { if (e.button === 0 && !this.maximized && this.on()) { e.preventDefault(); void this.use((w) => w.startResizeDragging(dir)); } });
      this.edges.appendChild(edge);
    }
    document.body.appendChild(this.edges);
    this.box.addEventListener('click', (e) => {
      const b = e.target instanceof Element ? e.target.closest<HTMLElement>('[data-cap]') : null;
      if (b) void this.act(b.dataset.cap ?? '');
    });
    header.addEventListener('pointerdown', (e) => { if (this.on() && e.button === 0 && this.empty(e) && e.detail === 1) void this.use((w) => w.startDragging()); });
    header.addEventListener('dblclick', (e) => { if (this.on() && this.empty(e)) void this.act('max'); });
    window.addEventListener('resize', () => { if (this.on()) void this.look(); });
    if (this.on()) void this.look();
  }

  private on(): boolean { return chrome() === 'own'; }

  private empty(e: Event): boolean {
    const t = e.target;
    return t === this.header || (t instanceof HTMLElement && (t.classList.contains('cv-menubar') || t.classList.contains('fl-title-gap') || t.classList.contains('fl-modules')));
  }

  private async use<T>(run: (w: Win) => Promise<T>): Promise<T | undefined> {
    try {
      this.win ??= import('@tauri-apps/api/window').then((m) => m.getCurrentWindow());
      return await run(await this.win);
    } catch { return undefined; }
  }

  private async act(what: string): Promise<void> {
    if (what === 'min') await this.use((w) => w.minimize());
    else if (what === 'max') { await this.use((w) => w.toggleMaximize()); await this.look(); }
    else if (what === 'close') await this.use((w) => w.close());
  }

  /** The Maximise button shows Restore while the window is maximised; only its icon and labels change. */
  private async look(): Promise<void> {
    const now = !!(await this.use((w) => w.isMaximized()));
    if (now === this.maximized && this.box.dataset.shown) return;
    this.maximized = now;
    this.box.dataset.shown = '1';
    const b = q<HTMLElement>(this.box, '[data-cap="max"]');
    b.innerHTML = icon(now ? 'capRestore' : 'capMax', 16);
    setTitle(b, now ? 'Restore' : 'Maximise');
    b.setAttribute('aria-label', now ? 'Restore' : 'Maximise');
    setHidden(this.edges, now);
  }
}
