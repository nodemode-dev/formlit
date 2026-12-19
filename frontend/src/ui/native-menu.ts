import type { Commands } from './commands';
import type { MenuDef, MenuItem } from './menu';
import { t } from '../i18n';
import { markVia } from './bench-bridge';

/** Contract C4 on macOS: formlit's menus live in the system menu bar only, built from the same MenuDef list and command
 *  registry as the in-window menu bar (which the boot script hides before the first paint with `has-native-menus`).
 *  Shortcuts with Cmd become the items' key equivalents; the others stay with the window, so a plain key typed in a
 *  field never turns into a menu command. The Edit menu starts with the system's Cut, Copy and Paste, and Undo, Redo and
 *  Select All act on a focused text field instead of the catalog. */
type Api = typeof import('@tauri-apps/api/menu');
type Item = { setEnabled(on: boolean): Promise<void>; setChecked?(on: boolean): Promise<void>; setText?(text: string): Promise<void> };

const FIELD_EDITS: Record<string, string> = { 'edit.undo': 'undo', 'edit.redo': 'redo', 'edit.selectAll': 'selectAll' };
const NOT_TEXT = new Set(['button', 'checkbox', 'radio', 'range', 'color', 'file', 'submit', 'reset', 'image']);

function textFieldFocused(): boolean {
  const a = document.activeElement;
  if (a instanceof HTMLTextAreaElement) return !a.readOnly && !a.disabled;
  if (a instanceof HTMLInputElement) return !NOT_TEXT.has(a.type) && !a.readOnly && !a.disabled;
  return a instanceof HTMLElement && a.isContentEditable;
}

/** formlit's combo ('Shift+Mod+Z') as a Tauri accelerator ('Shift+CmdOrCtrl+Z'); null when it has no Cmd or no name. */
export function accelerator(combo: string | undefined): string | null {
  if (!combo || !combo.split('+').includes('Mod')) return null;
  const parts = combo.endsWith('++') ? [...combo.slice(0, -2).split('+'), 'Plus'] : combo.split('+');
  const names: Record<string, string> = { Mod: 'CmdOrCtrl', Alt: 'Alt', Shift: 'Shift', '=': '=', '-': '-', '[': '[', ']': ']', ',': ',', '/': '/', Delete: 'Delete', Backspace: 'Backspace', Enter: 'Enter', Tab: 'Tab', Space: 'Space', Plus: 'Plus', Left: 'Left', Right: 'Right', Up: 'Up', Down: 'Down' };
  const out: string[] = [];
  for (const p of parts) {
    if (names[p]) out.push(names[p]);
    else if (/^[A-Za-z0-9]$/.test(p)) out.push(p.toUpperCase());
    else if (/^F([1-9]|1[0-2])$/.test(p)) out.push(p);
    else return null;
  }
  return out.join('+');
}

export class NativeMenus {
  private items: Array<{ id: string; item: Item }> = [];
  private building = false;
  private again = false;
  private timer = 0;

  constructor(private readonly commands: Commands, private readonly menus: () => MenuDef[]) {
    for (const ev of ['pointerup', 'keyup', 'focusin', 'focusout'] as const) window.addEventListener(ev, () => { if (this.items.length) this.refresh(); }, { passive: true });
  }

  async build(): Promise<void> {
    if (this.building) { this.again = true; return; }
    this.building = true;
    try {
      const api: Api = await import('@tauri-apps/api/menu');
      const items: typeof this.items = [];
      const sep = (): Promise<unknown> => api.PredefinedMenuItem.new({ item: 'Separator' });
      const make = async (spec: MenuItem): Promise<unknown> => {
        if (spec === '-') return sep();
        if (typeof spec === 'object') return api.Submenu.new({ text: t(spec.label), items: (await Promise.all(spec.items.map(make))).filter(Boolean) as never[] });
        const cmd = this.commands.get(spec);
        if (!cmd) return null;
        const acc = accelerator(cmd.keys?.[0]);
        const opts = { text: t(this.commands.label(cmd)), enabled: this.enabled(spec), action: () => this.run(spec) };
        let item: Item;
        if (cmd.checked) {
          const c = { ...opts, checked: !!cmd.checked() };
          try { item = await api.CheckMenuItem.new(acc ? { ...c, accelerator: acc } : c); } catch { item = await api.CheckMenuItem.new(c); }
        } else {
          try { item = await api.MenuItem.new(acc ? { ...opts, accelerator: acc } : opts); } catch { item = await api.MenuItem.new(opts); }
        }
        items.push({ id: spec, item });
        return item;
      };
      const top: unknown[] = [await api.Submenu.new({ text: 'FormLit', items: [
        ...(this.commands.get('app.about') ? [await make('app.about')] : []),
        await sep(),
        ...(this.commands.get('app.preferences') ? [await make('app.preferences')] : []),
        await sep(),
        await api.PredefinedMenuItem.new({ item: 'Hide' }),
        await api.PredefinedMenuItem.new({ item: 'HideOthers' }),
        await api.PredefinedMenuItem.new({ item: 'ShowAll' }),
        await sep(),
        await api.PredefinedMenuItem.new({ item: 'Quit' }),
      ] as never[] })];
      for (const def of this.menus()) {
        const list = typeof def.items === 'function' ? def.items() : def.items;
        const made = (await Promise.all(list.map(make))).filter(Boolean);
        if (def.label === 'Edit') made.unshift(await api.PredefinedMenuItem.new({ item: 'Cut' }), await api.PredefinedMenuItem.new({ item: 'Copy' }), await api.PredefinedMenuItem.new({ item: 'Paste' }), await sep());
        if (def.label === 'Window') made.unshift(await api.PredefinedMenuItem.new({ item: 'Minimize' }), await api.PredefinedMenuItem.new({ item: 'Maximize' }), await sep());
        if (made.length) top.push(await api.Submenu.new({ text: t(def.label), items: made as never[] }));
      }
      const menu = await api.Menu.new({ items: top as never[] });
      await menu.setAsAppMenu();
      this.items = items;
    } catch (err) {
      console.error('formlit: the macOS menu bar could not be built; the window keeps no menu bar on macOS', err);
    } finally {
      this.building = false;
      if (this.again) { this.again = false; void this.build(); }
    }
  }

  private run(id: string): void {
    const edit = FIELD_EDITS[id];
    if (edit && textFieldFocused()) document.execCommand(edit);
    else { markVia('menu'); this.commands.run(id); }
    this.refresh();
  }

  private enabled(id: string): boolean {
    if (FIELD_EDITS[id] && textFieldFocused()) return true;
    const cmd = this.commands.get(id);
    return !!cmd && this.commands.enabled(cmd);
  }

  /** Enabled, tick and label states, refreshed a moment after the app changes, one pass for a burst of changes. */
  refresh(): void {
    if (this.timer) return;
    this.timer = window.setTimeout(() => {
      this.timer = 0;
      for (const { id, item } of this.items) {
        const cmd = this.commands.get(id);
        if (!cmd) continue;
        void item.setEnabled(this.enabled(id)).catch(() => undefined);
        if (cmd.checked && item.setChecked) void item.setChecked(!!cmd.checked()).catch(() => undefined);
      }
    }, 150);
  }
}
