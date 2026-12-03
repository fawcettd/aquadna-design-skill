# Platform mapping

The design system is one system. The output changes with the target. Ask the user which target applies, or use the default below.

| Target | Use it for | Default |
| --- | --- | --- |
| **Bootstrap 5.3** | New AquaDNA work. This is the target stack. | Yes, unless the user names a legacy screen |
| **Bootstrap 4.6** | Legacy production screens, until the migration is complete | Only when the user says 4.6, or the file already loads 4.6 |
| **React + Bootstrap 5.3** | The product prototype (`fawcettd/krakenproto`) and new React screens | Yes, if the user says "prototype" or works in a React codebase |
| **React + Tailwind v4 + shadcn/ui** | Legacy only. The prototype keeps Tailwind for old shadcn-era parts. | Only with the owner's sign-off, and only when no Bootstrap part exists |
| **Plain HTML/CSS** | A single-file example, a pattern demonstration | On request |

State the target in your first sentence (AQ-PLT-03). Do not mix two targets in one file.

**If the target is not clear, ask.** A Bootstrap 5 class in a 4.6 file breaks silently.

---

## 1. Bootstrap 5.3 (target stack)

### 1.1 Setup — copy the starter

Start from `templates/bs5-starter.html`. It loads, in this order:

```html
<link rel="stylesheet" href="vendor/aquadna-bootstrap.min.css">   <!-- the AquaDNA build, never stock Bootstrap -->
<link rel="stylesheet" href="assets/tokens.css">
<link rel="stylesheet" href="assets/aquadna-bs5.css">
...
<script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/js/bootstrap.bundle.min.js"></script>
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

### 1.6 The Sass build (production) — the utilities are the API

Production compiles `assets/scss/aquadna-bootstrap.scss` in place of `bootstrap/scss/bootstrap.scss`. The skill ships the compiled result as `vendor/aquadna-bootstrap.min.css`, so prototypes and production use the same classes. Rebuild with `python3 -I scripts/build_scss.py --bootstrap <node_modules>`.

The file uses Bootstrap's Sass maps for three jobs:

| Job | What the build does |
| --- | --- |
| Set the AquaDNA values once | 2px radius, weights 400/500/600 (`fw-bold` is 600; `.display-*` 600, `.lead` 400), root 87.5% (14px), IBM Plex, no shadows or gradients, the brand colours for Bootstrap's colour functions |
| **Add** the utilities people would otherwise write CSS for | `.text-state-{compliant…missing}`, `.bg-state-*`, `.border-state-*`, `.bg-surface-{page,raised,sunken}`, `.font-tabular`, `.shadow-overlay`, `.fs-1`…`.fs-6` on the fluid type roles |
| **Remove** the utilities that break the rules | `.shadow`, `.shadow-sm`, `.shadow-lg`, `.rounded-1`…`.rounded-5`, `.fw-bold`, `.fw-bolder`, `.fw-light`, `.fw-lighter` are not generated |

A class that does not exist cannot be used. That is the strongest rule, because nobody has to remember it.

**Spacing.** Bootstrap's spacers are multiples of the 14px root: 3.5, 7, 14, 21, 42px. They are not on the AquaDNA 4px grid. The file has a switch, `$aq-spacers-on-grid`, that changes them to 4, 8, 12, 16, 24, 32, 48, 64px. It changes every `m-*`, `p-*`, and `gap-*` in the product, so it is an owner decision (GAP-060).

**Load order:** `aquadna-bootstrap.min.css`, then `tokens.css`, then `aquadna-bs5.css` (which maps Bootstrap to the semantic tokens at run time, for both themes).

**Changing the build** is a design-system change (AQ-GOV-03, `CONTRIBUTING.md`). Add a utility to the Sass map; never add a class in a screen.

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

## 3. React + Bootstrap 5.3 (the prototype)

The prototype (`fawcettd/krakenproto`) is React with Bootstrap 5.3. Its own rules are in `guidelines/Guidelines.md` there. They agree with this skill except where the gap log says otherwise.

- **Markup:** Bootstrap classes in `className`. The same classes as Section 1 and the same `.aq-*` component classes.
- **Styling order (AQ-TOK-05, AQ-GOV-03):** Bootstrap utility, then Bootstrap component, then library class. Never a new class, a `<style>` block, or `style={{}}` with a constant: stop and ask. `style={{}}` is only for values computed at run time (chart geometry, map coordinates, measured sizes, a library that needs a style object).
- **Bootstrap is compiled from Sass** in the prototype (`src/styles/bootstrap-custom.scss`). Replace that file with `assets/scss/aquadna-bootstrap.scss` (Section 1.6). Load `tokens.css` and `aquadna-bs5.css` after the compiled file, as in 1.1.
- **Root font size is 14px** in the prototype. The skill's fluid type tokens are calculated for a 14px root, so they are correct there. The skill sets the root with `html { font-size: 87.5% }`; the prototype uses a fixed `14px` (GAP-047).
- **Icons:** new work uses Material Symbols Sharp (AQ-ICN-01). The prototype still uses Lucide in 172 files (GAP-045). Do not mix the two sets in one component.
- **Charts (AQ-VIZ-07):** Highcharts. Apply the global palette (`highchartsDatavizTheme.ts`), and read state colours from the tokens. A chart never sets its own height: wrap it in `ChartSlot` with a floor class (`.chart-slot-min-<px>`). A test fails the build on a fixed chart height.
- **Tables:** TanStack Table for sorting and column visibility, with the `.table` markup and classes of Section 1.
- **Maps:** Leaflet and MapLibre. Marker and popup HTML is built only in central helper functions. Inline styles are allowed there and nowhere else in map code.
- **Toasts:** Sonner. For a success confirmation only (AQ-CMP-08).
- **Dark mode:** set `data-bs-theme="dark"` on `<html>`. The prototype also toggles the class `dark` for Tailwind and the chart palette. The skill tokens need only `data-bs-theme`.

Read the colours for a chart at run time, so that they follow the theme:

```js
const css = getComputedStyle(document.documentElement);
const series = [1, 2, 3, 4].map(i => css.getPropertyValue(`--dataviz-series-${i}`).trim());
const threshold = css.getPropertyValue('--chart-threshold').trim();
```

Re-read the values when `data-bs-theme` changes. Never connect a line across a gap: in Highcharts, keep `connectNulls: false` (the default) and send `null` for a missing value (AQ-ABS-02).

### 3.1 React + Tailwind (legacy)

Only for an existing Tailwind part. Point Tailwind at the CSS variables with `@theme inline` (for example `--color-surface-raised: var(--surface-raised);`). Never copy token values into Tailwind, and never use a raw palette class such as `bg-neutral-100` (AQ-TOK-02).

---

## 3.2 Blazor (.NET) — production

**Experimental library:** [`blazor/`](../../blazor/README.md) has `AquaDNA.Components` (0.2.0-experimental), a Razor Class Library that follows these rules: 28 components, including the alert, the modal, and the form controls, the `AqState` enum, bUnit tests that fail on drift from the Sass build and the approved CSS, and a sample app. Every use raises diagnostic AQDNA001 until a project opts in.

The CSS contract is the same as for Bootstrap 5.3 (Section 1): load `vendor/aquadna-bootstrap.min.css` (or compile `assets/scss/aquadna-bootstrap.scss` in the build), then `tokens.css`, then `aquadna-bs5.css`, in `App.razor` (or `_Host.cshtml`). Load the Bootstrap 5.3.8 JavaScript bundle once.

**Put the markup in Razor components, not in each page.** Make one Razor Class Library (for example `AquaDNA.Components`). Each component writes the exact markup in `components.md`. Page developers use typed parameters and never type a design-system class:

```razor
@* StatusBadge.razor — the state decides the class, the icon, and the colour (AQ-CMP-05) *@
<span class="badge badge-state-@StateClass" @attributes="Attributes">
  <span class="aq-icon" aria-hidden="true">@Icon</span>@ChildContent
</span>

@code {
  [Parameter, EditorRequired] public AqState State { get; set; }
  [Parameter, EditorRequired] public RenderFragment ChildContent { get; set; } = default!;
  [Parameter(CaptureUnmatchedValues = true)] public Dictionary<string, object>? Attributes { get; set; }

  string StateClass => State.ToString().ToLowerInvariant();
  string Icon => State switch {
    AqState.Compliant => "check_circle", AqState.Warning => "warning", AqState.Breach => "error",
    AqState.Info => "info", AqState.Modelled => "function", AqState.Excluded => "block",
    AqState.Inactive => "power_settings_new", _ => "help" };
}
```

```razor
<StatusBadge State="AqState.Breach">Breach</StatusBadge>
```

`AqState` has one value for each entry in `$aq-states` (`aquadna-bootstrap.scss`). Add a state in the Sass list and in the enum in the same change.

**Rules for Blazor**

- **No CSS isolation.** Do not add `.razor.css` files. They make component CSS outside the Sass build and the lint (AQ-GOV-03, AQ-CSS-01). Style with Bootstrap utilities, the AquaDNA utilities, and the classes in `aquadna-bs5.css` only.
- **Layout from the page, look from the component.** A component can accept extra attributes (`CaptureUnmatchedValues`) for `id`, `aria-*`, `data-*`, and layout utilities such as `ms-2`. It never accepts colours, sizes, or `style`.
- **One component per library part.** Wrap the Bootstrap component with the AquaDNA variant, for example `<NavShell>`/`<NavShellLink>` for `.nav.nav-shell`, `<FilterChip OnRemove="…">` for `.badge.badge-chip`, `<AuditLog>` for `.list-group-audit`, `<LoadingBar>` for `.progress-indeterminate`. A new component needs approval first (AQ-GOV-03).
- **Bootstrap JavaScript.** Blazor re-renders the DOM. Create tooltips and popovers with JS interop in `OnAfterRenderAsync`, and dispose them in `DisposeAsync`. Prefer `data-bs-*` attributes for modals and dropdowns that Blazor does not re-render.
- **A third-party Blazor UI kit** is allowed only if it writes Bootstrap 5.3 markup that takes the AquaDNA classes. It must not bring its own CSS.
- **Forms:** validate with the model (`[Required]` and `DataAnnotationsValidator`), not the browser. The controls mark a required field with `aria-required="true"`, so the AquaDNA error below the control shows, not the browser's pop-up.
- **Lint the Razor files.** `scripts/lint.py` checks `.razor` and `.cshtml` files. In CI, run it with `--baseline`, so that old markup is recorded and new drift fails the build.

---

## 3.3 Any other stack

Read `docs/architecture.md` first. In short:

- **With CSS:** load `assets/tokens.css` and use the semantic custom properties. `data-bs-theme="dark"` on an ancestor switches the theme.
- **With a token pipeline** (Style Dictionary, a Tailwind config, iOS, Android): use `dist/tokens.light.json` and `dist/tokens.dark.json` (W3C Design Tokens). Semantic roles are aliases to primitives, and every token has its CSS name in `$extensions`. Do not copy values by hand.
- **With Tailwind:** point the theme at the CSS variables (Section 3.1), or generate the theme from the DTCG files.
- **On Bootstrap with another framework** (React, Vue, Svelte): load the three CSS files; the class names in `components.md` are the API.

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
