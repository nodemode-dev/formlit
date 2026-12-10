const HEADER = 'X-Formlit-Window-Key';
const STORE = 'formlit-window-key';
const CLAIM_STORE = 'formlit-window-claim';

let key = '';

function remembered(): string {
  try { return sessionStorage.getItem(STORE) ?? ''; } catch { return ''; }
}

function remember(value: string): void {
  try { sessionStorage.setItem(STORE, value); } catch { return; }
}

function claimCode(): string {
  const found = /(?:^#|&)claim=([^&]+)/.exec(location.hash);
  if (found) {
    const code = decodeURIComponent(found[1]);
    history.replaceState(null, '', location.pathname + location.search);
    try { sessionStorage.setItem(CLAIM_STORE, code); } catch { return code; }
    return code;
  }
  try { return sessionStorage.getItem(CLAIM_STORE) ?? ''; } catch { return ''; }
}

async function windowCookie(): Promise<void> {
  try { await fetch('/api/window/cookie', { method: 'POST', headers: keyHeaders(), credentials: 'same-origin' }); } catch { return; }
}

export async function loadWindowKey(): Promise<void> {
  const code = claimCode();
  const holder = window as unknown as { __FORMLIT_WINDOW_KEY?: unknown };
  const given = holder.__FORMLIT_WINDOW_KEY;
  delete holder.__FORMLIT_WINDOW_KEY;
  if (typeof given === 'string' && given) { key = given; remember(key); await windowCookie(); return; }
  key = remembered();
  if (key && await socketTicket()) { await windowCookie(); return; }
  key = '';
  if (!code) return;
  try {
    const res = await fetch('/api/window/key', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ code }) });
    const body = res.ok ? await res.json() as { key?: unknown } : {};
    if (typeof body.key === 'string' && body.key) { key = body.key; remember(key); await windowCookie(); }
  } catch { key = ''; }
  forgetClaim();
}

function forgetClaim(): void {
  try { sessionStorage.removeItem(CLAIM_STORE); } catch { key = key || ''; }
}

export const keyHeaders = (): Record<string, string> => (key ? { [HEADER]: key } : {});

export async function socketTicket(): Promise<string> {
  try {
    const res = await fetch('/api/window/ticket', { method: 'POST', headers: keyHeaders() });
    if (!res.ok) return '';
    const body = await res.json() as { ticket?: unknown };
    return typeof body.ticket === 'string' ? body.ticket : '';
  } catch { return ''; }
}
