import { Dialog } from './dialogs';
import { el, setText } from './dom';
import { toast } from './toast';

const GRACE_MS = 3000;

const inDesktop = (): boolean => '__TAURI_INTERNALS__' in window;

/** Interrupts the session when the engine stops: a line in the status bar was easy to miss while edits silently
 *  went nowhere. The dialog says what happened and where the logs are; in the desktop app it restarts FormLit, which
 *  starts a new engine. It closes by itself if the engine answers again. */
class EngineLost extends Dialog {
  private readonly note = el('<p class="cv-note" role="status" aria-live="polite"></p>');

  constructor() {
    super('The engine stopped', 480);
    this.body.append(
      el('<p>FormLit\'s engine, which reads, edits and saves your photos, stopped. The change you made last may not have been saved; everything saved before it is safe in the catalog.</p>'),
      el('<p class="cv-note">Its logs are in the Formlit folder in your home folder, under Logs: formlit-engine.log, and formlit-engine-crash.log when it ended on an error. Sending both helps fix it.</p>'),
      this.note,
    );
    this.button('Keep Waiting', 'ghost', () => this.close());
    this.button(inDesktop() ? 'Restart FormLit' : 'Reload', 'primary', () => void this.restart());
  }

  private async restart(): Promise<void> {
    if (!inDesktop()) { location.reload(); return; }
    setText(this.note, 'Restarting...');
    try {
      const core = await import('@tauri-apps/api/core');
      await core.invoke('app_restart');
    } catch {
      setText(this.note, 'FormLit could not restart itself. Quit it and open it again.');
    }
  }
}

let dialog: EngineLost | null = null;
let timer = 0;
let shown = false;

/** Called with the event stream's state: false starts a short grace (a reconnect after sleep is not a stop). */
export function engineStatus(on: boolean): void {
  window.clearTimeout(timer);
  if (on) {
    if (shown) {
      shown = false;
      dialog?.close();
      toast('The engine is back.');
    }
    return;
  }
  timer = window.setTimeout(() => {
    dialog ??= new EngineLost();
    shown = true;
    dialog.open();
  }, GRACE_MS);
}
