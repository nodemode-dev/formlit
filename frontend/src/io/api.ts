import { signedUrl } from './signed-url';
import { keyHeaders } from './window-key';

export class EngineError extends Error {
  constructor(message: string, readonly status: number, readonly detail: unknown = null) {
    super(message);
  }
}

async function failure(r: Response): Promise<EngineError> {
  let detail: unknown = null;
  let message = `${r.status} ${r.statusText}`;
  try {
    detail = await r.json();
    const d = (detail as { detail?: unknown }).detail;
    const e = (detail as { error?: unknown }).error;
    if (typeof e === 'string') message = e;
    else if (typeof d === 'string') message = d;
    else if (d && typeof d === 'object' && 'message' in (d as object)) message = String((d as { message: unknown }).message);
  } catch {
    message = `${r.status} ${r.statusText}`;
  }
  return new EngineError(message, r.status, detail);
}

export interface CommandResult<T = unknown> { ok: boolean; result: T; revision: number; undo?: string }

export class Api {
  base = '';
  onCmd: ((id: string) => ((ok: boolean) => void) | undefined) | null = null;

  url(path: string): string { return this.base + signedUrl(path); }

  async get<T>(path: string, signal?: AbortSignal): Promise<T> {
    const r = await fetch(this.base + path, { headers: keyHeaders(), signal });
    if (!r.ok) throw await failure(r);
    return (await r.json()) as T;
  }

  async post<T>(path: string, body?: unknown, signal?: AbortSignal): Promise<T> {
    const r = await fetch(this.base + path, { method: 'POST', headers: { 'Content-Type': 'application/json', ...keyHeaders() }, body: body === undefined ? undefined : JSON.stringify(body), signal });
    if (!r.ok) throw await failure(r);
    return (await r.json()) as T;
  }

  async upload<T>(path: string, form: FormData): Promise<T> {
    const r = await fetch(this.base + path, { method: 'POST', headers: keyHeaders(), body: form });
    if (!r.ok) throw await failure(r);
    return (await r.json()) as T;
  }

  async cmd<T = unknown>(id: string, params: Record<string, unknown> = {}): Promise<T> {
    const ran = this.onCmd?.(id);
    let r: CommandResult<T>;
    try { r = await this.post<CommandResult<T>>(`/api/commands/${encodeURIComponent(id)}`, params); } catch (err) { ran?.(false); throw err; }
    ran?.(r.ok !== false);
    return r.result;
  }

  async binary(path: string, signal?: AbortSignal): Promise<{ buffer: ArrayBuffer; headers: Headers }> {
    const r = await fetch(this.base + path, { headers: keyHeaders(), signal });
    if (!r.ok) throw await failure(r);
    return { buffer: await r.arrayBuffer(), headers: r.headers };
  }

  async blob(path: string, body: unknown): Promise<Blob> {
    const r = await fetch(this.base + path, { method: 'POST', headers: { 'Content-Type': 'application/json', ...keyHeaders() }, body: JSON.stringify(body) });
    if (!r.ok) throw await failure(r);
    return r.blob();
  }
}

export const api = new Api();

export function errorText(err: unknown): string {
  return err instanceof Error ? err.message : String(err);
}
