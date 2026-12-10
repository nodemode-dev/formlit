import { api } from './api';
import { loadSigningKey } from './window-key';

const STREAM_RETRY_MS = 1000;

export interface EngineEvent {
  seq?: number;
  type: string;
  revision?: number;
  [key: string]: unknown;
}

type Handler = (e: EngineEvent) => void;

export class Events {
  private source: EventSource | null = null;
  private readonly handlers = new Map<string, Set<Handler>>();
  private lastSeq = 0;
  private retry = 0;
  connected = false;
  onStatus: ((connected: boolean) => void) | null = null;

  start(): void {
    if (this.source) return;
    const src = new EventSource(api.url('/api/events'));
    this.source = src;
    src.onopen = () => this.status(true);
    src.onerror = () => {
      this.status(false);
      if (this.source !== src) return;
      src.close();
      this.source = null;
      window.clearTimeout(this.retry);
      this.retry = window.setTimeout(() => { void loadSigningKey().then(() => this.start()); }, STREAM_RETRY_MS);
    };
    src.onmessage = (m) => {
      let e: EngineEvent;
      try { e = JSON.parse(m.data) as EngineEvent; } catch { return; }
      if (e.type === 'hello') {
        const resync = this.lastSeq > 0;
        this.emit({ type: resync ? 'resync' : 'hello', revision: e.revision });
        return;
      }
      if (typeof e.seq === 'number') this.lastSeq = e.seq;
      this.emit(e);
    };
  }

  on(type: string, fn: Handler): () => void {
    let set = this.handlers.get(type);
    if (!set) { set = new Set(); this.handlers.set(type, set); }
    set.add(fn);
    return () => set?.delete(fn);
  }

  private emit(e: EngineEvent): void {
    for (const fn of this.handlers.get(e.type) ?? []) fn(e);
    for (const fn of this.handlers.get('*') ?? []) fn(e);
  }

  private status(on: boolean): void {
    if (this.connected === on) return;
    this.connected = on;
    this.onStatus?.(on);
  }
}

export const events = new Events();
