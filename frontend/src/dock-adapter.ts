import type { Ctx } from './app';
import type { ConsentChoice, ConsentRequest, DockAdapter, DockAgentStatus, DockAppTab, DockChannel, DockErrorKind, DockOwnChat, DockProgram, DockTerminal, StoredChoice, StoredChoiceState } from './dock/adapter';
import type { Dock } from './dock/dock';
import { icon } from './ui/icons';
import { loadProviders } from './ui/providers';
import { t } from './i18n';
import { EngineError } from './io/api';
import { events, type EngineEvent } from './io/events';
import { keyHeaders, socketTicket } from './io/window-key';
import { library } from './state/library';
import { ChatPane } from './ui/chat-pane';
import { anyDialogOpen } from './ui/dialogs';
import { el, isMac, patchList, q, setHidden, setText } from './ui/dom';
import { onAndroid, termuxAllow, termuxCheck, termuxRun, type TermuxState } from './io/android';
import { openPreferences } from './ui/preferences';
import { toast } from './ui/toast';
import { DOCK_KEY, dockTourDue, loadDockTour, setDockTourSeen } from './dock-tour';

export const DOCK_OLD_HEIGHT_KEY = 'formlit_dock_h';
const WORDS = { app: 'formlit', noun: 'photos', start: './formlit boot' } as const;
const SCOPE = 'It can search your catalog, develop photos and export files on this computer with the same commands you use here, and every change can be undone. Deleting files and switching catalogs stay with you. Always allow covers this one tool, for any outside agent, until formlit restarts; files outside the folders agents may use are asked about every time.';
const CHOICES: ConsentChoice[] = ['deny', 'once', 'always'];
export type FormlitAgent = 'antigravity' | 'grok' | 'opencode' | 'ollama';
const OWN_AGENTS: readonly FormlitAgent[] = ['antigravity', 'grok', 'opencode', 'ollama'];
const NAMES = new Map<string, string>([['opencode', 'OpenCode'], ['ollama', 'Ollama'], ['grok', 'Grok Build']]);

interface Pending { request?: unknown; agent?: unknown; client?: unknown; what?: unknown; answers?: unknown; alwaysCovers?: unknown; expiresAt?: unknown }
interface AgentsStatus { outsideAgents: string; pending: Pending[] }
interface EngineProgram { installed?: boolean; version?: string | null; install?: string; signedIn?: boolean | null; finding?: string; said?: string }
interface EngineTerminal { id: string; title: string; alive?: boolean; kind?: string; cwd?: string }

/** The providers entry (C3), always listed: the language model provider in use, with a button to Preferences. */
function providersTab(ctx: Ctx): DockAppTab {
  return {
    id: 'providers', label: t('Providers'), icon: icon('agent', 13),
    mount(host) {
      const pane = el('<div class="fl-dock-providers"><p class="cv-note" aria-live="polite"></p><button type="button" class="cv-btn">Preferences, Providers...</button> <button type="button" class="cv-btn" data-assistant>Assistant...</button></div>');
      const said = q(pane, '.cv-note');
      q(pane, '.cv-btn').addEventListener('click', () => openPreferences(ctx, 'providers'));
      q(pane, '[data-assistant]').addEventListener('click', () => ctx.run('app.assistant'));
      host.appendChild(pane);
      void loadProviders(ctx.api).then((st) => {
        const row = st.providers.list.find((p) => p.id === st.providers.active);
        const ready = !!row?.model && st.keys.some((k) => k.id === row.id && k.present) || (!!row?.model && (row.id === 'ollama' || row.id === 'lmstudio'));
        setText(said, ready && row ? (st.assistant.enabled ? `In use: ${row.name} (${row.model}). The Assistant is on.` : `In use: ${row.name} (${row.model}). The Assistant is off.`) : 'No language model provider is set up yet: OpenCode, OpenCode Go, Anthropic, OpenAI, xAI, Google, OpenRouter, Ollama, LM Studio or your own.');
      }, (err: unknown) => setText(said, err instanceof Error ? err.message : String(err)));
      return () => pane.remove();
    },
  };
}

/** Android (contract C3): agents run in Termux through the shell's shared bridge, so the dock lists those Termux has on
 *  its PATH (Claude Code, Codex, OpenCode, Grok Build), each with a Start button, or the two setup steps. Built once;
 *  a check changes only the sentence and the two keyed lists. */
function termuxTab(): DockAppTab {
  return {
    id: 'termux', label: t('Termux Agents'), icon: icon('terminal', 13),
    mount(host) {
      const pane = el('<div class="fl-dock-providers"><p class="cv-note" aria-live="polite"></p><ol class="cv-note"></ol><div class="fl-dock-agents"></div><div><button type="button" class="cv-btn" data-t="allow">Allow</button> <button type="button" class="cv-btn" data-t="check">Check Again</button></div></div>');
      const say = q(pane, 'p'), steps = q<HTMLOListElement>(pane, 'ol'), agents = q(pane, '.fl-dock-agents');
      const allow = q<HTMLButtonElement>(pane, '[data-t="allow"]');
      const show = (st: TermuxState): void => {
        setHidden(allow, !st.installed || st.permitted);
        setHidden(steps, !st.steps.length);
        patchList(steps, st.steps, { key: (s) => s, create: (s) => { const li = document.createElement('li'); li.textContent = s; return li; }, update: () => undefined });
        patchList(agents, st.agents, {
          key: (a) => a.id,
          create: (a) => { const b = el<HTMLButtonElement>('<button type="button" class="cv-btn"></button>'); b.dataset.agent = a.id; setText(b, `Start ${a.label}`); return b; },
          update: (node, a) => setText(node, `Start ${a.label}`),
        });
        if (!st.installed) setText(say, 'Claude Code, Codex, OpenCode and Grok Build run on this device inside Termux. Install Termux from F-Droid or GitHub, then check again.');
        else if (!st.answered || !st.permitted) setText(say, st.note || 'Two steps let formlit start agents in Termux:');
        else if (!st.agents.length) setText(say, 'Termux has none of Claude Code, Codex, OpenCode or Grok Build yet. Install one in Termux, then check again.');
        else setText(say, 'Each agent starts in a new Termux session and asks you to sign in the first time.');
      };
      const check = (): void => { setText(say, 'Asking Termux which agents it has.'); void termuxCheck().then(show); };
      agents.addEventListener('click', (e) => {
        const b = e.target instanceof Element ? e.target.closest<HTMLButtonElement>('[data-agent]') : null;
        if (b?.dataset.agent) void termuxRun(b.dataset.agent).then((ok) => { if (!ok) setText(say, 'Termux did not start that agent. Check the two steps, then try again.'); });
      });
      allow.addEventListener('click', () => void termuxAllow().then(show));
      q(pane, '[data-t="check"]').addEventListener('click', check);
      host.appendChild(pane);
      check();
      return () => pane.remove();
    },
  };
}

export function windowContext(ctx: Ctx): string {
  const ids = library.targets();
  const where = `formlit window: ${ctx.module() ? `${ctx.module()} module` : 'Home page'}${library.active !== null ? `, active photo id ${library.active}` : ''}`;
  if (!ids.length) return where;
  return `${where}; selection: photo ${ids.length === 1 ? 'id' : 'ids'} ${ids.slice(0, 200).join(', ')}${ids.length > 200 ? ` and ${ids.length - 200} more` : ''}`;
}

function selectionNote(): string {
  const n = library.targets().length;
  return n ? `with ${n} selected ${n === 1 ? 'photo' : 'photos'}` : '';
}

function toRequest(p: Pending): ConsentRequest | null {
  if (typeof p.request !== 'string' || !p.request) return null;
  const agent = String(p.agent ?? p.client ?? '');
  const offers = Array.isArray(p.answers) ? CHOICES.filter((c) => (p.answers as unknown[]).includes(c)) : CHOICES;
  return {
    id: p.request, agent: agent === 'an outside agent' ? '' : agent, what: String(p.what ?? 'use formlit'), offers,
    always: p.alwaysCovers === 'agent' ? 'agent' : 'all', escape: 'deny', notes: [t(SCOPE)],
    ...(typeof p.expiresAt === 'number' ? { expires: Math.round(p.expiresAt * 1000) } : {}),
  };
}

function record(x: EngineTerminal): DockTerminal<FormlitAgent> {
  const kind = x.kind === 'claude' || x.kind === 'codex' || x.kind === 'cursor' || x.kind === 'antigravity' || x.kind === 'grok' || x.kind === 'opencode' || x.kind === 'ollama' ? x.kind : 'shell';
  return { id: x.id, title: x.title, alive: x.alive !== false, kind, ...(x.cwd ? { tip: x.cwd } : {}) };
}

function socketChannel(socket: WebSocket): DockChannel {
  let data = (_chunk: string | Uint8Array): void => undefined;
  let exit = (): void => undefined;
  let closed = (): void => undefined;
  socket.binaryType = 'arraybuffer';
  socket.addEventListener('message', (msg) => {
    if (typeof msg.data === 'string') { data(msg.data); return; }
    try {
      const type = (JSON.parse(new TextDecoder().decode(msg.data as ArrayBuffer)) as { type?: string }).type;
      if (type === 'exit') exit();
      else if (type === 'hello') data('');
    } catch { return; }
  });
  socket.addEventListener('close', () => closed());
  const send = (text: string): void => {
    if (socket.readyState === WebSocket.OPEN) socket.send(text);
    else if (socket.readyState === WebSocket.CONNECTING) socket.addEventListener('open', () => socket.send(text), { once: true });
  };
  return {
    send: (chunk) => send(JSON.stringify({ type: 'input', data: chunk })),
    resize: (cols, rows) => send(JSON.stringify({ type: 'resize', cols, rows })),
    onData: (handler) => { data = handler; },
    onExit: (handler) => { exit = handler; },
    onClose: (handler) => { closed = handler; },
    close: () => socket.close(),
  };
}

function errorKind(err: unknown): DockErrorKind | null {
  if (err instanceof TypeError) return 'unreachable';
  if (!(err instanceof EngineError)) return null;
  if (err.status === 403) return 'refused';
  if (err.status === 404 && /^Unknown command/i.test(err.message)) return 'oldEngine';
  if (/not installed|was not found\. Looked in|but does not start/i.test(err.message)) return 'notInstalled';
  return err.status === 502 || err.status === 503 || err.status === 504 ? 'unreachable' : null;
}

export function formlitDock(ctx: Ctx, dock: () => Dock<FormlitAgent>): DockAdapter<FormlitAgent> {
  const api = ctx.api;
  const open = new Set<string>();
  const providers = providersTab(ctx);
  const android = onAndroid() ? termuxTab() : null;
  const chord = (e: KeyboardEvent): boolean => (isMac ? e.metaKey && !e.ctrlKey : e.ctrlKey && !e.metaKey) && e.code === 'KeyJ';

  const chatPane = (host: HTMLElement): DockOwnChat => {
    const pane = new ChatPane(api);
    pane.onFail = (err) => ctx.fail(err);
    pane.onPick = () => ctx.leaveHome();
    pane.onHandoff = (session) => void dock().claude(undefined, session);
    setHidden(pane.root, false);
    host.appendChild(pane.root);
    return {
      send: (text) => pane.send(text, windowContext(ctx), selectionNote()),
      busy: () => pane.isBusy(),
      shown: () => pane.shown(),
      hidden: () => pane.hidden(),
      closed: () => pane.closed(),
    };
  };

  const pull = (add: (r: ConsentRequest) => void, withdraw: (id: string) => void): void => {
    void api.cmd<AgentsStatus>('agents.status').then((s) => {
      const waiting = s.outsideAgents === 'ask' ? s.pending.map(toRequest).filter((r): r is ConsentRequest => r !== null) : [];
      const live = new Set(waiting.map((r) => r.id));
      for (const id of [...open]) if (!live.has(id)) { open.delete(id); withdraw(id); }
      for (const r of waiting) { open.add(r.id); add(r); }
    }, () => undefined);
  };

  return {
    words: {
      ...WORDS, example: 'cull this shoot',
      lead: "Ask Claude about your photos in the line below: cull a shoot, match a look, set up a job. It works through formlit's tools, every change shows here and in the window, and each one can be undone.",
    },
    strings: {
      grok: 'Grok Build',
      consentTitle: 'Allow an agent calling itself {agent} to use {app}?',
      consentTitleUnnamed: 'Allow an outside agent to use {app}?',
      consentAlwaysAll: 'Always allow this tool, for any outside agent, until {app} restarts',
      consentChanged: 'The saved agent permission was changed outside formlit, so it is back to "Ask me".',
      outsideAgents: 'AI agents',
      tourClose: 'Skip',
      tourAskBody: 'If another AI program on this computer wants to use {app}, {app} asks you first in a box in the middle of the window. Choose Deny, Allow once or Always allow. You can change your answer later under AI agents in the menu here.',
      tourMissingBody: "For Chat and the bigger jobs, {app} uses a program called Claude Code. To add it, copy the line below, open your computer's command window, paste it and press Enter.",
    },
    placement: {
      mode: 'own',
      storage: {
        key: DOCK_KEY,
        legacy: {
          keys: [DOCK_OLD_HEIGHT_KEY],
          read: (store) => { const h = Number(store.getItem(DOCK_OLD_HEIGHT_KEY)); return h > 0 ? { h, seen: true } : null; },
        },
      },
      sizes: { minHeight: 140, maxHeightShare: 0.7, defaultHeight: 280, minWidth: 320, maxWidthShare: 0.4, defaultWidth: 440 },
    },
    isDockChord: (e) => chord(e) && !e.shiftKey && !e.altKey && !(anyDialogOpen() && !(e.target instanceof Element && e.target.closest('.ft-dock'))),
    chordLabel: () => `${isMac ? 'Cmd' : 'Ctrl'}+J`,
    passKey: (e) => chord(e) && e.shiftKey !== e.altKey,
    tabs: () => (android ? { builtin: [], own: [android, providers] } : { builtin: ['chat', 'shell', 'claude', 'codex', 'opencode', 'grok', 'cursor', 'antigravity', 'ollama'], own: [providers] }),
    classes: { iconButton: 'cv-tt-btn', button: 'cv-btn', primaryButton: 'cv-btn-primary', input: 'cv-input', select: 'cv-select', note: 'cv-note' },
    t: (key, english) => NAMES.get(key) ?? t(english.replace(/\{(app|noun|start)\}/g, (_m, name: keyof typeof WORDS) => WORDS[name])),
    onTheme: (handler) => { document.addEventListener('nm:ui-settings-changed', handler); },
    keyHeaders,
    errors: { message: (err) => (err instanceof EngineError ? err.message : null), kind: errorKind },
    firstRun: () => {
      if (anyDialogOpen() || !dockTourDue()) return false;
      setDockTourSeen(true);
      return true;
    },
    terminal: {
      list: async () => (await api.cmd<{ terminals: EngineTerminal[] }>('terminal.list')).terminals.map(record),
      open: async (kind, o) => {
        if (kind === 'shell') return record(await api.cmd<EngineTerminal>('terminal.open', { cols: o.cols, rows: o.rows }));
        if (kind === 'claude') {
          const extra = o.prompt ? windowContext(ctx) : '';
          const prompt = o.prompt ? (extra ? `${o.prompt} (${extra})` : o.prompt) : undefined;
          return record(await api.cmd<EngineTerminal>('claudecode.open', { prompt, resume: o.resume || undefined, cols: o.cols, rows: o.rows }));
        }
        return record(await api.cmd<EngineTerminal>('terminal.openAgent', { kind, cols: o.cols, rows: o.rows }));
      },
      restart: async (id) => { await api.cmd('terminal.restart', { id }); },
      close: async (id) => { await api.cmd('terminal.close', { id }).catch(() => undefined); },
      channel: async (id) => {
        const ticket = await socketTicket();
        const proto = location.protocol === 'https:' ? 'wss:' : 'ws:';
        return socketChannel(new WebSocket(`${proto}//${location.host}/api/terminal/${encodeURIComponent(id)}?ticket=${encodeURIComponent(ticket)}&control=binary`));
      },
      scrollback: 5000,
    },
    install: async (kind, o) => record(await api.cmd<EngineTerminal>('terminal.installAgent', { kind, cols: o.cols, rows: o.rows })),
    agentStatus: async () => {
      const now = await api.cmd<Partial<Record<DockProgram | FormlitAgent, EngineProgram>>>('terminal.agents');
      const out: DockAgentStatus<FormlitAgent> = {};
      for (const kind of ['claude', 'codex', 'cursor', 'antigravity', 'grok', 'opencode', 'ollama'] as const) {
        const p = now[kind];
        if (p) out[kind] = { installed: p.installed === true, version: p.version ?? null, install: p.install ?? '', signedIn: p.signedIn ?? null, ...(NAMES.has(kind) ? { label: NAMES.get(kind) as string } : {}), ...(OWN_AGENTS.includes(kind as FormlitAgent) && p.finding !== 'runs' && typeof p.said === 'string' ? { note: p.said } : {}) };
      }
      return out;
    },
    chat: { pane: chatPane, ask: 'line' },
    consent: {
      subscribe: (add, withdraw) => {
        const gone = (id: string): void => { if (open.delete(id)) withdraw(id); };
        events.on('agents.consent', (e: EngineEvent) => { const r = toRequest(e as Pending); if (r) { open.add(r.id); add(r); } });
        events.on('agents.withdrawn', (e) => gone(String(e.request ?? '')));
        events.on('agents.changed', (e) => { if (e.outsideAgents !== 'ask') for (const id of [...open]) gone(id); });
        events.on('hello', () => pull(add, withdraw));
        events.on('resync', () => pull(add, withdraw));
      },
      answer: async (id, choice) => {
        open.delete(id);
        const params = { choice: choice === 'always' || choice === 'once' ? choice : 'deny', request: id };
        try {
          await api.cmd('agents.respond', params);
          if (choice === 'always') toast(t('This tool is allowed for outside agents until formlit restarts.'));
        } catch (err) {
          if (!(err instanceof EngineError && err.status === 409)) ctx.fail(err);
        }
      },
    },
    storedChoice: {
      get: async (): Promise<StoredChoiceState> => {
        const p = await api.cmd<{ outsideAgents?: unknown; sealBroken?: unknown }>('prefs.get');
        const value: StoredChoice = p.outsideAgents === 'allowed' || p.outsideAgents === 'blocked' ? p.outsideAgents : 'ask';
        return { value, changedOutside: p.sealBroken === true && value === 'ask' };
      },
      set: async (value) => { await api.cmd('prefs.set', { values: { outsideAgents: value } }); },
    },
    openSettings: () => openPreferences(ctx, 'agents'),
  };
}
