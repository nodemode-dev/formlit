import './ui/icons-lit';
import './modules';
import { App } from './app';
import { mountSecondWindow } from './second';
import { initLanguage } from './i18n';
import { loadWindowKey } from './io/window-key';
import { bootScale, syncScale } from './ui/ui-scale';
import { enhanceAllSelects } from './ui/dropdown';
import { attachBench, captureBench } from './ui/bench-bridge';
import { hideBrowserMenu } from './ui/browser-menu';

hideBrowserMenu();
captureBench();
bootScale();
const host = document.getElementById('app');
void Promise.all([initLanguage().catch(() => undefined), loadWindowKey(), syncScale().catch(() => 1)]).then(() => {
  if (host && new URLSearchParams(window.location.search).has('second')) {
    mountSecondWindow(host);
  } else if (host) {
    const app = new App(host);
    app.start();
    enhanceAllSelects();
    attachBench(app);
  }
});
