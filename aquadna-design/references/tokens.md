# Tokens

Exact values for the AquaDNA design system. Read this file before you write any CSS.

**The token architecture has three layers.**

| Layer | Example | Where |
| --- | --- | --- |
| 1. Primitive | `--ui-green-700: #27B17B` | `assets/tokens.css` |
| 2. Semantic | `--state-compliant: var(--brand-green-p1)` | `assets/tokens.css`, second block |
| 3. Component | `--bs-body-color: var(--text-primary)` | `references/platform-mapping.md` |

**A component references Layer 2 or Layer 3. A component never references Layer 1.**

A primitive is a value. A semantic token is a decision. If you use `--ui-red-700` in a badge, the next person cannot tell if that red means "breach" or "delete". Use `--state-breach`.

Copy `assets/tokens.css` into any prototype. This file lists only the parts you must decide with.

---

## 1. Fonts

Load from Google Fonts, or use the local copies if the project has them.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;600&family=IBM+Plex+Mono:wght@400;600&display=swap" rel="stylesheet">
```

```css
--bs-font-sans-serif: "IBM Plex Sans", system-ui, sans-serif;
--bs-font-monospace: "IBM Plex Mono", "SFMono-Regular", monospace;
```

Use Mono for every value that a user can compare, copy, sort, or cite.

---

## 2. Type scale

| Role | Size | Line height | Weight | Family |
| --- | --- | --- | --- | --- |
| Display | 32px | 40px | 600 | Sans |
| Heading 1 | 24px | 32px | 600 | Sans |
| Heading 2 | 18px | 26px | 600 | Sans |
| Body | 14px | 22px | 400 | Sans |
| Data | 14px | 22px | 400 | Mono |
| Caption | 12px | 18px | 400 | Sans or Mono |
| Label | 12px | 16px | 600 | Sans |

Table cells use Body or Data. Never go below 12px.

---

## 3. Colour tokens

**Rule: components use these variables only. No hex value goes into a component.**

### 3.1 Primitive namespaces

Two families. Do not mix them.

**Brand** — `--brand-core-*`, `--brand-neutral-n1` to `n6`, and six hues at `p1` to `p4`. Use for the logo, for marketing, and for the six brand action colours in Section 3.3. **The brand blues are not on the UI blue ramp.** `--brand-blue-p1` (#231EDC) is the action colour. `--ui-blue-*` is a different, cooler ramp for the interface.

**UI** — 12-stop ramps for interface work.

| Namespace | Stops | Use |
| --- | --- | --- |
| `--ui-light-neutral-*` | 100-1200 | Light theme surfaces, borders, text |
| `--ui-dark-neutral-*` | n100, 0, 100-1200 | Dark theme equivalents |
| `--ui-blue-*` | 100-1200 | Selection, information, in progress |
| `--ui-green-*` | 100-1200 | Compliant, in service, validated |
| `--ui-red-*` | 100-1200 | Breach, alarm, failed validation |
| `--ui-orange-*` | 100-1200 | Warning, degraded, excluded |
| `--ui-yellow-*` | 100-1200 | Caution, low-severity flag |
| `--ui-purple-*` | 100-1200 | Modelled or derived data |

Low stops are light. High stops are dark.

**Alpha ramps — read this carefully.** The name states the surface the alpha sits on, not the colour of the alpha itself.

| Namespace | Contains | Put it on |
| --- | --- | --- |
| `--ui-light-neutral-alpha-*` | White at 4% to 72% | A **dark** surface |
| `--ui-dark-neutral-alpha-*` | Black at 4% to 72% | A **light** surface |

### 3.1.1 Stop bands

Use this table to pick a stop when you extend the semantic layer.

| Band | Job | Light theme | Dark theme |
| --- | --- | --- | --- |
| 100-200 | Page and raised surfaces, state fills | `light-neutral` | `dark-neutral n100-100` |
| 300-500 | Sunken surfaces, disabled fills | `light-neutral` | `dark-neutral` |
| 600-800 | Borders and dividers | `light-neutral` | `dark-neutral` |
| 900-1000 | Tertiary text, icons, chart marks | `light-neutral` | `dark-neutral` |
| 1100-1200 | Primary and secondary text | `light-neutral` | `dark-neutral` |

For a chromatic ramp: 100-200 for a fill, 500-700 for a chart series or a dark-theme state, 700-900 for a state colour on a light theme, 1000-1200 for text on a light fill.

### 3.2 Semantic roles

The full list is in `assets/tokens.css`. Five groups:

| Group | Tokens |
| --- | --- |
| Text | `--text-primary`, `--text-secondary`, `--text-tertiary`, `--text-disabled`, `--text-inverse` |
| Surface | `--surface-page`, `--surface-raised`, `--surface-sunken`, `--surface-hover`, `--surface-active` |
| Border | `--border-subtle`, `--border-strong`, `--border-focus` |
| Action | `--action-primary`, `--action-info` |
| State | `--state-compliant`, `--state-warning`, `--state-breach`, `--state-modelled`, `--state-excluded`, `--state-unknown`, plus a `-bg` fill for each |

The dark theme redefines every one of these under `[data-bs-theme="dark"]`. A component that uses the semantic names needs no dark-theme code.

### 3.3 Brand tokens

| Token | Value | Use |
| --- | --- | --- |
| `--bs-primary` | `#231edc` | Primary action, selection, focus |
| `--bs-secondary` | `#666666` | Secondary action |
| `--bs-success` | `#007D55` | Compliant, validated |
| `--bs-danger` | `#D72850` | Breach, alarm |
| `--bs-warning` | `#FF6100` | Warning, review required |
| `--bs-info` | `#0A7DFF` | Information |

### 3.4 Where the brand tokens come from

Each Bootstrap brand colour is a `p1` or `p2` brand primitive, not a UI ramp stop.

```css
--bs-primary: var(--brand-blue-p1);     /* #231EDC */
--bs-info:    var(--brand-blue-p2);     /* #0A7DFF */
--bs-success: var(--brand-green-p1);    /* #007D55 */
--bs-danger:  var(--brand-red-p1);      /* #D72850 */
--bs-warning: var(--brand-orange-p1);   /* #FF6100 */
```

On a dark theme, the brand `p1` colours are too dark. The semantic layer switches to the UI ramps at stops 600-700. This is already done in `assets/tokens.css`.

---

## 4. Space, radius, and border

```css
--space-1: 4px;    --space-2: 8px;    --space-3: 12px;
--space-4: 16px;   --space-6: 24px;   --space-8: 32px;
--space-12: 48px;  --space-16: 64px;

--radius: 2px;              /* default for all surfaces and controls */
--radius-pill: 999px;       /* status badges only */

--border-width: 1px;
```

Do not use a radius larger than 4px, except a pill badge.

---

## 5. Elevation and motion

Shadows are permitted for overlays only: modal, dropdown, popover, and a sticky table header.

```css
--shadow-overlay: 0 2px 8px var(--ui-dark-neutral-alpha-400);   /* black 12% on a light surface */

--motion-fast:  120ms;
--motion-base:  200ms;
--motion-ease:  cubic-bezier(0.2, 0, 0, 1);
```

No spring, no bounce, no parallax.

---

## 6. Data visualisation ramps

All ramps are in `assets/tokens.css`, Section 3. Every value chains to a UI primitive. Never write a chart colour by hand.

**Select a ramp by the data type. Do not select by preference.**

| Data type | Ramp family | Use |
| --- | --- | --- |
| Named things, no order | `--dataviz-cat6-*`, `--dataviz-cat8-*` | Assets, sites, channels, storm events |
| Named things on a dark theme | `--dataviz-cat6light-*` | Same, on a dark surface |
| Named things behind a mark | `--dataviz-cat6dark-*`, `--dataviz-pastel6-*` | Dark: text on a fill. Pastel: a background band. |
| One measure, low to high | `--dataviz-seqBlue*`, `seqGreen*`, `seqPurple*`, `seqOrange*`, `seqRed*` | Rainfall depth, flow rate, spill duration |
| One measure, wide range | `--dataviz-blueGreen-*`, `yellowBlue-*`, `purpleGold-*`, `greenPurple-*`, `blueOrange-*`, `tealRed-*`, `purpleOrange-*` | Multi-hue. Use when 5 steps do not separate enough. |
| Difference from a baseline | `--dataviz-divBlueRed-*`, `divGreenRed-*`, `divBlueOrange-*`, `divPurpleGreen-*`, `divOrangeBlue-*` | Above or below a permit limit, year against year |
| Graded compliance | `--dataviz-rag3-*`, `rag5-*`, `rag7-*`, `rag9-*` | Pass to fail. Match the ramp size to your band count. |

### 6.1 Rules

- **Categorical**: 6 series maximum. Above 6, group the rest as "Other". Never use `cat8` because you have 8 series — ask first if 8 series belong on one chart.
- **Sequential**: pick the 5-step ramp first. Move to 9 steps only if a user must read a value from the colour.
- **Diverging**: step 5 is the neutral midpoint. Keep the midpoint on the baseline. An off-centre midpoint makes the chart lie.
- **RAG**: the ramp size must equal the band count of the regulation. Do not map a 5-band standard onto `rag7`.
- **Never mix families in one chart.** A categorical series next to a sequential series reads as an order that does not exist.
- Add a shape, a pattern, or a direct label. Colour is never the only signal.

### 6.2 Rules for every chart

- Threshold line: `--state-breach`, dashed, with a text label and the unit.
- Measured data: solid line. Modelled data: dashed line in `--state-modelled`.
- Excluded points: hollow marker outlined in `--state-excluded`.
- Missing data: break the line. Add a hatched band on the time axis.
- Axis labels, tooltips, and legend values: Mono.
- Grid lines: `--border-subtle`. The data must sit above the grid, in contrast.
- Check every adjacent pair in a categorical ramp with APCA. Two series that touch must separate.
