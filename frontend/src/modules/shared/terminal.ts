import type { Ctx } from '../../app';
import { Dock } from '../../dock/dock';
import { formlitDock, type FormlitAgent } from '../../dock-adapter';

let mounted: Dock<FormlitAgent> | null = null;
const INSTALLS: Array<[string, string]> = [['claude', 'Claude Code'], ['codex', 'Codex'], ['cursor', 'Cursor'], ['antigravity', 'Antigravity'], ['grok', 'Grok Build'], ['opencode', 'OpenCode'], ['ollama', 'Ollama']];

export const dockOpen = (): boolean => mounted?.isOpen() === true;

export function registerTerminal(ctx: Ctx): void {
  const dock: Dock<FormlitAgent> = new Dock(formlitDock(ctx, () => dock));
  mounted = dock;
  dock.mount(ctx.shell.app, ctx.shell.status);
  ctx.commands.add(
    { id: 'view.terminal', label: 'Show Terminal', keys: ['Mod+J'], checked: () => dock.isOpen(), run: () => dock.toggle() },
    { id: 'view.newTerminal', label: 'New Terminal', run: () => dock.newTerminal() },
    { id: 'agent.claude', label: 'Claude Code', keys: ['Shift+Mod+J'], run: async () => { if (!dock.isOpen()) dock.toggle(true, 'none'); await dock.claude(); } },
    { id: 'agent.chat', label: 'Chat with Claude', keys: ['Alt+Mod+J'], run: () => dock.show('chat') },
    ...INSTALLS.map(([kind, name]) => ({ id: `agent.install.${kind}`, label: `Install ${name}`, run: async () => { await dock.install(kind); } })),
  );
}
