# Platform mapping

The design system is one system. The output changes with the target. Ask the user which target applies, or use the default below.

| Target | Use it for | Default |
| --- | --- | --- |
| **Bootstrap 5** | New AquaDNA work. This is the target stack. | Yes, unless the user names a legacy screen |
| **Bootstrap 4.6** | Legacy production screens, until the migration is complete | Only when the user says 4.6, or the file already uses 4.6 |
| **React + Tailwind v4 + shadcn/ui** | Prototypes for research and demonstration | Yes, if the user says "prototype" |
| **Plain HTML/CSS** | A single-file example, a pattern demonstration, an email to a developer | On request |

State the target in your first sentence. Do not mix two targets in one file.

**If the target is not clear, ask.** A Bootstrap 5 class name in a 4.6 file breaks silently. It does not throw an error.

---

## 1. Bootstrap 5 (target stack)

Use version 5.3 or later. Bootstrap 5 removes jQuery and exposes CSS variables. Both facts help this design system.

### 1.1 Token mapping

Bootstrap 5.3 reads its own CSS variables at run time. Map the AquaDNA ramps to the `--bs-*` variables in one file. Do not override styles in each component.

```css
:root {
  --bs-font-sans-serif: "IBM Plex Sans", system-ui, sans-serif;
  --bs-font-monospace: "IBM Plex Mono", monospace;
  --bs-body-font-size: 0.875rem;      /* 14px */
  --bs-border-radius: 2px;            /* Bootstrap default is 0.375rem */
  --bs-border-radius-sm: 2px;
  --bs-border-radius-lg: 2px;
  --bs-border-width: 1px;
  --bs-border-color: var(--border-subtle);
  --bs-body-color: var(--text-primary);
  --bs-body-bg: var(--surface-page);
  --bs-primary: #231edc;
  --bs-primary-rgb: 35, 30, 220;      /* needed for .bg-primary and alpha use */
}
```

Give the `-rgb` form for each brand colour. Bootstrap 5 builds `.text-bg-*` and alpha utilities from it.

### 1.2 Colour modes

Bootstrap 5.3 has a built-in dark mode. Use it. Do not build a second theme by hand.

```html
<html data-bs-theme="light">   <!-- or "dark" -->
```

```css
[data-bs-theme="dark"] {
  --bs-body-color: var(--ui-dark-neutral-1200);
  --bs-body-bg:    var(--ui-dark-neutral-100);
  --bs-border-color: var(--ui-dark-neutral-400);
}
```

Set the mode on `<html>`, or on one container to show a dark panel in a light page.

### 1.3 Class names that changed from 4.6

| Function | Bootstrap 5 | Bootstrap 4.6 |
| --- | --- | --- |
| Close control | `.btn-close` | `.close` |
| Right align | `.text-end` | `.text-right` |
| Left align | `.text-start` | `.text-left` |
| Right margin | `.me-2` | `.mr-2` |
| Left margin | `.ms-2` | `.ml-2` |
| Monospace | `.font-monospace` | `.text-monospace` |
| Form field group | `.mb-3` | `.form-group` |
| Select control | `.form-select` | `.custom-select` |
| Checkbox and radio | `.form-check` | `.custom-control` |
| Screen-reader only | `.visually-hidden` | `.sr-only` |
| Plugin attribute | `data-bs-toggle` | `data-toggle` |
| Badge shape | `.rounded-pill` | `.badge-pill` |
| Badge colour | `.text-bg-success` | `.badge-success` |
| Grid gutter | `.g-3` on the row | manual padding |

Bootstrap 5 also removes `.form-row`, `.media`, `.jumbotron`, and the `.card-deck` class. Use the grid instead.

### 1.4 Behaviour

- No jQuery. Use the native JavaScript API: `new bootstrap.Modal(el)`, `new bootstrap.Popover(el)`.
- Modal, popover, and tooltip need `data-bs-*` attributes, or an explicit constructor call.
- Popper v2 drives dropdowns, popovers, and tooltips.
- Floating labels exist. Do not use them for measured values. A visible static label reads better in a dense form.

### 1.5 Custom utilities

Bootstrap 5 has a utilities API. Add AquaDNA utilities there, not in a separate stylesheet.

```scss
$utilities: map-merge($utilities, (
  "absence": (
    property: --absence-fill,
    class: absence,
    values: (missing: hatch, excluded: amber, unknown: grey)
  )
));
```

Keep the utility set small. If a rule appears twice, it belongs in a component class.

### 1.6 Component notes

- Tables: use `.table` with `--bs-table-border-color`. Do not use `.table-striped`.
- Cards: set `--bs-card-border-color` and remove any shadow.
- Buttons and inputs: 2px radius comes from `--bs-border-radius`. Never set a radius on the component.
- Focus ring: keep the Bootstrap 5 ring, but set `--bs-focus-ring-color` to a `--bs-primary` alpha token.

---

## 2. Bootstrap 4.6 (legacy)

Legacy screens only. Check the file before you edit it. If it loads `bootstrap.min.css` v4, keep the 4.6 class names.

| Function | Bootstrap 4.6 | Not Bootstrap 5 |
| --- | --- | --- |
| Close control | `.close` | ~~`.btn-close`~~ |
| Right align | `.text-right` | ~~`.text-end`~~ |
| Left align | `.text-left` | ~~`.text-start`~~ |
| Right margin | `.mr-2` | ~~`.me-2`~~ |
| Monospace | `.text-monospace` | ~~`.font-monospace`~~ |
| Form field group | `.form-group` | ~~`.mb-3`~~ |
| Screen-reader only | `.sr-only` | ~~`.visually-hidden`~~ |

Rules:

- Prefer utility classes. Write custom CSS only when no utility exists.
- Put custom CSS in a component file, and use tokens for every value.
- Override the Bootstrap variables with the `--bs-*` brand tokens. Do not fight the framework in each component.
- Use the 12-column grid, mobile first.

---

## 3. React + Tailwind v4 + shadcn/ui (prototypes)

- Define the tokens in `@theme` as oklch values, and map them to the same semantic role names used in `tokens.md`.
- Use the semantic class, not the raw ramp: `bg-surface-raised`, not `bg-neutral-100`.
- shadcn/ui components need three changes to match AquaDNA:
  1. Set the radius to 2px.
  2. Remove the shadow from Card, Input, and Table.
  3. Set the font to IBM Plex Sans, and add a `font-mono` utility for data.
- Charts: Recharts. Feed the palette from CSS variables. Do not hardcode series colours.
- Keep the prototype in one route per screen, so a research session can jump directly to a task.

---

## 4. Plain HTML/CSS

- One file. Put the token block in a `<style>` element at the top.
- Load IBM Plex from Google Fonts in the head.
- Use CSS Grid for the page frame and Flexbox inside a component.
- No build step and no framework.

---

## 5. Rules for every target

- Semantic HTML first: `<table>` for tabular data, `<button>` for an action, `<dl>` for a label-value pair.
- The visible focus ring is a requirement, not an option.
- Escape closes an overlay. Focus returns to the trigger.
- Test at 1280px and at 1920px. Field users also open the platform on a tablet at 1024px.
- Deliver a working example file with any new pattern.
- Make small, targeted edits. Correctness comes before speed.
