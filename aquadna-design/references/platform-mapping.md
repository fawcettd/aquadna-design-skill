# Platform mapping

The design system is one system. The output changes with the target. Ask the user which target applies, or use the default below.

| Target | Use it for | Default |
| --- | --- | --- |
| **Bootstrap 5.3** | New AquaDNA work. This is the target stack. | Yes, unless the user names a legacy screen |
| **Bootstrap 4.6** | Legacy production screens, until the migration is complete | Only when the user says 4.6, or the file already loads 4.6 |
| **React + Tailwind v4 + shadcn/ui** | Prototypes for research and demonstration | Yes, if the user says "React prototype" |
| **Plain HTML/CSS** | A single-file example, a pattern demonstration | On request |

State the target in your first sentence (AQ-PLT-03). Do not mix two targets in one file.

**If the target is not clear, ask.** A Bootstrap 5 class in a 4.6 file breaks silently.

---

## 1. Bootstrap 5.3 (target stack)

### 1.1 Setup — copy the starter

Start from `templates/bs5-starter.html`. It loads, in this order:

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css">
<link rel="stylesheet" href="assets/tokens.css">
<link rel="stylesheet" href="assets/aquadna-bs5.css">
...
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
```

**The order matters.** `aquadna-bs5.css` must load after Bootstrap, because both declare the same variables with the same specificity. The later file wins.

Do not write your own `--bs-*` mapping. `aquadna-bs5.css` holds the complete mapping, for both themes. If a Bootstrap component looks wrong, fix the mapping in that file (see `CONTRIBUTING.md`), not in the screen.

### 1.2 What `aquadna-bs5.css` does, and why

| Problem | What the file does |
| --- | --- |
| A custom property resolves where it is declared. A mapping on `:root` only keeps the light value inside a dark panel. | It declares the mapping on `:root, [data-bs-theme="light"], [data-bs-theme="dark"]`. |
| Bootstrap's own `[data-bs-theme=dark]` rule overrides an earlier mapping. | It loads later, with the same selector. |
| `.btn-primary`, `.form-check-input:checked`, `.pagination` use hex values compiled from Sass. Changing `--bs-primary` does not change them. | It sets the component variables (`--bs-btn-bg`, and others) for each component to semantic tokens. |
| Utilities such as `.text-primary` and `.bg-success` read `--bs-*-rgb` triplets. A triplet cannot come from `var()`. | `scripts/build_theme.py` writes the triplets for each theme from `tokens.css`. |
| Bootstrap uses weight 700, radius 6px, and a blue focus glow. | It sets 600, 2px, and a 2px outline. |

### 1.3 Colour modes

```html
<html lang="en-GB" data-bs-theme="light">   <!-- or "dark" -->
```

Set `data-bs-theme="dark"` on one container to show a dark panel in a light page. Do not write any dark-theme CSS in a screen.

### 1.4 Class names that changed from 4.6

| Function | Bootstrap 5 | Bootstrap 4.6 |
| --- | --- | --- |
| Close control | `.btn-close` | `.close` |
| Right / left align | `.text-end` / `.text-start` | `.text-right` / `.text-left` |
| Right / left margin | `.me-2` / `.ms-2` | `.mr-2` / `.ml-2` |
| Monospace | `.font-monospace` | `.text-monospace` |
| Form field group | `.mb-3` | `.form-group` |
| Select control | `.form-select` | `.custom-select` |
| Checkbox and radio | `.form-check` | `.custom-control` |
| Screen-reader only | `.visually-hidden` | `.sr-only` |
| Plugin attribute | `data-bs-toggle` | `data-toggle` |
| Badge shape | `.rounded-pill` | `.badge-pill` |
| Grid gutter | `.g-3` on the row | manual padding |

Bootstrap 5 removes `.form-row`, `.media`, `.jumbotron`, and `.card-deck`. `scripts/lint.py` finds these (AQ-PLT-01).

### 1.5 Behaviour

- No jQuery. Use the native API: `new bootstrap.Modal(el)`, `bootstrap.Tooltip.getOrCreateInstance(el)`.
- Tooltips and popovers are opt-in. Initialise them once:
  ```js
  document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(el => bootstrap.Tooltip.getOrCreateInstance(el));
  ```
- Do not use floating labels for measured values. A static label reads better in a dense form.

### 1.6 Sass builds (production)

A production build can compile Bootstrap from Sass. Then also set the Sass variables, so that the compiled values agree with the tokens:

```scss
$enable-shadows: false;
$enable-gradients: false;
$border-radius: 2px;  $border-radius-sm: 2px;  $border-radius-lg: 2px;
$font-weight-bold: 600;
@import "bootstrap/scss/bootstrap";
```

Then load `tokens.css` and `aquadna-bs5.css` after the compiled file, as in 1.1. Do not put AquaDNA colours into Sass variables. Sass cannot read CSS variables, and the dark theme would break.

---

## 2. Bootstrap 4.6 (legacy)

Legacy screens only. Check the file before you edit it. If it loads Bootstrap 4, keep the 4.6 class names (AQ-PLT-02).

**Bootstrap 4.6 does not theme with CSS variables.** It defines `--primary` and others, but its components do not read them. All component colours are compiled from Sass. So:

- `tokens.css` works (it is plain CSS). Load it.
- `aquadna-bs5.css` does **not** work with 4.6. Do not load it.
- To make a component use a token, write a small override in the screen's component CSS, with the token:
  ```css
  .btn-primary { background-color: var(--action-primary); border-color: var(--action-primary); color: var(--text-on-action); }
  .btn-primary:hover { background-color: var(--action-primary-hover); border-color: var(--action-primary-hover); }
  ```
- A full 4.6 theme file is a gap (GAP-010).

| Function | Bootstrap 4.6 | Not Bootstrap 5 |
| --- | --- | --- |
| Close control | `.close` | ~~`.btn-close`~~ |
| Right align | `.text-right` | ~~`.text-end`~~ |
| Right margin | `.mr-2` | ~~`.me-2`~~ |
| Monospace | `.text-monospace` | ~~`.font-monospace`~~ |
| Form field group | `.form-group` | ~~`.mb-3`~~ |
| Screen-reader only | `.sr-only` | ~~`.visually-hidden`~~ |

---

## 3. React + Tailwind v4 + shadcn/ui (prototypes)

**Do not copy the token values into Tailwind.** Point Tailwind at the CSS variables. Then the two themes and the values stay the same as in Bootstrap.

```css
/* app.css */
@import "tailwindcss";
@import "./tokens.css";              /* copy of assets/tokens.css */

@custom-variant dark (&:where([data-bs-theme="dark"], [data-bs-theme="dark"] *));

@theme inline {
  --font-sans: var(--font-sans);
  --font-mono: var(--font-mono);
  --radius-sm: var(--radius);  --radius-md: var(--radius);  --radius-lg: var(--radius);

  --color-text-primary:   var(--text-primary);
  --color-text-secondary: var(--text-secondary);
  --color-text-tertiary:  var(--text-tertiary);
  --color-surface-page:   var(--surface-page);
  --color-surface-raised: var(--surface-raised);
  --color-surface-sunken: var(--surface-sunken);
  --color-border-subtle:  var(--border-subtle);
  --color-border-strong:  var(--border-strong);
  --color-action-primary: var(--action-primary);
  --color-state-breach:       var(--state-breach);
  --color-state-breach-text:  var(--state-breach-text);
  --color-state-breach-bg:    var(--state-breach-bg);
  /* ...the same for each state */
}
```

Then use the semantic class: `bg-surface-raised text-text-primary border-border-subtle`. Never `bg-neutral-100` or `text-red-600` (AQ-TOK-02).

shadcn/ui needs these changes:

1. `--radius` is already 2px through the theme.
2. Remove `shadow-*` from Card, Input, Select, and Table. Keep a shadow on Popover, DropdownMenu, Dialog: `shadow-[var(--shadow-overlay)]`.
3. Map the shadcn variables (`--background`, `--foreground`, `--primary`, `--border`, `--ring`, `--destructive`) to the AquaDNA semantic tokens, in the same file.
4. Icons: use Material Symbols, not lucide-react (AQ-ICN-01).

Charts (Recharts): read the colours at run time, so that they follow the theme.

```js
const css = getComputedStyle(document.documentElement);
const series = [1, 2, 3, 4].map(i => css.getPropertyValue(`--dataviz-series-${i}`).trim());
const threshold = css.getPropertyValue('--chart-threshold').trim();
```

Re-read the values when `data-bs-theme` changes. Use `connectNulls={false}` so that a gap breaks the line (AQ-ABS-02).

Keep one route per screen, so a research session can jump directly to a task.

---

## 4. Plain HTML/CSS

- One file. Link `tokens.css`, or paste it into a `<style>` element at the top.
- Load IBM Plex and Material Symbols from Google Fonts in the head.
- Without Bootstrap, the `.aq-*` classes in `aquadna-bs5.css` still work, except where they set a `--bs-*` variable. Prefer the Bootstrap 5 starter.
- CSS Grid for the page frame. Flexbox inside a component.

---

## 5. Rules for every target

- Semantic HTML first: `<table>` for tabular data, `<button>` for an action, `<dl>` for label-value pairs.
- The visible focus ring is a requirement (AQ-A11Y-02).
- Escape closes an overlay. Focus returns to the trigger (AQ-A11Y-06).
- Test at 1024px, 1280px, and 1920px (AQ-LAY-05).
- Run `scripts/lint.py` on the output.
- Make small, targeted edits. Correctness comes before speed.
