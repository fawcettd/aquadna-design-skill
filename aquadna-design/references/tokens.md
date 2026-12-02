# Tokens

Exact values for the AquaDNA design system. All values are defined in `assets/tokens.css`. This file explains how to select them. Do not copy a value from this file into a component. Use the token name.

**Where these foundations come from.** The AquaDNA and Flood Intelligence design teams devised these foundations together, to give both products a strong shared foundation built on the Jacobs brand: the same primitive colour ramps, taken from the Jacobs brand colours, and the same typefaces, IBM Plex Sans and IBM Plex Mono. Each product then builds its own semantic layer and components on these shared primitives. The two teams continue to develop them together, through the Jacobs Experience Library (AQ-GOV-02). A change to a shared foundation is agreed by both teams; a product-only need is recorded in the gap log.

## 0. Token architecture

### 0.1 The layers

| Layer | What it holds | Example | File | Who changes it |
| --- | --- | --- | --- | --- |
| 1. Primitive | Raw values from the Jacobs Experience Library | `--ui-green-700: #27B17B` | `assets/tokens.css`, first block (Figma export) | The Experience Library owners (AquaDNA and Flood). Never by hand. |
| 1b. Foundation | Space, radius, type steps, shell sizes | `--space-4: 16px`, `--radius: 2px` | `assets/tokens.css`, FOUNDATION block | The AquaDNA design owner |
| 2. Semantic | A decision: what a value means | `--state-compliant: var(--brand-green-p1)` | `assets/tokens.css`, LAYER 2 blocks (light and dark) | The AquaDNA design owner, after a request (0.3) |
| 3. Component | Bootstrap and `.aq-*` variables mapped to Layer 2 | `--bs-body-color: var(--text-primary)` | `assets/aquadna-bs5.css` | The AquaDNA design owner |

The flow is one-way: **primitive → semantic → component → utility class → screen.** Each layer references only the layer above it.

- A semantic token references a primitive (or a `color-mix()` of primitives). It never holds a hex value.
- A component references Layer 1b, 2, or 3. It never references a colour primitive (AQ-TOK-02).
- A screen uses Bootstrap utilities and library classes. It references no token directly (AQ-TOK-05).

A primitive is a value. A semantic token is a decision. If you use `--ui-red-700` in a badge, the next person cannot tell if that red means "breach" or "delete".

### 0.2 Naming

```
--{group}-{role}[-{variant}][-{suffix}]

--text-secondary            group text, role secondary
--surface-nav-hover         group surface, role nav, variant hover
--state-breach-text         group state, role breach, suffix text
--action-primary-mark       group action, role primary, suffix mark
```

| Part | Values |
| --- | --- |
| Group | `text`, `surface`, `border`, `action`, `state`, `chart`, `dataviz`, `pattern`, `shadow` |
| Role | The meaning: `primary`, `nav`, `breach`, `threshold`. Never the colour (`blue`) or the value (`16`). |
| Variant | An interaction or a place: `hover`, `active`, `nav` |
| Suffix | For colours that are used in more than one way: `-text` (4.5:1), `-mark` or none (3:1), `-bg` (a fill) |

### 0.3 Workflow: a new semantic token

A new token is a design-system change. An agent stops and asks first (AQ-GOV-03).

1. **Look for an existing token.** Search `assets/tokens.css` and Section 3.2. Most needs are an existing role used in a new place. If one fits, use it, and stop here.
2. **Write the request** (`SKILL.md` Section 7.2). In `Proposal`, give the name (0.2), the meaning in one sentence, the light value, and the dark value, both as primitives.
3. **Decide where it belongs.** If other Jacobs products need it too (for example a neutral surface), it goes to the Jacobs Experience Library, and both teams agree (AQ-GOV-02). If only AquaDNA needs it, it goes to the semantic layer here.
4. **Get approval** from the AquaDNA design owner. Record the decision in `docs/decisions.md`.
5. **Add the token** to both LAYER 2 blocks in `assets/tokens.css` (light and dark), next to its group (AQ-TOK-04). For a state, add all three: `--state-X`, `--state-X-text`, `--state-X-bg`.
6. **Connect it, if needed.** For Bootstrap, map it in `assets/aquadna-bs5.css`, and run `scripts/build_theme.py` for the `-rgb` triplet. For a utility class, add it to the Sass map in `assets/scss/aquadna-bootstrap.scss`, and run `scripts/build_scss.py`.
7. **Check it.** Add a contrast pair to `scripts/check_tokens.py` and run it (text 4.5:1, marks 3:1, in both themes). Run `scripts/lint.py`.
8. **Show it.** Add it to the library (`library.src.html`), run `scripts/build_library.py`, add a CHANGELOG entry, and close the gap if there is one.

**Example.** The team wants subdued alerts to look different from active alerts.
1. Look: `--state-inactive` already means "present, but not active". A subdued alert uses `aq-badge-inactive`. No new token. Stop.
2. If the review shows that subdued must differ from inactive (for example, an operator must tell them apart in a list), request `--state-subdued`, `--state-subdued-text`, and `--state-subdued-bg`, with light and dark primitives, then follow steps 3 to 8.

### 0.4 Never

- A hex value, or a primitive, in a component or a screen.
- A token named after a colour or a size (`--blue-text`, `--space-big`).
- A token with a value for one theme only.
- A token for one screen. Ask for a library class or a utility instead.

### 0.5 Old names

 The prototype names the same primitives `--color-ui-*` and `--color-brand-*-pN-*`. `assets/compat-prototype.css` aliases them to the canonical names, and `scripts/token_aliases.py --rename` changes them in code. New code uses the canonical names only. The plan is in `docs/token-adoption.md` (GAP-031).

---

## 1. Fonts and icons

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;600&family=IBM+Plex+Sans:wght@400;600&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Material+Symbols+Sharp:opsz,wght,FILL,GRAD@20..24,400,0..1,0&display=block">
```

| Token | Value |
| --- | --- |
| `--font-sans` | IBM Plex Sans, then system fonts |
| `--font-mono` | IBM Plex Mono, then system monospace |
| `--font-icon` | Material Symbols Sharp |

Use `display=block` for the icon font. With `swap`, the icon name shows as text while the font loads.

---

## 2. Type scale (AQ-TYP-02)

### 2.1 Fluid steps

The scale is fluid. Each step grows smoothly between a 320px and a 1440px viewport. It was designed with [Utopia](https://utopia.fyi/type/calculator?c=320,14,1.125,1440,14,1.2,5,2,1200-992-768-576): 14px base at both ends, ratio 1.125 at 320px and 1.2 at 1440px.

**The rem values are for a 14px root**, as in the prototype. `aquadna-bs5.css` sets `html { font-size: 87.5% }` (14px, and it keeps the user's browser text-size setting). Utopia's own output assumes a 16px root, so do not paste it. `scripts/type_scale.py` calculates and checks the values.

| Step | At 320px | At 1440px | Use |
| --- | --- | --- | --- |
| `--step--2` | 11.06px | 9.72px | **Not for text.** Below 12px at every width. |
| `--step--1` | 12.44px | 11.67px | Only through `--font-size-small`, which adds a 12px floor |
| `--step-0` | 14px | 14px | Body, label, button, data |
| `--step-1` | 15.75px | 16.80px | Card and modal title |
| `--step-2` | 17.72px | 20.16px | Subsection title |
| `--step-3` | 19.93px | 24.19px | Section title |
| `--step-4` | 22.43px | 29.03px | Page title |
| `--step-5` | 25.23px | 34.84px | Primary value (display) |
| `--step-6`, `--step-7` | 28.4 / 31.9px | 41.8 / 50.2px | **Brand pages only** (AQ-BRD-01) |

The small steps get smaller as the screen gets wider, because the ratio grows. That is why small text uses `--font-size-small: max(12px, var(--step--1))` (AQ-TYP-05).

### 2.2 Roles

Use a role token, not a step, in a component. Then a change to the mapping changes every component in one place.

| Role | Class | Size token | Line height | Weight | Family |
| --- | --- | --- | --- | --- | --- |
| Page title | `.aq-h1`, `h1`, `.aq-page-title` | `--font-size-h1` (step 4) | 1.2 | 600 | Sans |
| Display | `.aq-display`, `.aq-stat-value` | `--font-size-display` (step 5) | 1.2 | 600 | Mono |
| Section title | `.aq-h2`, `h2` | `--font-size-h2` (step 3) | 1.3 | 600 | Sans |
| Subsection title | `.aq-h3`, `h3` | `--font-size-h3` (step 2) | 1.3 | 600 | Sans |
| Card title | `.aq-card-title`, `h4`-`h6`, card header titles, `.modal-title` | `--font-size-card-title` (step 1) | 1.4 | 600 | Sans |
| Body | `.aq-body` | `--font-size-body` (step 0) | 1.5 | 400 | Sans |
| Label | `.aq-label`, `.form-label` | `--font-size-label` (step 0) | 1.4 | 500 | Sans |
| Button | `.btn` | `--font-size-body` (step 0) | 1.5 | 500 | Sans |
| Data | `.aq-data`, `.aq-num`, `.font-monospace` | `--font-size-body` (step 0) | 1.5 | 400 | Mono |
| Table | `.table` (every cell) | `--font-size-table` (small) | 1.5 | 400, header 600 | Mono |
| Meta | `.aq-meta-text`, `.aq-stat-label`, `dt` | `--font-size-caption` (small) | 1.4 | 500 | Sans |
| Caption | `.aq-caption`, `.aq-provenance`, `.form-text` | `--font-size-caption` (small) | 1.4 | 400 | Sans or Mono |
| Badge | `.aq-badge` | `--font-size-caption` (small) | 1 | 500 | inherits (pill) |

Weights are 400, 500, and 600 (AQ-TYP-03). Never below 12px (AQ-TYP-05). A fixed font size (px or rem) in a component is a lint warning (AQ-TYP-02).

**Known differences:** the prototype still uses fixed sizes and a fixed 14px root (GAP-047). Some prototype pages render titles differently from its own tokens (GAP-044).

### 2.3 Brand typeface

Jacobs Chronos is the parent brand typeface, for splash, sign-in, start pages, and marketing only (AQ-BRD-01). See `assets/brand.css` and SKILL.md 3.10.

| Token | Faces |
| --- | --- |
| `--font-brand` | Jacobs Chronos Bold, Bold Italic (700). Fallback IBM Plex Sans. |
| `--font-brand-condensed` | Jacobs Chronos Cd Bold, Cd Bold Italic (700), Cd Italic (400). Fallback IBM Plex Sans. |

---

## 3. Colour tokens

### 3.1 Primitive namespaces — read only

Two families. They come from the Figma export. Do not edit them by hand.

**Brand** — `--brand-core-*`, `--brand-neutral-n1` to `n6`, and six hues at `p1` to `p4`. **The brand blues are not on the UI blue ramp.** `--brand-blue-p1` (#231EDC) is the action colour.

**UI** — 12-stop ramps for interface work. Low stops are light. High stops are dark. **Exception:** the yellow ramp ends in orange-brown (`--ui-yellow-1200` is #C05C27), not in a dark colour. Do not use yellow 1100-1200 as a dark-theme fill.

| Namespace | Stops |
| --- | --- |
| `--ui-light-neutral-*` | 100-1200 |
| `--ui-dark-neutral-*` | n100, 0, 100-1200 |
| `--ui-blue-*`, `green`, `red`, `orange`, `yellow`, `purple` | 100-1200 |

**Alpha ramps.** The name states the surface the alpha sits on, not the colour of the alpha.

| Namespace | Contains | Put it on |
| --- | --- | --- |
| `--ui-light-neutral-alpha-*` | White at 4% to 72% | A **dark** surface |
| `--ui-dark-neutral-alpha-*` | Black at 4% to 72% | A **light** surface |

### 3.2 Semantic roles — use these

Every role has a value for the light theme and for the dark theme. A component that uses only these names needs no dark-theme code.

| Group | Tokens |
| --- | --- |
| Text | `--text-primary`, `--text-secondary`, `--text-disabled`, `--text-inverse`, `--text-on-action` (on danger), `--text-on-primary` (on the primary fill), `--text-on-nav` |
| Surface | `--surface-page`, `--surface-raised`, `--surface-sunken`, `--surface-hover`, `--surface-active`, `--surface-inverse`, `--surface-nav`, `--surface-nav-hover` |
| Border | `--border-subtle`, `--border-strong`, `--border-focus` |
| Action | `--action-primary` (+ `-hover`, `-active`, `-text`, `-mark`, `-bg`), `--action-danger` (+ `-hover`, `-active`), `--action-info` |
| State | `--state-X`, `--state-X-text`, `--state-X-bg` for X = `compliant`, `warning`, `breach`, `info`, `modelled`, `excluded`, `missing`, `unknown`, `inactive` |
| Chart | `--chart-grid`, `--chart-axis`, `--chart-label`, `--chart-threshold`, `--chart-modelled`, `--chart-excluded`, `--chart-gap-band`, `--dataviz-series-1` to `6`, `--dataviz-midpoint` |
| Pattern | `--pattern-missing` |
| Elevation | `--shadow-overlay` |

### 3.3 The three state suffixes

| Suffix | Use for | Contrast target |
| --- | --- | --- |
| `--state-X` | A mark: an icon, a badge border, a left rule, a chart mark | 3:1 on `--surface-raised` |
| `--state-X-text` | Text in the state colour: a value, a badge label | 4.5:1 on the page, on raised, and on `--state-X-bg` |
| `--state-X-bg` | A fill behind `--state-X-text`: a badge, an alert | — |

**Example.** A breach value in a table: `class="aq-num text-state-breach"` (uses `--state-breach-text`). A breach badge: `aq-badge aq-badge-breach` (fill `-bg`, text `-text`, border and icon `--state-breach`).

### 3.4 `-text`, `-mark`, and the fill of an action

`--action-primary` is a fill (a button, the active navigation item). Put `--text-on-primary` on it: white in the light theme, dark in the dark theme, because **the dark-theme primary is purple** (`--ui-purple-500`), as in the prototype. Do not use the fill as text. Use `--action-primary-text` for a link, and `--action-primary-mark` for a thin rule (active tab, selected row, active navigation item). In the dark theme the three values are different.

### 3.5 Brand colours in Bootstrap

`assets/aquadna-bs5.css` maps the Bootstrap theme colours to the semantic roles, in both themes:

| Bootstrap | Semantic role | Light value |
| --- | --- | --- |
| `--bs-primary` | `--action-primary` | brand blue p1 (dark theme: UI purple 500) |
| `--bs-success` | `--state-compliant` | brand green p1 |
| `--bs-danger` | `--state-breach` | brand red p1 |
| `--bs-warning` | `--state-warning` | UI orange 800 |
| `--bs-info` | `--state-info` | UI blue 900 |
| `--bs-secondary` | `--text-secondary` | light neutral 1100 |

The `--bs-*-rgb` triplets are generated by `scripts/build_theme.py`. Never edit them by hand.

---

## 4. Space, shape, focus, layers

| Token | Value | Use |
| --- | --- | --- |
| `--space-1` / `-2` | 4px / 8px | One fact: value and unit, icon and label |
| `--space-3` / `-4` | 12px / 16px | Same group: form fields, rows, stat cards |
| `--space-6` / `-8` | 24px / 32px | New group: section breaks, panel gaps |
| `--space-12` / `-16` | 48px / 64px | New context: page header to workspace |
| `--radius` | 2px | Every surface and control |
| `--radius-pill` | 999px | Status badge and switch only |
| `--border-width` | 1px | All borders |
| `--border-width-emphasis` | 2px | Selected row, excluded cell, active tab and navigation |
| `--focus-ring-width` / `-offset` | 2px / 2px | Focus outline |
| `--control-height` / `-sm` | 32px / 24px | Buttons, inputs, selects |
| `--table-row-height` / `-dense` | 36px / 28px | Table rows |
| `--z-dropdown` ... `--z-toast` | 1000 ... 1090 | The same order as Bootstrap 5.3 |

---

## 5. Patterns

Two patterns only (AQ-SHP-03).

| Token | Use | Light | Dark |
| --- | --- | --- | --- |
| `--pattern-dots` + `--pattern-dots-size` on `--surface-page-dots` | The main container's page background (AQ-LAY-07). From the prototype's `.hub-solid-bg`. | 1px dot, black 8%, 12px grid, on light neutral 200 | 1px dot, white 4%, on dark neutral n100 |
| `--pattern-missing` | Missing data (AQ-ABS) | hatch on `--state-missing-bg` | the same, dark values |

The prototype's dark dot is white at 6%. The nearest primitive is 4% (GAP-056).

## 5a. Elevation and motion

`--shadow-overlay` is for a modal, a dropdown, a popover, and a toast. Nothing else (AQ-SHP-02). A sticky table header uses its bottom border, not a shadow.

| Token | Value |
| --- | --- |
| `--motion-fast` | 120ms: hover, focus, colour change |
| `--motion-base` | 200ms: open and close of an overlay or a panel |
| `--motion-ease` | `cubic-bezier(0.2, 0, 0, 1)` (ease-out) |

---

## 6. Data visualisation ramps

All ramps are in `assets/tokens.css`. Every value chains to a UI primitive. Never write a chart colour by hand.

**Select a ramp by the data type. Do not select by preference (AQ-VIZ-01).**

| Data type | Ramp | Use |
| --- | --- | --- |
| Named things, no order | `--dataviz-series-1` to `6` | Assets, sites, channels, storm events. Theme-aware: the dark theme uses the `cat6light` values. |
| Named things, raw palette | `--dataviz-cat6-*`, `cat8-*`, `cat6light-*` | Only when you need the Figma order. Prefer `series`. |
| Named things behind a mark | `--dataviz-cat6dark-*`, `--dataviz-pastel6-*` | Dark: text on a fill. Pastel: a background band. |
| One measure, low to high | `--dataviz-seqBlue5-*`, `seqGreen5`, `seqPurple5`, `seqOrange5`, `seqRed5` (and the `9` versions) | Rainfall depth, flow rate, spill duration |
| One measure, wide range | `--dataviz-blueGreen-*`, `yellowBlue`, `purpleGold`, `greenPurple`, `blueOrange`, `tealRed`, `purpleOrange` | Use when 5 steps do not separate enough |
| Difference from a baseline | `--dataviz-divBlueRed-*`, `divGreenRed`, `divBlueOrange`, `divPurpleGreen`, `divOrangeBlue` | Above or below a permit limit, year against year |
| Graded compliance | `--dataviz-rag3-*`, `rag5`, `rag7`, `rag9` | Pass to fail. The ramp size equals the band count of the regulation. |

### 6.0 Dark theme

Every ramp has dark-theme values in `tokens.css`, copied from the prototype (`src/styles/dataviz.css`, `.dark` block) and mapped back to the primitives. Use the same token names in both themes.

### 6.0a Named chart colours and severity

From the prototype (`datavizPalette.ts`). Use them in a chart whose colours have fixed meanings. They are not for UI state: a badge or a value uses `--state-*`.

| Tokens | Maps to |
| --- | --- |
| `--dataviz-semantic-success`, `-caution`, `-danger` | `rag3` 1 to 3 |
| `--dataviz-semantic-excellent`, `-good`, `-moderate`, `-poor`, `-critical` | `rag5` 1 to 5 |
| `--dataviz-semantic-blue`, `-green`, `-amber`, `-red`, `-purple`, `-orange`, `-cyan`, `-navy` | `cat8` 1 to 8 |
| `--dataviz-severity-low`, `-moderate`, `-high`, `-critical` | `rag5` 1, 3, 4, 5 (severity heatmap) |

The library shows every palette, with the prototype's name for each colour.

### 6.1 Rules

- **Series:** 6 maximum. Above 6, group the rest as "Other". Do not use `cat8` because you have 8 series. Ask first if 8 series belong on one chart.
- **Series and state (AQ-VIZ-05):** series 5 is green and series 6 is red. They read as "compliant" and "breach". On a chart with a threshold or a state, use series 1 to 4 only.
- **Sequential:** pick the 5-step ramp first. Move to 9 steps only if a user must read a value from the colour.
- **Diverging:** step 5 is the neutral midpoint. In the dark theme, step 5 changes to `--dataviz-midpoint`. Keep the midpoint on the baseline.
- **RAG:** the ramp size equals the band count. Do not map a 5-band standard onto `rag7`.
- **Never mix families in one chart.**
- **Known contrast gap:** series 3 (yellow) and series 5 (green) are below 3:1 on a light surface. Always add a direct label or a shape (GAP-012).

### 6.2 Every chart

| Element | Token | Pattern |
| --- | --- | --- |
| Grid lines | `--chart-grid` | 1px solid, below the data |
| Axis line | `--chart-axis` | 1px solid |
| Axis labels, tooltips, legend | `--chart-label`, Mono | — |
| Measured series | `--dataviz-series-N` | solid, `--chart-stroke-width` |
| Modelled series | `--chart-modelled` | dash `--chart-dash-modelled` (2 3) |
| Threshold | `--chart-threshold` | dash `--chart-dash-threshold` (6 3), with a text label and the unit |
| Excluded point | `--chart-excluded` | hollow circle, fill `--surface-raised` |
| Missing data | `--chart-gap-band` + `--state-missing` hatch | the line breaks |

### 6.2a Chart sizing tokens (AQ-VIZ-08 to AQ-VIZ-11)

| Token | Value | Use |
| --- | --- | --- |
| `--chart-plot-min` | 240px | The floor, on the plot area only |
| `--chart-stack-gap` | 8px | Space between stacked charts |
| `--chart-axis-label-width` | 56px | Fixed value-axis label width, so stacked plots line up |
| `--chart-time-axis-height` | 24px | Time labels, on the bottom chart only (added below its floor) |
| `--chart-slot-collapsed` | 48px | A collapsed chart while another is maximised |
| `--chart-height-unbounded` | `clamp(320px, 60vh, 720px)` | One chart on a normal scrolling page |
| `--chart-stack-max` | 4 | Maximum charts in a stack (enforce in code) |

### 6.3 Non-colour encoding (AQ-VIZ-06)

From the prototype (`src/app/lib/datavizAccessibility.ts`). Series N always gets item N of each list, so a series stays the same in greyscale and for colour-blind users.

| Series | Dash token | Dash | Marker | Fill pattern |
| --- | --- | --- | --- | --- |
| 1 | `--chart-dash-series-1` | solid | circle | solid |
| 2 | `--chart-dash-series-2` | 8 4 | square | diagonal |
| 3 | `--chart-dash-series-3` | 2 3 | triangle | dots |
| 4 | `--chart-dash-series-4` | 10 3 2 3 | diamond | horizontal |
| 5 | `--chart-dash-series-5` | 14 4 | cross | crosshatch |
| 6 | `--chart-dash-series-6` | 4 4 | star | reverse diagonal |

**Known conflict (GAP-030):** series 3's dash (2 3) is the same as the modelled-data dash. On a chart that shows modelled data, give series 3 its marker, not its dash.

The SVG classes for each element are in `assets/aquadna-bs5.css`, Section 15. The library shows a complete hydrograph.
