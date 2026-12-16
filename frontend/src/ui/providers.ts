import type { Api } from '../io/api';
import { el, escapeHtml, q, setDisabled, setHidden, setHtml, setText, setValue } from './dom';

/** Contract C2: the language model providers in Preferences. The nine presets and any number of your own are kept in
 *  formlit's preferences as `providers`, keys in the system keychain (or the encrypted key file where there is none)
 *  through the engine's window-only commands; a key is never read back, only its last four characters. The Assistant is
 *  off until its box here is ticked. The section is built once; a change rewrites only the fields it touches. */
export interface Provider { id: string; kind: 'preset' | 'custom'; name: string; base_url: string; model: string; key_ref: string }
export interface ProvidersView {
  providers: { active: string; list: Provider[] };
  assistant: { enabled: boolean };
  keys: Array<{ id: string; present: boolean; last4: string | null; kept: string | null; error: string | null }>;
  presets: string[];
  where: string;
}

const EDITABLE_ADDRESS = new Set(['ollama', 'lmstudio']);

export async function loadProviders(api: Api): Promise<ProvidersView> {
  return api.cmd<ProvidersView>('providers.get');
}

export class ProvidersSection {
  readonly root = el(`<div class="fl-providers">
<p class="cv-note">Language models for the Assistant: OpenCode, OpenCode Go, Anthropic, OpenAI, xAI, Google, OpenRouter, Ollama, LM Studio, or a provider of your own that speaks the OpenAI API.</p>
<div class="fl-meta-row"><span class="fl-meta-key">Provider</span><span class="fl-meta-val"><select class="cv-select" data-p="active"></select> <button class="cv-btn fl-btn-sm" type="button" data-p="add">Add Your Own...</button></span></div>
<div class="fl-meta-row" data-p="name-row"><span class="fl-meta-key">Name</span><span class="fl-meta-val"><input class="cv-input" type="text" spellcheck="false" data-p="name"></span></div>
<div class="fl-meta-row"><span class="fl-meta-key">Address</span><span class="fl-meta-val"><input class="cv-input" type="url" spellcheck="false" data-p="url"></span></div>
<div class="fl-meta-row"><span class="fl-meta-key">Model</span><span class="fl-meta-val"><input class="cv-input" type="text" spellcheck="false" list="fl-provider-models" placeholder="type a model, or List Models" data-p="model"><datalist id="fl-provider-models"></datalist> <button class="cv-btn fl-btn-sm" type="button" data-p="list">List Models</button></span></div>
<div class="fl-meta-row"><span class="fl-meta-key">Key</span><span class="fl-meta-val"><input class="cv-input" type="password" autocomplete="off" spellcheck="false" placeholder="paste a key" data-p="key"> <button class="cv-btn fl-btn-sm" type="button" data-p="save">Save Key</button> <button class="cv-btn cv-btn-ghost fl-btn-sm" type="button" data-p="clear">Remove Key</button></span></div>
<p class="cv-note fl-fp-status" role="status" aria-live="polite" data-p="said"></p>
<label class="fl-check"><input type="checkbox" data-p="assistant"> Turn on the Assistant (Window, Assistant): it runs formlit's menu commands for you with the provider above</label>
</div>`);
  private view: ProvidersView | null = null;
  private readonly pick = this.part<HTMLSelectElement>('active');
  private readonly nameRow = this.part('name-row');
  private readonly name = this.part<HTMLInputElement>('name');
  private readonly url = this.part<HTMLInputElement>('url');
  private readonly model = this.part<HTMLInputElement>('model');
  private readonly key = this.part<HTMLInputElement>('key');
  private readonly clearBtn = this.part<HTMLButtonElement>('clear');
  private readonly said = this.part('said');
  private readonly assistant = this.part<HTMLInputElement>('assistant');
  private readonly models = q(this.root, 'datalist');

  constructor(private readonly api: Api, private readonly fail: (err: unknown) => void) {
    this.pick.addEventListener('change', () => void this.save({ active: this.pick.value }));
    for (const input of [this.name, this.url, this.model]) input.addEventListener('change', () => void this.save());
    this.part('add').addEventListener('click', () => this.addOwn());
    this.part('list').addEventListener('click', () => void this.listModels());
    this.part('save').addEventListener('click', () => void this.saveKey());
    this.clearBtn.addEventListener('click', () => void this.clearKey());
    this.key.addEventListener('keydown', (e) => { if (e.key === 'Enter') { e.preventDefault(); void this.saveKey(); } });
    this.assistant.addEventListener('change', () => void this.run('providers.set', { assistantEnabled: this.assistant.checked }));
  }

  private part<T extends HTMLElement = HTMLElement>(name: string): T { return q<T>(this.root, `[data-p="${name}"]`); }

  private current(): Provider | undefined { return this.view?.providers.list.find((p) => p.id === this.view?.providers.active); }

  async refresh(): Promise<void> {
    try { this.show(await loadProviders(this.api)); } catch (err) { setText(this.said, err instanceof Error ? err.message : String(err)); }
  }

  private show(view: ProvidersView): void {
    this.view = view;
    const list = view.providers.list;
    setHtml(this.pick, list.map((p) => `<option value="${escapeHtml(p.id)}">${escapeHtml(p.name || p.id)}</option>`).join(''), list.map((p) => `${p.id}=${p.name}`).join('|'));
    setValue(this.pick, view.providers.active);
    const p = this.current();
    const custom = p?.kind === 'custom';
    setHidden(this.nameRow, !custom);
    setValue(this.name, p?.name ?? '');
    setValue(this.url, p?.base_url ?? '');
    this.url.readOnly = !(custom || (p && EDITABLE_ADDRESS.has(p.id)));
    setValue(this.model, p?.model ?? '');
    const k = view.keys.find((x) => x.id === p?.id);
    setDisabled(this.clearBtn, !k?.present);
    this.key.placeholder = k?.present ? `saved, ending ${k.last4 ?? '****'}` : 'paste a key';
    setText(this.said, k?.error ?? (k?.present ? `Key kept in: ${view.where}` : `Keys are kept in: ${view.where}`));
    this.assistant.checked = view.assistant.enabled;
  }

  private edited(): { active: string; list: Provider[] } | null {
    const v = this.view;
    if (!v) return null;
    const id = v.providers.active;
    const list = v.providers.list.map((p) => (p.id === id ? { ...p, name: p.kind === 'custom' ? this.name.value.trim() : p.name, base_url: this.url.value.trim(), model: this.model.value.trim() } : p));
    return { active: id, list };
  }

  private async run(cmd: string, params: Record<string, unknown>): Promise<void> {
    try { this.show(await this.api.cmd<ProvidersView>(cmd, params)); } catch (err) { this.fail(err); void this.refresh(); }
  }

  private async save(change: { active?: string } = {}): Promise<void> {
    const now = this.edited();
    if (!now) return;
    await this.run('providers.set', { providers: { ...now, ...change } });
  }

  private addOwn(): void {
    const v = this.view;
    if (!v) return;
    let n = 1;
    while (v.providers.list.some((p) => p.id === `custom-${n}`)) n += 1;
    const id = `custom-${n}`;
    const list = [...v.providers.list, { id, kind: 'custom' as const, name: `My provider ${n}`, base_url: 'https://', model: '', key_ref: `provider:${id}` }];
    void this.run('providers.set', { providers: { active: id, list } }).then(() => this.name.focus());
  }

  private async listModels(): Promise<void> {
    const p = this.current();
    if (!p) return;
    setText(this.said, `Asking ${p.name} for its models...`);
    try {
      const r = await this.api.cmd<{ models: Array<{ id: string }> }>('providers.models', { id: p.id });
      setHtml(this.models, r.models.map((m) => `<option value="${escapeHtml(m.id)}"></option>`).join(''), r.models.map((m) => m.id).join('|'));
      setText(this.said, r.models.length ? `${p.name} offers ${r.models.length} models; pick one in Model.` : `${p.name} listed no models; type one in Model.`);
    } catch (err) {
      setText(this.said, err instanceof Error ? err.message : String(err));
    }
  }

  private async saveKey(): Promise<void> {
    const p = this.current();
    const value = this.key.value.trim();
    if (!p || !value) return;
    this.key.value = '';
    await this.run('providers.setKey', { id: p.id, key: value });
  }

  private async clearKey(): Promise<void> {
    const p = this.current();
    if (p) await this.run('providers.clearKey', { id: p.id });
  }
}
