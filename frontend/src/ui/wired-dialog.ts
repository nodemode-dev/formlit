import { Dialog } from './dialogs';
import { el, q, setClass, setHidden, setText, setTitle } from './dom';
import { icon } from './icons';

interface Section { sec: HTMLElement; head: HTMLButtonElement; body: HTMLElement; tab: HTMLButtonElement }

const RAIL_KEY = 'formlit_prefs_rail';
const SPOT_KEY = 'formlit_prefs_spot';
const BEND = 10;
const SPY_MUTE = 700;
const REACH = 48;
const HEAD_H = 44;
const FOCUSABLE = 'button, input, select, textarea, a[href], [tabindex="0"]';

const setAttr = (n: Element, name: string, value: string): void => { if (n.getAttribute(name) !== value) n.setAttribute(name, value); };
const kept = (key: string): string | null => { try { return localStorage.getItem(key); } catch { return null; } };
const keep = (key: string, value: string): void => { try { localStorage.setItem(key, value); } catch { return; } };

export class WiredDialog extends Dialog {
  private readonly frame: HTMLElement;
  private readonly head: HTMLElement;
  private readonly pages: HTMLElement;
  private readonly rail = el('<div class="fl-wired-rail"><nav class="fl-wired-nav" role="tablist" aria-orientation="vertical" aria-label="Preference sections"></nav></div>');
  private readonly nav = q(this.rail, '.fl-wired-nav');
  private readonly foldBtn = el<HTMLButtonElement>(`<button class="fl-wired-fold" type="button">${icon('collapseRail', 16)}</button>`);
  private readonly wire = el('<svg class="fl-wired-wire" aria-hidden="true"><path class="fl-wired-shade"></path><path class="fl-wired-line"></path></svg>');
  private readonly port = el('<span class="fl-wired-port" aria-hidden="true"></span>');
  private readonly find = el('<label class="fl-wired-find"><input class="cv-input" type="search" spellcheck="false" autocomplete="off" placeholder="Search preferences" aria-label="Search preferences"></label>');
  private readonly findBox = q<HTMLInputElement>(this.find, 'input');
  private readonly none = el('<p class="fl-wired-none" hidden>No preference matches.</p>');
  private readonly sections = new Map<string, Section>();
  private current = '';
  private wireD = '';
  private portY = NaN;
  private wireRaf = 0;
  private spyRaf = 0;
  private spyMuted = 0;
  private offset = { x: 0, y: 0 };
  private spot = { x: 0, y: 0 };

  constructor(title: string, headIcon: string) {
    super(title, 760);
    this.frame = q(this.scrim, '.cv-dialog');
    this.head = q(this.scrim, '.cv-dialog-head');
    this.pages = this.body;
    this.frame.classList.add('fl-wired');
    this.pages.classList.add('fl-wired-pages');
    this.head.prepend(el(`<span class="fl-wired-headicon">${icon(headIcon, 16)}</span>`));
    q(this.head, '[data-close]').before(this.find);
    this.rail.append(this.foldBtn);
    this.frame.append(this.none, this.rail, this.wire, this.port);
    this.paintRail(kept(RAIL_KEY) === '1');
    this.foldBtn.addEventListener('click', () => {
      const on = !this.frame.classList.contains('is-rail-collapsed');
      keep(RAIL_KEY, on ? '1' : '0');
      this.paintRail(on);
    });
    this.nav.addEventListener('click', (e) => {
      const id = (e.target as HTMLElement).closest<HTMLElement>('[data-section]')?.dataset.section;
      if (id) this.goTo(id, true);
    });
    this.nav.addEventListener('keydown', (e) => this.railKey(e));
    this.scrim.addEventListener('keydown', (e) => this.frameKey(e), true);
    this.findBox.addEventListener('input', () => this.search());
    this.pages.addEventListener('scroll', () => this.queueSpy(), { passive: true });
    new ResizeObserver(() => this.queueWire()).observe(this.frame);
    window.addEventListener('resize', () => { if (this.isOpen) { this.moveTo(this.offset.x, this.offset.y); this.queueWire(); } });
    this.bindMove();
  }

  protected section(id: string, label: string, iconName: string): void {
    const sec = el(`<section class="fl-wired-sec" role="tabpanel" data-section="${id}"><button class="fl-wired-sechead" type="button" aria-expanded="true"><span class="fl-wired-secicon">${icon(iconName, 16)}</span><span class="fl-wired-seclabel"></span><span class="fl-wired-chev">${icon('chevronDown', 14)}</span></button><div class="fl-wired-secbody"></div></section>`);
    const tab = el<HTMLButtonElement>(`<button class="fl-wired-tab" type="button" role="tab" data-section="${id}" aria-selected="false" tabindex="-1"><span class="fl-wired-tabicon">${icon(iconName, 18)}</span><span class="fl-wired-tablabel"></span></button>`);
    const head = q<HTMLButtonElement>(sec, '.fl-wired-sechead');
    setText(q(sec, '.fl-wired-seclabel'), label);
    setText(q(tab, '.fl-wired-tablabel'), label);
    setTitle(tab, label);
    sec.setAttribute('aria-label', label);
    head.addEventListener('click', () => this.fold(id));
    this.pages.appendChild(sec);
    this.nav.appendChild(tab);
    this.body = q(sec, '.fl-wired-secbody');
    this.sections.set(id, { sec, head, body: this.body, tab });
    if (!this.current) this.mark(id);
  }

  protected openAt(section?: string): void {
    if (!this.isOpen) {
      this.clearSearch();
      this.open(this.sections.get(this.current)?.tab);
      this.offset = { x: 0, y: 0 };
      this.frame.style.translate = '';
      this.moveTo(this.spot.x, this.spot.y);
      for (const b of Array.from(document.querySelectorAll('[data-prefs-open]'))) setAttr(b, 'aria-expanded', 'true');
    }
    if (section) this.goTo(section, false);
    this.queueWire();
  }

  override close(): void {
    super.close();
    for (const b of Array.from(document.querySelectorAll('[data-prefs-open]'))) setAttr(b, 'aria-expanded', 'false');
  }

  private paintRail(collapsed: boolean): void {
    setClass(this.frame, 'is-rail-collapsed', collapsed);
    const name = collapsed ? 'Expand tabs' : 'Collapse tabs';
    setTitle(this.foldBtn, name);
    setAttr(this.foldBtn, 'aria-label', name);
    setAttr(this.foldBtn, 'aria-expanded', String(!collapsed));
    this.queueWire();
  }

  private frameKey(e: KeyboardEvent): void {
    const mod = e.metaKey || e.ctrlKey;
    if (mod && !e.altKey && !e.shiftKey && e.key.toLowerCase() === 'f') { e.preventDefault(); e.stopPropagation(); this.findBox.focus(); this.findBox.select(); return; }
    if (mod && e.key === ',') { e.preventDefault(); e.stopPropagation(); this.close(); return; }
    if (e.key === 'Escape' && this.findBox.value) { e.preventDefault(); e.stopPropagation(); this.clearSearch(); return; }
    if (e.key !== 'Tab') return;
    const items = Array.from(this.frame.querySelectorAll<HTMLElement>(FOCUSABLE)).filter((n) => n.offsetParent !== null && n.tabIndex >= 0);
    const first = items[0], last = items[items.length - 1];
    if (!first) return;
    if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  }

  private railKey(e: KeyboardEvent): void {
    if (e.key !== 'ArrowDown' && e.key !== 'ArrowUp' && e.key !== 'Home' && e.key !== 'End') return;
    e.preventDefault();
    const tabs = (Array.from(this.nav.children) as HTMLElement[]).filter((b) => !b.hidden);
    if (!tabs.length) return;
    const at = tabs.findIndex((b) => b.dataset.section === this.current);
    const next = e.key === 'Home' ? tabs[0] : e.key === 'End' ? tabs[tabs.length - 1] : tabs[(at + (e.key === 'ArrowDown' ? 1 : tabs.length - 1)) % tabs.length];
    this.goTo(next.dataset.section as string, true);
    next.focus();
  }

  private mark(id: string): void {
    if (this.current === id && this.sections.get(id)?.tab.tabIndex === 0) return;
    this.current = id;
    for (const [sid, s] of this.sections) {
      const on = sid === id;
      setClass(s.sec, 'is-current', on);
      setClass(s.tab, 'is-active', on);
      setAttr(s.tab, 'aria-selected', String(on));
      setAttr(s.tab, 'tabindex', on ? '0' : '-1');
    }
    this.queueWire();
  }

  private goTo(id: string, smooth: boolean): void {
    const s = this.sections.get(id);
    if (!s) return;
    this.mark(id);
    if (s.sec.classList.contains('is-folded')) this.fold(id);
    const top = (s.sec.getBoundingClientRect().top - this.pages.getBoundingClientRect().top) / this.zoomOf() + this.pages.scrollTop - 12;
    this.spyMuted = performance.now() + SPY_MUTE;
    this.pages.scrollTo({ top, behavior: smooth && !matchMedia('(prefers-reduced-motion: reduce)').matches ? 'smooth' : 'auto' });
  }

  private fold(id: string): void {
    const s = this.sections.get(id);
    if (!s) return;
    const on = !s.sec.classList.contains('is-folded');
    setClass(s.sec, 'is-folded', on);
    setHidden(s.body, on);
    setAttr(s.head, 'aria-expanded', String(!on));
    this.queueWire();
    this.queueSpy();
  }

  private queueSpy(): void {
    if (this.spyRaf) return;
    this.spyRaf = requestAnimationFrame(() => {
      this.spyRaf = 0;
      const pages = this.pages;
      if (!pages.clientHeight || performance.now() < this.spyMuted) return;
      const list = (Array.from(pages.children) as HTMLElement[]).filter((n) => !n.hidden);
      const edge = pages.getBoundingClientRect().top + 24 * this.zoomOf();
      const atEnd = pages.scrollHeight > pages.clientHeight + 4 && pages.scrollTop + pages.clientHeight >= pages.scrollHeight - 2;
      let best = list[0];
      if (atEnd) best = list[list.length - 1];
      else for (const sec of list) if (sec.getBoundingClientRect().top <= edge) best = sec;
      if (best?.dataset.section) this.mark(best.dataset.section);
    });
  }

  private zoomOf(): number { return this.frame.offsetWidth ? this.frame.getBoundingClientRect().width / this.frame.offsetWidth : 1; }

  private queueWire(): void {
    if (this.wireRaf) return;
    this.wireRaf = requestAnimationFrame(() => { this.wireRaf = 0; this.drawWire(); });
  }

  private drawWire(): void {
    if (!this.isOpen) return;
    const F = this.frame.getBoundingClientRect(), tab = this.sections.get(this.current)?.tab;
    if (!F.width || !tab) return;
    if (tab.hidden) { this.paintWire(''); return; }
    const z = this.zoomOf(), N = this.nav.getBoundingClientRect();
    let T = tab.getBoundingClientRect();
    if (T.top < N.top || T.bottom > N.bottom) {
      this.nav.scrollTop += (T.top < N.top ? T.top - N.top : T.bottom - N.bottom) / z + (T.top < N.top ? -6 : 6);
      T = tab.getBoundingClientRect();
    }
    const R = this.rail.getBoundingClientRect(), H = this.head.getBoundingClientRect();
    const portY = Math.round((H.bottom - F.top) / z), sx = Math.round((T.right - F.left) / z), ty = Math.round((T.top - F.top + T.height / 2) / z);
    const rr = (R.right - F.left) / z, trunk = Math.round(rr - rr * 0.45), dy = portY - ty, dir = dy > 0 ? 1 : -1, r = BEND;
    this.paintWire(Math.abs(dy) < 2 * r
      ? `M ${sx} ${ty} H ${trunk} V ${portY} H -7`
      : `M ${sx} ${ty} H ${trunk - r} a ${r} ${r} 0 0 ${dir > 0 ? 1 : 0} ${r} ${dir * r} V ${portY - dir * r} a ${r} ${r} 0 0 ${dir > 0 ? 0 : 1} ${r} ${dir * r} H -7`);
    if (portY !== this.portY) { this.portY = portY; this.port.style.transform = `translateY(${portY}px)`; }
  }

  private paintWire(d: string): void {
    if (d === this.wireD) return;
    this.wireD = d;
    for (const p of Array.from(this.wire.children)) if (d) p.setAttribute('d', d); else p.removeAttribute('d');
  }

  private clearSearch(): void {
    if (!this.findBox.value) return;
    this.findBox.value = '';
    this.search();
  }

  private search(): void {
    const want = this.findBox.value.trim().toLowerCase();
    if (want && !this.nav.style.minHeight) this.nav.style.minHeight = `${Math.min(this.nav.offsetHeight, this.frame.offsetHeight - HEAD_H - 40)}px`;
    if (!want) this.nav.style.minHeight = '';
    let shown = '';
    for (const [id, s] of this.sections) {
      const whole = !want || (s.head.textContent ?? '').toLowerCase().includes(want);
      let any = whole;
      for (const row of Array.from(s.body.children)) {
        const hit = whole || (row.textContent ?? '').toLowerCase().includes(want);
        if (hit) any = true;
        if (row.hasAttribute('data-filtered') === hit) row.toggleAttribute('data-filtered', !hit);
      }
      setHidden(s.sec, !any);
      setHidden(s.tab, !any);
      if (any && !shown) shown = id;
    }
    setHidden(this.none, !!shown);
    if (shown && this.sections.get(this.current)?.tab.hidden) this.mark(shown);
    this.queueWire();
  }

  private bindMove(): void {
    try {
      const at = JSON.parse(kept(SPOT_KEY) ?? 'null') as { x?: unknown; y?: unknown } | null;
      if (at && Number.isFinite(at.x) && Number.isFinite(at.y)) this.spot = { x: Number(at.x), y: Number(at.y) };
    } catch { this.spot = { x: 0, y: 0 }; }
    this.head.addEventListener('pointerdown', (e) => {
      if (e.button !== 0 || (e.target instanceof Element && e.target.closest('button, input, label'))) return;
      const at = { ...this.offset }, sx = e.clientX, sy = e.clientY, z = this.zoomOf();
      this.head.setPointerCapture(e.pointerId);
      const move = (ev: PointerEvent): void => this.moveTo(at.x + (ev.clientX - sx) / z, at.y + (ev.clientY - sy) / z);
      const up = (): void => {
        this.head.removeEventListener('pointermove', move);
        this.head.removeEventListener('pointerup', up);
        this.head.removeEventListener('pointercancel', up);
        this.spot = { ...this.offset };
        keep(SPOT_KEY, JSON.stringify(this.spot));
      };
      this.head.addEventListener('pointermove', move);
      this.head.addEventListener('pointerup', up);
      this.head.addEventListener('pointercancel', up);
    });
  }

  private moveTo(x: number, y: number): void {
    const r = this.frame.getBoundingClientRect(), z = this.zoomOf(), was = this.offset;
    if (!r.width) return;
    const left = r.left / z - was.x, top = r.top / z - was.y, w = r.width / z;
    const nx = Math.min(Math.max(x, REACH - w - left), window.innerWidth / z - REACH - left);
    const ny = Math.min(Math.max(y, -top), window.innerHeight / z - HEAD_H - top);
    this.offset = { x: nx, y: ny };
    this.frame.style.translate = nx || ny ? `${nx}px ${ny}px` : '';
  }
}
