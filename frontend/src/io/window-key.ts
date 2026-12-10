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

let signing: Uint8Array | null = null;

export async function loadSigningKey(): Promise<boolean> {
  try {
    const res = await fetch('/api/window/signing-key', { method: 'POST', headers: keyHeaders() });
    const body = res.ok ? await res.json() as { key?: unknown } : {};
    if (typeof body.key !== 'string' || !body.key) return false;
    const raw = atob(body.key.replace(/-/g, '+').replace(/_/g, '/') + '='.repeat((4 - (body.key.length % 4)) % 4));
    signing = Uint8Array.from(raw, (c) => c.charCodeAt(0));
    return true;
  } catch { return false; }
}

export const signingKey = (): Uint8Array | null => signing;

export async function loadWindowKey(): Promise<void> {
  const code = claimCode();
  const holder = window as unknown as { __FORMLIT_WINDOW_KEY?: unknown };
  const given = holder.__FORMLIT_WINDOW_KEY;
  delete holder.__FORMLIT_WINDOW_KEY;
  if (typeof given === 'string' && given) { key = given; remember(key); await loadSigningKey(); return; }
  key = remembered();
  if (key && await socketTicket()) { await loadSigningKey(); return; }
  key = '';
  if (!code) return;
  try {
    const res = await fetch('/api/window/key', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ code }) });
    const body = res.ok ? await res.json() as { key?: unknown } : {};
    if (typeof body.key === 'string' && body.key) { key = body.key; remember(key); await loadSigningKey(); }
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
