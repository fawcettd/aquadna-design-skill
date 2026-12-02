// EXPERIMENTAL. Bootstrap 5.3.8 interop for AquaDNA.Components.
// Blazor re-renders the DOM, so tooltips are created and disposed by the component.
// animation: false — Bootstrap fails if a tooltip is disposed during its fade-out,
// which happens when Blazor removes the element while the tooltip is shown.
export function tooltip(element, title) {
  if (!element || !window.bootstrap) return;
  const existing = window.bootstrap.Tooltip.getInstance(element);
  if (existing) { existing.setContent({ ".tooltip-inner": title }); return; }
  new window.bootstrap.Tooltip(element, { title, animation: false });
}
export function dispose(element) {
  if (!element || !window.bootstrap) return;
  const t = window.bootstrap.Tooltip.getInstance(element);
  if (!t) return;
  t.hide();
  t.dispose();
}
