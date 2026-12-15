import type { InferenceSession, Tensor } from 'onnxruntime-web';
import { events } from './events';
import { keyHeaders } from './window-key';

/** formlit for Android: the engine has no ONNX Runtime there, so it hands each model run to the window (FormDepth's
 *  design), which runs the same model file with onnxruntime-web, WebGPU where the WebView offers it and WebAssembly
 *  otherwise, one run at a time. Loaded only on Android and only at the first run; the pictures, the pre- and
 *  post-processing and the catalog stay in the engine. */
type Ort = typeof import('onnxruntime-web');
interface Input { name: string; dtype: string; dims: number[] }
interface Claimed { id: string; file: string; data: string[]; inputs: Input[] }

const KEEP = 2;
let ort: Promise<Ort> | null = null;
let provider = '';
const sessions = new Map<string, Promise<InferenceSession>>();
let queue: Promise<void> = Promise.resolve();

const ARRAYS: Record<string, (b: ArrayBuffer) => Tensor.DataType> = {
  float32: (b) => new Float32Array(b),
  int64: (b) => new BigInt64Array(b),
  int32: (b) => new Int32Array(b),
  uint8: (b) => new Uint8Array(b),
  bool: (b) => new Uint8Array(b),
};

async function engine(method: string, path: string, body?: BodyInit, headers: Record<string, string> = {}): Promise<Response> {
  const res = await fetch(path, { method, headers: { ...keyHeaders(), ...headers }, body: body ?? null });
  if (!res.ok) throw new Error(`${path} answered ${res.status}`);
  return res;
}

function runtime(): Promise<Ort> {
  ort ??= import('onnxruntime-web/webgpu').then(async (m) => {
    m.env.wasm.numThreads = self.crossOriginIsolated ? Math.min(4, navigator.hardwareConcurrency || 1) : 1;
    const gpu = (navigator as Navigator & { gpu?: { requestAdapter(): Promise<unknown> } }).gpu;
    provider = gpu && (await gpu.requestAdapter().catch(() => null)) ? 'webgpu' : 'wasm';
    return m;
  });
  return ort;
}

const fileUrl = (file: string): string => `/api/ai/file?file=${encodeURIComponent(file)}`;

function session(c: Claimed): Promise<InferenceSession> {
  let made = sessions.get(c.file);
  if (!made) {
    made = runtime().then(async (m) => {
      const bytes = new Uint8Array(await (await engine('GET', fileUrl(c.file))).arrayBuffer());
      const externalData = await Promise.all(c.data.map(async (p) => ({ path: p.split('/').pop() ?? p, data: new Uint8Array(await (await engine('GET', fileUrl(p))).arrayBuffer()) })));
      const options: InferenceSession.SessionOptions = { executionProviders: provider === 'webgpu' ? ['webgpu', 'wasm'] : ['wasm'], graphOptimizationLevel: 'all', ...(externalData.length ? { externalData } : {}) };
      return m.InferenceSession.create(bytes, options);
    });
    made.catch(() => sessions.delete(c.file));
    sessions.set(c.file, made);
    while (sessions.size > KEEP) {
      const oldest = sessions.keys().next().value as string;
      void sessions.get(oldest)?.then((s) => s.release()).catch(() => undefined);
      sessions.delete(oldest);
    }
  }
  return made;
}

async function run(id: string): Promise<void> {
  let claimed: Claimed;
  try {
    claimed = await (await engine('POST', `/api/infer/${encodeURIComponent(id)}/claim`)).json() as Claimed;
  } catch {
    return;
  }
  try {
    const m = await runtime();
    const s = await session(claimed);
    const feeds: Record<string, Tensor> = {};
    for (const [i, input] of claimed.inputs.entries()) {
      const toArray = ARRAYS[input.dtype];
      if (!toArray) throw new Error(`no ${input.dtype} inputs`);
      const bytes = await (await engine('GET', `/api/infer/${encodeURIComponent(id)}/input/${i}`)).arrayBuffer();
      feeds[input.name || s.inputNames[0] || ''] = new m.Tensor(input.dtype === 'bool' ? 'bool' : (input.dtype as 'float32'), toArray(bytes), input.dims);
    }
    const out = await s.run(feeds);
    const tensors = s.outputNames.map((n) => out[n]).filter((t): t is Tensor => !!t);
    const meta = tensors.map((t) => ({ dtype: t.type, dims: [...t.dims] }));
    const parts = await Promise.all(tensors.map(async (t) => {
      const data = (t.location === 'cpu' ? t.data : await t.getData()) as ArrayBufferView;
      return new Uint8Array(data.buffer, data.byteOffset, data.byteLength).slice();
    }));
    for (const t of tensors) t.dispose();
    await engine('POST', `/api/infer/${encodeURIComponent(id)}/result`, new Blob(parts), {
      'Content-Type': 'application/octet-stream', 'X-Formlit-Outputs': JSON.stringify(meta), 'X-Formlit-Provider': provider,
    });
  } catch (err) {
    const message = err instanceof Error ? err.message : String(err);
    await engine('POST', `/api/infer/${encodeURIComponent(id)}/error`, JSON.stringify({ message }), { 'Content-Type': 'application/json' }).catch(() => undefined);
  }
}

export function startInfer(): void {
  events.on('infer', (msg) => {
    const id = typeof msg.id === 'string' ? msg.id : '';
    if (!/^i[0-9a-f]{16}$/.test(id)) return;
    queue = queue.then(() => run(id));
  });
}
