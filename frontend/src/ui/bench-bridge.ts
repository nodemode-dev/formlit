import type { Ctx } from '../app';
import { api } from '../io/api';
import { VERSION } from '../version';
import { BENCH_TARGETS, benchTargetFor, type BenchTarget } from './bench-targets';
import { el, q, setClass, setHidden, setText } from './dom';
import { PANELS } from './panel';

export type BenchVia = 'window' | 'palette' | 'shortcut' | 'menu' | 'agent';

interface Request { formbench?: unknown; id?: unknown; method?: unknown; params?: unknown; nonce?: unknown }

class BenchError extends Error {
  constructor(readonly code: number, message: string) { super(message); }
}

const PARAM = 'formbench';
const NONCE = /^[0-9a-fA-F]{32}$/;
const LOOPBACK = /^http:\/\/(127\.0\.0\.1|localhost):\d{1,5}$/;
const TAURI = new Set(['tauri://localhost', 'http://tauri.localhost', 'https://tauri.localhost']);
const AFTER_MS = 1500;
const PAD = 3;
const QUIET = new Set(['develop.info', 'preset.list', 'template.list', 'tether.state', 'library.query', 'photo.get', 'assistant.ask', 'assistant.answer', 'assistant.end', 'library.checkFiles']);

let nonce = '';
let parentOrigin = '';
let ctx: Ctx | null = null;
let suppress = false;
let listening = false;
let last: { via: BenchVia; at: number; held: boolean; node: Element | null; ran: string } | null = null;
const waiting: Array<(c: Ctx) => void> = [];
let layer: HTMLElement | null = null;
let tag: HTMLElement | null = null;
let active: { target: BenchTarget } | null = null;
let frame = 0;
let placed = '';

const allowed = (origin: string): boolean => LOOPBACK.test(origin) || TAURI.has(origin);

export function captureBench(): void {
  if (window.parent !== window) window.addEventListener('hashchange', () => { if (take()) { parentOrigin = ''; last = null; stop(); } });
  take();
}

function take(): boolean {
  const hash = location.hash.replace(/^#/, '');
  const parts = hash ? hash.split('&') : [];
  const mine = parts.find((p) => p.startsWith(`${PARAM}=`));
  if (mine === undefined) return false;
  const rest = parts.filter((p) => !p.startsWith(`${PARAM}=`));
  history.replaceState(history.state, '', location.pathname + location.search + (rest.length ? `#${rest.join('&')}` : ''));
  let value = '';
  try { value = decodeURIComponent(mine.slice(PARAM.length + 1)); } catch { return false; }
  if (!NONCE.test(value) || window.parent === window || new URLSearchParams(location.search).has('second')) return false;
  nonce = value;
  listen();
  return true;
}

function listen(): void {
  if (listening) return;
  listening = true;
  window.addEventListener('message', onMessage);
  const press = (e: Event): void => { if (e.isTrusted) last = { via: 'window', at: performance.now(), held: true, node: e.target instanceof Element ? e.target : null, ran: '' }; };
  const release = (e: Event): void => { if (e.isTrusted && last?.held) last = { ...last, at: performance.now(), held: false }; };
  document.addEventListener('pointerdown', press, true);
  document.addEventListener('keydown', press, true);
  for (const type of ['pointerup', 'pointercancel', 'keyup']) document.addEventListener(type, release, true);
  window.addEventListener('blur', release);
  api.onCmd = reportCommand;
  if (ctx) mount(ctx);
}

export function attachBench(app: Ctx): void {
  ctx = app;
  if (nonce) mount(app);
}

function mount(app: Ctx): void {
  const root = document.getElementById('overlay-root');
  if (root && !layer) {
    layer = el('<div class="fl-bench-hl" hidden aria-hidden="true"><div class="fl-bench-hl-tag"></div></div>');
    tag = q(layer, '.fl-bench-hl-tag');
    root.appendChild(layer);
    app.commands.onBeforeRun = (c) => { if (last && !suppress) last = { ...last, ran: c.id }; };
    void api.get<{ commands: Array<{ id: string; mutates?: boolean }> }>('/api/commands').then((r) => { for (const c of r.commands) if (c.mutates === false) QUIET.add(c.id); }, () => undefined);
  }
  for (const done of waiting.splice(0)) done(app);
}

export function markVia(via: BenchVia): void {
  if (nonce) last = { via, at: performance.now(), held: last?.held ?? false, node: last?.node ?? null, ran: last?.ran ?? '' };
}

const OWNER = '[data-formext-target], [data-formext-scope]';

function owns(g: { node: Element | null; ran: string }, id: string): boolean {
  if (g.ran === id) return true;
  const owner = g.ran ? benchTargetFor(g.ran) : undefined;
  if (owner && BENCH_TARGETS.some((t) => t.id === owner && t.commands.includes(id))) return true;
  for (let at = g.node?.closest<HTMLElement>(OWNER) ?? null; at; at = at.parentElement?.closest<HTMLElement>(OWNER) ?? null) {
    const tid = at.dataset.formextTarget;
    if ((at.dataset.formextScope ?? '').split(' ').includes(id) || BENCH_TARGETS.some((t) => t.id === tid && t.commands.includes(id))) return true;
  }
  return false;
}

function ready(): Promise<Ctx> {
  return ctx ? Promise.resolve(ctx) : new Promise((done) => { waiting.push(done); });
}

function post(message: Record<string, unknown>): void {
  if (parentOrigin) window.parent.postMessage({ formbench: 1, ...message }, parentOrigin);
}

function reportCommand(id: string): ((ok: boolean) => void) | undefined {
  if (!parentOrigin || suppress || !last || (QUIET.has(id) && !owns(last, id))) return undefined;
  if (!last.held && performance.now() - last.at > AFTER_MS) return undefined;
  const via = last.via;
  const at = new Date().toISOString();
  return (ok) => post({ event: 'command.ran', data: { command: id, ok, via, at } });
}

function onMessage(e: MessageEvent): void {
  if (e.source !== window.parent) return;
  const m = e.data as Request | null;
  if (!m || typeof m !== 'object' || m.formbench !== 1 || m.nonce !== nonce || typeof m.id !== 'string' || typeof m.method !== 'string') return;
  if (!parentOrigin) {
    if (!allowed(e.origin)) return;
    parentOrigin = e.origin;
  } else if (e.origin !== parentOrigin) return;
  const id = m.id;
  const params = m.params && typeof m.params === 'object' && !Array.isArray(m.params) ? m.params as Record<string, unknown> : {};
  void answer(m.method, params).then(
    (result) => post({ id, result }),
    (err: unknown) => post({ id, error: err instanceof BenchError ? { code: err.code, message: err.message } : { code: -32603, message: err instanceof Error ? err.message : String(err) } }),
  );
}

async function answer(method: string, params: Record<string, unknown>): Promise<unknown> {
  if (method === 'bench.hello') return { product: 'formlit', version: VERSION, protocol: 1, targets: BENCH_TARGETS.length };
  if (method === 'ui.targets') return BENCH_TARGETS.map(listed);
  if (method === 'ui.highlight') return highlight(await ready(), params);
  throw new BenchError(-32601, `Unknown method: ${method}`);
}

export function listed(t: BenchTarget): { id: string; command?: string; commands?: string[]; label: string; where: string } {
  return t.commands.length === 1 ? { id: t.id, command: t.commands[0], label: t.label, where: t.where } : { id: t.id, commands: [...t.commands], label: t.label, where: t.where };
}

function highlight(app: Ctx, p: Record<string, unknown>): { shown: boolean; target: string | null; reason?: string } {
  if (p.clear === true) { stop(); return { shown: false, target: null }; }
  const { target, command, label } = p;
  if ((target !== undefined && typeof target !== 'string') || (command !== undefined && typeof command !== 'string') || (label !== undefined && typeof label !== 'string') || (target === undefined && command === undefined)) {
    throw new BenchError(-32602, 'ui.highlight takes target or command (strings), an optional label, or clear: true');
  }
  const t = typeof target === 'string' ? BENCH_TARGETS.find((x) => x.id === target) : BENCH_TARGETS.find((x) => x.commands.includes(command as string));
  if (!t) throw new BenchError(-32003, `formlit ${VERSION} has no control for ${String(target ?? command)}`);
  reveal(app, t);
  if (!(tagged(t.id).find(visible) ?? anchor(t))) {
    stop();
    return { shown: false, target: t.id, reason: `${t.label} is not on screen and formlit cannot open it without changing the layout (${t.where})` };
  }
  if (tag) setText(tag, typeof label === 'string' && label ? label : t.label);
  active = { target: t };
  placed = '';
  if (!frame) frame = requestAnimationFrame(follow);
  return { shown: true, target: t.id };
}

function stop(): void {
  active = null;
  placed = '';
  if (frame) cancelAnimationFrame(frame);
  frame = 0;
  if (layer) setHidden(layer, true);
}

const visible = (n: HTMLElement): boolean => {
  if (!n.isConnected) return false;
  const r = n.getBoundingClientRect();
  return r.width > 0 && r.height > 0;
};

const checked = (app: Ctx, id: string): boolean | undefined => app.commands.get(id)?.checked?.();

function tagged(id: string): HTMLElement[] {
  return Array.from(document.querySelectorAll<HTMLElement>(`[data-formext-target="${CSS.escape(id)}"]`)).filter((n) => !n.closest('.fl-bench-hl'));
}

function openPanels(n: HTMLElement): void {
  let at: HTMLElement | null = n.closest<HTMLElement>('.fl-panel[data-panel]');
  while (at) {
    const panel = PANELS.get(at.dataset.panel ?? '');
    if (panel && !panel.root.hidden && !panel.isOpen) panel.setOpen(true, false);
    at = at.parentElement?.closest<HTMLElement>('.fl-panel[data-panel]') ?? null;
  }
}

function reveal(app: Ctx, t: BenchTarget): void {
  suppress = true;
  try {
    if (t.module && app.module() !== t.module) app.toModule(t.module);
    const here = (n: HTMLElement): boolean => { const m = n.closest<HTMLElement>('[data-module]')?.dataset.module; return !m || m === app.module(); };
    let node = tagged(t.id).find(visible);
    if (!node) {
      const held = tagged(t.id).find(here);
      if (held) { openPanels(held); if (visible(held)) node = held; }
    }
    if (!node && t.open && checked(app, t.open) === false
      && (t.needs ?? []).every((id) => checked(app, id) === true)
      && (t.none ?? []).every((id) => id === t.open || checked(app, id) !== true)) {
      app.run(t.open);
      node = tagged(t.id).find(visible);
    }
    if (!node && t.panel) {
      const panel = PANELS.get(t.panel);
      if (panel && !panel.root.hidden && !panel.isOpen) panel.setOpen(true, false);
      node = tagged(t.id).find(visible);
    }
    if (node) { openPanels(node); node.scrollIntoView({ block: 'nearest', inline: 'nearest' }); }
  } finally {
    suppress = false;
  }
}

function anchor(t: BenchTarget): HTMLElement | null {
  if (t.open) {
    const opener = Array.from(document.querySelectorAll<HTMLElement>(`[data-cmd="${CSS.escape(t.open)}"]`)).find(visible);
    if (opener) return opener;
  }
  if (t.panel) {
    const head = document.querySelector<HTMLElement>(`.fl-panel[data-panel="${CSS.escape(t.panel)}"] > .fl-panel-head`);
    if (head && visible(head)) return head;
  }
  if (t.menu) {
    const btn = Array.from(document.querySelectorAll<HTMLElement>('.cv-menubar .cv-menu-btn[data-menu]')).find((b) => b.dataset.menu === t.menu);
    if (btn && visible(btn)) return btn;
  }
  return null;
}

function follow(): void {
  frame = 0;
  if (!active || !layer) return;
  const n = tagged(active.target.id).find(visible) ?? anchor(active.target);
  if (!n) {
    placed = '';
    setHidden(layer, true);
  } else {
    const r = n.getBoundingClientRect();
    const key = `${Math.round(r.left)},${Math.round(r.top)},${Math.round(r.width)},${Math.round(r.height)}`;
    if (key !== placed) {
      placed = key;
      layer.style.transform = `translate(${Math.round(r.left) - PAD}px, ${Math.round(r.top) - PAD}px)`;
      layer.style.width = `${Math.round(r.width) + PAD * 2}px`;
      layer.style.height = `${Math.round(r.height) + PAD * 2}px`;
      setClass(layer, 'is-below', r.top < 32);
    }
    setHidden(layer, false);
  }
  frame = requestAnimationFrame(follow);
}
