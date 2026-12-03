// EXPERIMENTAL. Bootstrap 5.3.8 interop for AquaDNA.Components.
// Blazor re-renders the DOM, so Bootstrap objects are created and disposed by the component.

// Tooltips. animation: false — Bootstrap fails if a tooltip is disposed during its fade-out,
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

// Modals. Bootstrap gives the focus trap, Escape, the backdrop, and focus return (AQ-A11Y-06).
export function modalInit(element, dotnet) {
  if (!element) return;
  element.addEventListener("hidden.bs.modal", () => {
    // Return focus to the control that opened the modal (AQ-A11Y-06). Bootstrap does this only
    // when it opened the modal itself (data-bs-toggle), not when Blazor opens it.
    const back = element._aqReturnFocus;
    element._aqReturnFocus = null;
    if (back && document.contains(back)) back.focus();
    dotnet.invokeMethodAsync("OnModalHidden");
  });
}
// Returns false, and does not open, if another modal is open: never nest modals (AQ-CMP-06).
export function modalShow(element) {
  if (!element || !window.bootstrap) return false;
  const other = [...document.querySelectorAll(".modal.show")].some(m => m !== element);
  if (other) { console.warn("AquaDNA: a modal is already open. Modals are never nested (AQ-CMP-06)."); return false; }
  element._aqReturnFocus = document.activeElement;
  window.bootstrap.Modal.getOrCreateInstance(element).show();
  return true;
}
export function modalHide(element) {
  if (!element || !window.bootstrap) return;
  window.bootstrap.Modal.getInstance(element)?.hide();
}
// Called when Blazor removes the modal. Hide without animation first, so that Bootstrap
// removes the backdrop and the body classes before the element goes.
export function modalDispose(element) {
  if (!element || !window.bootstrap) return;
  const m = window.bootstrap.Modal.getInstance(element);
  if (!m) return;
  element.classList.remove("fade");
  m.hide();
  m.dispose();
}
