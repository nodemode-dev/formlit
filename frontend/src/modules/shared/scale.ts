import type { Ctx } from '../../app';
import { zoomIn, zoomOut, zoomReset } from '../../ui/ui-scale';

export const SCALE_MENU = { label: 'Interface Size', items: ['view.uiZoomIn', 'view.uiZoomOut', 'view.uiZoomReset'] };

export function registerScale(ctx: Ctx): void {
  ctx.commands.add(
    { id: 'view.uiZoomIn', label: 'Zoom In', run: () => void zoomIn() },
    { id: 'view.uiZoomOut', label: 'Zoom Out', run: () => void zoomOut() },
    { id: 'view.uiZoomReset', label: 'Actual Size', run: () => void zoomReset() },
  );
}
