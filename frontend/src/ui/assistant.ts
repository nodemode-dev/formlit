import type { Ctx } from '../app';
import { Dialog } from './dialogs';
import { el, setDisabled, setHidden, setText } from './dom';
import { loadProviders } from './providers';
import { openPreferences } from './preferences';
import { markVia } from './bench-bridge';

/** Contract C2: the Assistant, off until it is turned on in Preferences, Providers. The engine holds the conversation and
 *  the key and talks to the chosen provider; the model gets one tool, run_command, over the window's own command list
 *  (the one the menus, the shortcuts and Android's menu row read), and the window runs what it asks for, as choosing the
 *  menu item does. Lines are added to the log; nothing already shown is rebuilt. */
interface Call { id: string; name: string; args: { id?: unknown } }
interface Turn { id: string; text: string; calls: Call[] }

const ROUNDS = 8;
const LEFT_OUT = /^(agent\.|view\.terminal|view\.newTerminal|app\.assistant|photo\.delete|photo\.deleteRejected|library\.(newCatalog|openCatalog))/;

class AssistantDialog extends Dialog {
  private readonly note = el('<p class="cv-note"></p>');
  private readonly toPrefs = el<HTMLButtonElement>('<button class="cv-btn fl-btn-sm" type="button" hidden>Open Preferences</button>');
  private readonly log = el('<div class="fl-assistant-log" role="log" aria-live="polite"></div>');
  private readonly input = el<HTMLTextAreaElement>('<textarea class="cv-input fl-assistant-input" rows="3" placeholder="Ask formlit, for example: show only picks"></textarea>');
  private readonly ask: HTMLButtonElement;

  constructor(private readonly ctx: Ctx) {
    super('Assistant', 560);
    const head = el('<div class="fl-assistant-head"></div>');
    head.append(this.note, this.toPrefs);
    this.body.append(head, this.log, this.input);
    this.ask = this.button('Ask', 'primary', () => void this.send());
    this.toPrefs.addEventListener('click', () => { this.close(); openPreferences(this.ctx, 'providers'); });
    this.input.addEventListener('keydown', (e) => { if (e.key === 'Enter' && !e.shiftKey) { e.preventDefault(); void this.send(); } });
  }

  private commands(): Array<{ id: string; label: string }> {
    return this.ctx.commands.all().filter((c) => !LEFT_OUT.test(c.id)).map((c) => ({ id: c.id, label: this.ctx.commands.label(c) }));
  }

  private tools(): Array<{ name: string; description: string; schema: Record<string, unknown> }> {
    const known = this.commands();
    return [{
      name: 'run_command',
      description: `Runs one formlit menu command, exactly as choosing it from the menu does. Commands: ${known.map((c) => `${c.id} (${c.label})`).join('; ')}.`,
      schema: { type: 'object', properties: { id: { type: 'string', enum: known.map((c) => c.id) } }, required: ['id'] },
    }];
  }

  private say(who: 'you' | 'assistant' | 'ran' | 'error', text: string): void {
    if (!text.trim()) return;
    const line = el(`<p class="fl-assistant-line is-${who}"></p>`);
    setText(line, text);
    this.log.appendChild(line);
    this.log.scrollTop = this.log.scrollHeight;
  }

  async show(): Promise<void> {
    this.open();
    try {
      const st = await loadProviders(this.ctx.api);
      const on = st.assistant.enabled;
      const active = st.providers.list.find((p) => p.id === st.providers.active);
      setText(this.note, on ? `Answers come from ${active?.name ?? 'the chosen provider'}${active?.model ? ` (${active.model})` : ''}. It can run formlit's menu commands for you, and each change can be undone.` : 'The Assistant is off. Turn it on and choose a provider in Preferences, Providers.');
      setHidden(this.toPrefs, on);
      this.input.disabled = !on;
      setDisabled(this.ask, !on);
      if (on) this.input.focus();
    } catch (err) {
      setText(this.note, err instanceof Error ? err.message : String(err));
    }
  }

  private async send(): Promise<void> {
    const question = this.input.value.trim();
    if (!question || this.ask.disabled) return;
    this.input.value = '';
    this.say('you', question);
    setDisabled(this.ask, true);
    let turn: Turn | null = null;
    try {
      turn = await this.ctx.api.cmd<Turn>('assistant.ask', { question, tools: this.tools() });
      for (let round = 0; round < ROUNDS && turn; round += 1) {
        this.say('assistant', turn.text);
        if (!turn.calls.length) break;
        const results: Record<string, string> = {};
        for (const call of turn.calls) {
          const id = typeof call.args.id === 'string' ? call.args.id : '';
          const known = this.commands().find((c) => c.id === id);
          if (call.name !== 'run_command' || !known) { results[call.id] = 'That command is not offered here.'; continue; }
          markVia('agent');
          const ok = this.ctx.commands.run(id);
          results[call.id] = ok ? `Ran ${known.label}.` : `${known.label} is not available right now.`;
          this.say('ran', results[call.id] as string);
        }
        turn = await this.ctx.api.cmd<Turn>('assistant.answer', { id: turn.id, results });
      }
    } catch (err) {
      this.say('error', err instanceof Error ? err.message : String(err));
    } finally {
      if (turn) void this.ctx.api.cmd('assistant.end', { id: turn.id }).catch(() => undefined);
      setDisabled(this.ask, false);
      this.input.focus();
    }
  }
}

let dialog: AssistantDialog | null = null;

export function openAssistant(ctx: Ctx): void {
  dialog ??= new AssistantDialog(ctx);
  void dialog.show();
}
