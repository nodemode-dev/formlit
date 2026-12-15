/** The Android app's side of the window (contract C5): the shell injects `window.__FORM_PLATFORM__` at document start
 *  (os android, form desktop, tablet or phone, and again when the window or its input devices change, with a
 *  `form-platform` event), and offers `FormlitAndroid` for the shared Termux bridge. Photos and videos handed to formlit
 *  by another app arrive through `window.__formlitOpen` as paths in the app's inbox. */

export interface FormPlatform { os: string; form: 'desktop' | 'tablet' | 'phone' }
interface Bridge { saveFiles?(token: string, list: string): void; termuxProbe?(token: string): void; termuxAllow?(token: string): void; termuxStart?(token: string, id: string): void }
type Host = Window & { __FORM_PLATFORM__?: Partial<FormPlatform>; FormlitAndroid?: Bridge; __formlitAndroidDone?: (token: string, text: string) => void; __formlitOpen?: (paths: string[]) => void };

const host = window as Host;
const waiting = new Map<string, (text: string) => void>();
let serial = 0;

export function platform(): FormPlatform {
  const p = host.__FORM_PLATFORM__, form = p?.form === 'tablet' || p?.form === 'phone' ? p.form : 'desktop';
  return { os: typeof p?.os === 'string' ? p.os : 'desktop', form };
}

export const onAndroid = (): boolean => platform().os === 'android';

/** The boot script set `data-os` and `data-form` before the first paint; this keeps `data-form` current when the window
 *  is resized into another form factor (desktop layout, its touch-sized variant, or the phone's single column). */
export function followPlatform(): void {
  if (!onAndroid()) return;
  window.addEventListener('form-platform', () => {
    const form = platform().form, root = document.documentElement;
    if (root.dataset.form !== form) root.dataset.form = form;
  });
}

host.__formlitAndroidDone = (token, text) => { const done = waiting.get(token); waiting.delete(token); done?.(text); };

function ask(call: ((token: string) => void) | undefined): Promise<string> {
  if (!call) return Promise.resolve('');
  const token = `t${++serial}`;
  return new Promise((resolve) => { waiting.set(token, resolve); call(token); });
}

/** Termux as the shell's shared bridge reports it (contract C3): installed, whether formlit may run commands there,
 *  whether Termux answered, the agents found on its PATH, and the setup steps still to do. */
export interface TermuxAgent { id: string; program: string; label: string }
export interface TermuxState { installed: boolean; permitted: boolean; answered: boolean; agents: TermuxAgent[]; steps: string[]; note: string }
const NO_TERMUX: TermuxState = { installed: false, permitted: false, answered: false, agents: [], steps: [], note: '' };

function termuxState(text: string): TermuxState {
  try {
    const s = JSON.parse(text) as Partial<TermuxState>;
    return {
      installed: s.installed === true, permitted: s.permitted === true, answered: s.answered === true,
      agents: Array.isArray(s.agents) ? s.agents.filter((a): a is TermuxAgent => !!a && typeof a.id === 'string' && typeof a.label === 'string') : [],
      steps: Array.isArray(s.steps) ? s.steps.filter((x): x is string => typeof x === 'string') : [], note: typeof s.note === 'string' ? s.note : '',
    };
  } catch { return NO_TERMUX; }
}

export const termuxCheck = (): Promise<TermuxState> => { const b = host.FormlitAndroid; return ask(b?.termuxProbe?.bind(b)).then(termuxState); };
export const termuxAllow = (): Promise<TermuxState> => { const b = host.FormlitAndroid; return ask(b?.termuxAllow?.bind(b)).then(() => termuxCheck()); };
export const termuxRun = (id: string): Promise<boolean> => { const b = host.FormlitAndroid; return ask(b?.termuxStart ? (token) => b.termuxStart?.(token, id) : undefined).then((said) => said === 'ok'); };

/** On Android every export leaves through the shell's save sheet: when a task that wrote files finishes, its files are
 *  handed to the shell, which asks where they go (one file) or which folder takes them (several). */
const WRITES = /^(export|book|slideshow|web|print|catalogExport|proof)$/;

function written(result: unknown): string[] {
  if (!result || typeof result !== 'object') return [];
  const r = result as Record<string, unknown>;
  const out: string[] = [];
  for (const key of ['paths', 'files', 'path', 'file', 'output']) {
    const v = r[key];
    if (typeof v === 'string' && v.startsWith('/')) out.push(v);
    else if (Array.isArray(v)) for (const p of v) if (typeof p === 'string' && p.startsWith('/')) out.push(p);
  }
  return out;
}

export function saveExports(event: { kind?: unknown; state?: unknown; result?: unknown }): void {
  const b = host.FormlitAndroid;
  if (!onAndroid() || !b?.saveFiles || event.state !== 'done' || !WRITES.test(String(event.kind ?? ''))) return;
  const files = written(event.result);
  if (files.length) void ask((token) => b.saveFiles?.(token, JSON.stringify(files)));
}

/** Photos and videos handed to formlit by another app, each batch as it comes. */
export function listenAndroid(open: (paths: string[]) => void): void {
  if (!onAndroid()) return;
  host.__formlitOpen = (paths) => { if (Array.isArray(paths) && paths.length) open(paths.filter((p) => typeof p === 'string')); };
}
