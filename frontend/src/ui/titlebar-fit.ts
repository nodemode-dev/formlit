const STEPS = 5;

export function fitTitlebar(bar: HTMLElement): void {
  let busy = false;
  const step = (n: number): void => {
    const want = n ? String(n) : null;
    if (bar.getAttribute('data-fit') === want) return;
    if (want) bar.setAttribute('data-fit', want); else bar.removeAttribute('data-fit');
  };
  const fit = (): void => {
    if (busy) return;
    busy = true;
    let n = 0;
    step(0);
    const menu = bar.querySelector('.cv-menubar');
    while (n < STEPS && (bar.scrollWidth > bar.clientWidth || (menu !== null && menu.scrollWidth > menu.clientWidth))) step(++n);
    busy = false;
  };
  const watch = new ResizeObserver(fit);
  watch.observe(bar);
  for (const part of Array.from(bar.children)) watch.observe(part);
  fit();
}
