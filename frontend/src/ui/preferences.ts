import type { Ctx } from '../app';
import { WiredDialog } from './wired-dialog';
import { dockOpen, tourAgain } from '../modules/shared/terminal';
import { onAndroid } from '../io/android';
import { entryKnown, setEntry } from './desktop-entry';
import { setDesktopTitlebar, titlebarState } from './caption-buttons';
import { ProvidersSection } from './providers';
import { readScale, setScale, UI_SCALE_EVENT, UI_SCALE_MAX, UI_SCALE_MIN, UI_SCALE_PRESETS } from './ui-scale';
import { el, escapeHtml, q, setHtml, setText, setTitle, setValue } from './dom';
import { pickFolder } from './folder-picker';
import { readChoice, setAccent, setIntensity, setTheme, themeSwatchesHtml, THEMES } from './themes';
import { events } from '../io/events';
import { LANGUAGES, language, setLanguage } from '../i18n';

interface Caps { version: string; platform: string; desktop: boolean; raw: boolean; heic: boolean; onnx: boolean; pdf: boolean; ffmpeg: boolean; workers: number; dataDir: string; catalog: string; modelsDir?: string; modelsChosen?: string; android?: Array<{ package: string; message: string }> }

class Preferences extends WiredDialog {
  private readonly swatches = el('<div class="nm-theme-grid"></div>');
  private readonly accent = el<HTMLInputElement>('<input class="fl-color" type="color">');
  private readonly intensity = el<HTMLInputElement>('<input class="cv-slider" type="range" min="0" max="1.5" step="0.05">');
  private readonly themeName = el('<span class="fl-muted"></span>');
  private readonly scale = el<HTMLSelectElement>(`<select class="cv-select">${UI_SCALE_PRESETS.map((p) => `<option value="${p}">${Math.round(p * 100)}%</option>`).join('')}<option value="custom">Custom</option></select>`);
  private readonly scaleCustom = el<HTMLInputElement>(`<input class="cv-input fl-scale-custom" type="number" min="${UI_SCALE_MIN * 100}" max="${UI_SCALE_MAX * 100}" step="5" aria-label="Custom interface size in percent">`);
  private readonly engine = el('<div class="fl-prefs-engine"></div>');
  private readonly agents = el('<pre class="fl-code"></pre>');
  private readonly access = el<HTMLSelectElement>('<select class="cv-select"><option value="ask">Ask me</option><option value="allowed">Allowed</option><option value="blocked">Blocked</option></select>');
  private readonly sealNote = el('<p class="cv-note fl-seal-note"></p>');
  private readonly tourNote = el('<p class="cv-note" role="status">The short tour of the agent dock shows once, the first time you open the dock.</p>');
  private readonly seen = el('<div class="fl-meta-row"><span class="fl-meta-key">Seen</span><span class="fl-meta-val fl-agents-seen">none yet</span></div>');
  private readonly claude: Record<'claudeFolder' | 'claudeBin' | 'codexBin' | 'cursorBin' | 'antigravityBin' | 'grokBin' | 'opencodeBin' | 'ollamaBin' | 'claudeFirstMessage', HTMLInputElement> = {
    claudeFolder: el<HTMLInputElement>('<input class="cv-input" type="text" spellcheck="false" placeholder="Agent folder in your formlit folder">'),
    claudeBin: el<HTMLInputElement>('<input class="cv-input" type="text" spellcheck="false" placeholder="found automatically">'),
    codexBin: el<HTMLInputElement>('<input class="cv-input" type="text" spellcheck="false" placeholder="found automatically">'),
    cursorBin: el<HTMLInputElement>('<input class="cv-input" type="text" spellcheck="false" placeholder="found automatically">'),
    antigravityBin: el<HTMLInputElement>('<input class="cv-input" type="text" spellcheck="false" placeholder="found automatically">'),
    grokBin: el<HTMLInputElement>('<input class="cv-input" type="text" spellcheck="false" placeholder="found automatically">'),
    opencodeBin: el<HTMLInputElement>('<input class="cv-input" type="text" spellcheck="false" placeholder="found automatically">'),
    ollamaBin: el<HTMLInputElement>('<input class="cv-input" type="text" spellcheck="false" placeholder="found automatically">'),
    claudeFirstMessage: el<HTMLInputElement>('<input class="cv-input" type="text" placeholder="nothing; Claude Code waits for you">'),
  };
  private readonly claudeState = el('<p class="cv-note fl-claude-state">Checking for Claude Code...</p>');
  private readonly models = el('<div class="fl-models"></div>');
  private readonly modelsFolder = el('<div class="fl-meta-row fl-models-folder"><span class="fl-meta-key">Folder</span><span class="fl-meta-val fl-models-path"></span><button class="cv-btn fl-btn-sm" type="button" data-models="pick">Browse...</button><button class="cv-btn cv-btn-ghost fl-btn-sm" type="button" data-models="default">Use Default</button></div>');
  private readonly modelsNote = el('<p class="cv-note fl-fp-status" role="status" aria-live="polite"></p>');
  private readonly homeStart = el('<label class="fl-check"><input type="checkbox"> Show Home when formlit starts</label>');
  private readonly autoXmp = el('<label class="fl-check"><input type="checkbox"> Automatically write changes into XMP</label>');
  private readonly intoFiles = el('<label class="fl-check"><input type="checkbox"> Write metadata into JPEG, TIFF and DNG files instead of sidecars</label>');
  private readonly identity: Record<'creator' | 'email' | 'url', HTMLInputElement> = {
    creator: el<HTMLInputElement>('<input class="cv-input" type="text" spellcheck="false" placeholder="your name or studio">'),
    email: el<HTMLInputElement>('<input class="cv-input" type="email" spellcheck="false" placeholder="optional">'),
    url: el<HTMLInputElement>('<input class="cv-input" type="url" spellcheck="false" placeholder="optional">'),
  };

  private readonly providers: ProvidersSection;

  constructor(private readonly ctx: Ctx) {
    super('Preferences', 'settings');
    this.providers = new ProvidersSection(ctx.api, (err) => ctx.fail(err));
    this.section('appearance', 'Appearance', 'theme');
    const themeRow = el('<div class="fl-prefs-theme"></div>');
    themeRow.append(this.swatches, this.themeName);
    this.field('Theme', themeRow);
    this.field('Accent', this.accent);
    this.field('Accent strength', this.intensity);
    const scaleRow = el('<div class="fl-prefs-scale"></div>');
    scaleRow.append(this.scale, this.scaleCustom, el('<span class="fl-muted">%</span>'));
    this.field('Interface size', scaleRow);
    this.scale.addEventListener('change', () => { if (this.scale.value !== 'custom') void setScale(Number(this.scale.value)); else this.scaleCustom.focus(); });
    this.scaleCustom.addEventListener('change', () => { const n = Number(this.scaleCustom.value); if (Number.isFinite(n) && n > 0) void setScale(n / 100); });
    document.addEventListener(UI_SCALE_EVENT, () => this.syncScale());
    const lang = el<HTMLSelectElement>(`<select class="cv-select" translate="no">${LANGUAGES.map(([c, n]) => `<option value="${c}">${escapeHtml(n)}</option>`).join('')}</select>`);
    lang.value = language();
    lang.addEventListener('change', () => setLanguage(lang.value));
    this.field('Language', lang);
    this.body.appendChild(this.homeStart);
    q<HTMLInputElement>(this.homeStart, 'input').addEventListener('change', (e) => void this.ctx.api.cmd('prefs.set', { values: { homeAtStart: (e.target as HTMLInputElement).checked } }).catch((err) => this.ctx.fail(err)));
    const bar = el('<label class="fl-check" hidden><input type="checkbox"> Use the desktop\'s titlebar (the menus then sit in their own row under it)</label>');
    const barBox = q<HTMLInputElement>(bar, 'input');
    this.body.appendChild(bar);
    void titlebarState().then((s) => { if (s?.setting) { barBox.checked = s.desktop; bar.hidden = false; } });
    barBox.addEventListener('change', () => void setDesktopTitlebar(barBox.checked).then((s) => { if (s) barBox.checked = s.desktop; }, (err) => this.ctx.fail(err)));
    const entry = entryKnown();
    if (entry?.appimage) {
      const row = el('<label class="fl-check"><input type="checkbox"> Add to the applications menu (AppImage)</label>');
      const box = q<HTMLInputElement>(row, 'input');
      box.checked = entry.enabled;
      box.addEventListener('change', () => void setEntry(box.checked).then((s) => { box.checked = s?.enabled ?? box.checked; }));
      this.body.appendChild(row);
    }
    this.section('metadata', 'Metadata', 'tag');
    this.body.append(this.autoXmp, this.intoFiles);
    for (const [box, key] of [[this.autoXmp, 'autoWriteXmp'], [this.intoFiles, 'xmpIntoFiles']] as Array<[HTMLElement, string]>) {
      q<HTMLInputElement>(box, 'input').addEventListener('change', (e) => void this.ctx.api.cmd('prefs.set', { values: { [key]: (e.target as HTMLInputElement).checked } }).catch((err) => this.ctx.fail(err)));
    }
    this.body.appendChild(el('<p class="cv-note">Your details for metadata templates, New Shoot from Template and agents: they fill {creator}, {email} and {url} in copyright and licence text.</p>'));
    this.field('Creator', this.identity.creator);
    this.field('Email', this.identity.email);
    this.field('Website', this.identity.url);
    for (const input of Object.values(this.identity)) {
      input.addEventListener('change', () => {
        const values = Object.fromEntries(Object.entries(this.identity).map(([k, i]) => [k, i.value.trim()]));
        void this.ctx.api.cmd('prefs.set', { values: { identity: values } }).catch((err) => this.ctx.fail(err));
      });
    }
    this.section('providers', 'Providers', 'lock');
    this.body.appendChild(this.providers.root);
    this.section('agents', 'AI agents', 'agent');
    this.body.appendChild(el('<p class="cv-note">Claude and other AI agents can work in formlit through its plugin: add the formlit plugin from the Form marketplace in Claude (Customize, Plugins), keep formlit open, and ask in plain words. Agents use the same commands as this window and every change can be undone. Deleting files and switching catalogs always stay with you.</p>'));
    this.field('Agent access', this.access);
    this.body.appendChild(this.sealNote);
    this.body.appendChild(this.seen);
    if (!onAndroid()) {
      const again = el<HTMLButtonElement>('<button class="cv-btn" type="button">Show agent dock tour again</button>');
      this.field('Agent dock tour', again);
      this.body.appendChild(this.tourNote);
      again.addEventListener('click', () => {
        if (dockOpen()) this.close();
        if (!tourAgain()) setText(this.tourNote, 'The tour starts the next time you open the agent dock.');
      });
    }
    this.section('claude', 'Claude Code in formlit', 'terminal');
    this.body.appendChild(this.claudeState);
    this.field('Starts in folder', this.claude.claudeFolder);
    this.field('Claude Code program', this.claude.claudeBin);
    this.field('Codex program', this.claude.codexBin);
    this.field('Cursor program', this.claude.cursorBin);
    this.field('Antigravity program', this.claude.antigravityBin);
    this.field('Grok Build program', this.claude.grokBin);
    this.field('OpenCode program', this.claude.opencodeBin);
    this.field('Ollama program', this.claude.ollamaBin);
    this.field('Start with message', this.claude.claudeFirstMessage);
    for (const [key, input] of Object.entries(this.claude)) {
      input.addEventListener('change', () => void this.ctx.api.cmd('prefs.set', { values: { [key]: input.value.trim() } }).then(() => this.claudeStatus(), (err) => this.ctx.fail(err)));
    }
    this.body.appendChild(el('<p class="cv-note">For developers: point an MCP client at this endpoint, or run <code>./formlit agents install</code> in the formlit repository to register it with Claude Code, Codex, Cursor and Antigravity.</p>'));
    this.body.appendChild(this.agents);
    this.section('engine', 'Engine', 'info');
    this.body.appendChild(this.engine);
    this.section('models', 'AI Models', 'sparkle');
    this.body.appendChild(el('<p class="cv-note">Masks, Remove, Super Resolution, depth and faces run on this computer. Each model downloads once, is checked against its published SHA-256, and stays in the folder below, which can be on an external drive. Choosing another folder moves the installed models there.</p>'));
    this.body.append(this.modelsFolder, this.modelsNote, this.models);
    this.modelsFolder.addEventListener('click', (e) => {
      const b = (e.target as HTMLElement).closest<HTMLElement>('[data-models]');
      if (b) void this.moveModels(b.dataset.models === 'default');
    });
    this.models.addEventListener('click', (e) => {
      const b = (e.target as HTMLElement).closest<HTMLElement>('[data-model]');
      if (!b) return;
      void this.ctx.api.cmd('ai.download', { model: b.dataset.model }).then(() => { b.setAttribute('disabled', ''); setText(b, 'Installing...'); }, (err) => this.ctx.fail(err));
    });
    this.button('Done', 'primary', () => this.close());
    this.swatches.addEventListener('click', (e) => {
      const b = (e.target as HTMLElement).closest<HTMLElement>('[data-theme-id]');
      if (b) { setTheme(b.dataset.themeId as string); this.sync(); }
    });
    this.accent.addEventListener('input', () => { setAccent(this.accent.value); this.sync(); });
    this.intensity.addEventListener('input', () => setIntensity(Number(this.intensity.value)));
    this.access.addEventListener('change', () => void this.ctx.api.cmd('prefs.set', { values: { outsideAgents: this.access.value } }).catch((err) => this.ctx.fail(err)));
    events.on('agents.changed', (e) => { setValue(this.access, String(e.outsideAgents ?? 'ask')); setText(this.sealNote, ''); });
  }

  private sync(): void {
    const c = readChoice();
    setHtml(this.swatches, themeSwatchesHtml(c.theme, c.accentColor), `${c.theme}|${c.accentColor}`);
    setText(this.themeName, THEMES[c.theme]?.label ?? c.theme);
    this.accent.value = c.accentColor;
    this.intensity.value = String(c.intensity ?? 1);
    this.syncScale();
  }

  private syncScale(): void {
    const s = readScale();
    const preset = (UI_SCALE_PRESETS as readonly number[]).includes(s);
    setValue(this.scale, preset ? String(s) : 'custom');
    if (document.activeElement !== this.scaleCustom) setValue(this.scaleCustom, String(Math.round(s * 100)));
  }

  private async moveModels(toDefault: boolean): Promise<void> {
    const now = q(this.modelsFolder, '.fl-models-path').textContent ?? '';
    const path = toDefault ? '' : await pickFolder('AI Models Folder', 'Choose where the AI models are kept, for example on an external drive. The installed models move there.', now, 'Choose', true);
    if (path === null) return;
    try {
      const r = await this.ctx.api.cmd<{ task?: number; to: string }>('ai.modelsFolder', { path });
      if (r.task === undefined) { void this.show(); return; }
      setText(this.modelsNote, `Moving the AI models to ${r.to}...`);
      const off = events.on('task', (e) => {
        if (Number(e.id) !== r.task || (e.state !== 'done' && e.state !== 'failed' && e.state !== 'cancelled')) return;
        off();
        setText(this.modelsNote, e.state === 'failed' ? String(e.error ?? 'The models could not be moved') : `The AI models are in ${r.to}.`);
        void this.show();
      });
    } catch (err) {
      setText(this.modelsNote, err instanceof Error ? err.message : String(err));
    }
  }

  private async claudeStatus(): Promise<void> {
    try {
      const s = await this.ctx.api.cmd<{ installed: boolean; path: string | null; version: string | null; folder: string; binNote: string }>('claudecode.status');
      const found = s.installed ? `Claude Code ${s.version ?? ''} at ${s.path ?? ''}. It starts in ${s.folder}.` : 'Claude Code is not installed: install it from claude.com/claude-code and run claude once in a terminal to sign in.';
      setText(this.claudeState, s.binNote ? `${found} ${s.binNote}.` : found);
    } catch (err) {
      setText(this.claudeState, err instanceof Error ? err.message : String(err));
    }
  }

  async show(section?: string): Promise<void> {
    this.sync();
    const origin = window.location.origin.startsWith('http') ? window.location.origin : 'http://127.0.0.1:8390';
    setText(this.agents, JSON.stringify({ mcpServers: { formlit: { type: 'http', url: `${this.ctx.api.base || origin}/mcp` } } }, null, 2));
    this.openAt(section);
    void this.ctx.api.cmd<Record<string, unknown>>('prefs.get').then((p) => {
      q<HTMLInputElement>(this.homeStart, 'input').checked = p.homeAtStart !== false;
      q<HTMLInputElement>(this.autoXmp, 'input').checked = !!p.autoWriteXmp;
      q<HTMLInputElement>(this.intoFiles, 'input').checked = p.xmpIntoFiles !== false;
      setValue(this.access, typeof p.outsideAgents === 'string' ? p.outsideAgents : 'ask');
      setText(this.sealNote, p.sealBroken === true ? 'The saved agent permission was changed outside formlit, so it is back to "Ask me".' : '');
      const id = (p.identity ?? {}) as Record<string, unknown>;
      for (const [k, input] of Object.entries(this.identity)) if (document.activeElement !== input) setValue(input, String(id[k] ?? ''));
      for (const [k, input] of Object.entries(this.claude)) if (document.activeElement !== input) setValue(input, String(p[k] ?? ''));
    }, () => undefined);
    void this.claudeStatus();
    void this.providers.refresh();
    void this.ctx.api.cmd<{ clients: Array<{ name: string }> }>('agents.status').then((s) => {
      const names = s.clients.map((c) => c.name).join(', ') || 'none yet';
      const val = q(this.seen, '.fl-meta-val');
      setText(val, names);
      setTitle(val, names);
    }, () => undefined);
    try {
      const caps = await this.ctx.api.get<Caps>('/api/capabilities');
      const yes = (b: boolean) => (b ? 'available' : 'not installed');
      this.engine.innerHTML = [
        ['Version', caps.version], ['Catalog', caps.catalog], ['Data folder', caps.dataDir], ['Raw decoding', yes(caps.raw)], ['HEIC', yes(caps.heic)],
        ['AI models runtime', yes(caps.onnx)], ['PDF output', yes(caps.pdf)], ['Video (ffmpeg)', yes(caps.ffmpeg)], ['Render workers', String(caps.workers)],
      ].map(([k, v]) => `<div class="fl-meta-row"><span class="fl-meta-key">${k}</span><span class="fl-meta-val">${escapeHtml(String(v))}</span></div>`).join('')
        + (caps.android ?? []).map((m) => `<p class="cv-note">${escapeHtml(m.message)}</p>`).join('');
      const shown = q(this.modelsFolder, '.fl-models-path');
      setText(shown, caps.modelsDir ?? '');
      setTitle(shown, caps.modelsChosen && caps.modelsChosen !== caps.modelsDir ? `Chosen: ${caps.modelsChosen} (its drive is not connected, so the default folder is in use)` : caps.modelsDir ?? '');
      const ms = await this.ctx.api.cmd<{ models: Array<{ id: string; name: string; license: string; sizeMB: number; ready: boolean; downloading: boolean; for?: string; recommended?: boolean }> }>('ai.models');
      const role = (m: { for?: string; recommended?: boolean }): string => (m.for ? `<span class="fl-muted fl-model-role">${m.recommended ? 'Recommended' : 'Small and fast'}</span>` : '');
      this.models.innerHTML = ms.models.map((m) => `<div class="fl-meta-row fl-model-row"><span class="fl-meta-key">${escapeHtml(m.name)}${role(m)}</span><span class="fl-meta-val">${m.sizeMB} MB · ${escapeHtml(m.license)} ${m.ready ? '<em class="fl-ok">Installed</em>' : `<button class="cv-btn fl-btn-sm" type="button" data-model="${m.id}"${m.downloading ? ' disabled' : ''}>${m.downloading ? 'Installing...' : 'Install'}</button>`}</span></div>`).join('');
    } catch { setText(this.engine, 'The engine is not reachable.'); }
  }
}

let dialog: Preferences | null = null;

export function openPreferences(ctx: Ctx, section?: string): void {
  dialog ??= new Preferences(ctx);
  void dialog.show(section);
}
