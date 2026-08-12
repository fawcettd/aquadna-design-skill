# Tokens

Exact values for the AquaDNA design system. Read this file before you write any CSS.

> **TODO for the maintainer:** items marked `TODO` need the true values from the AquaDNA token source. Do not guess them at build time.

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

### 3.1 UI namespaces

| Namespace | Stops | Use |
| --- | --- | --- |
| `--ui-light-neutral-*` | 100-1200 | Light theme surfaces, borders, text, disabled |
| `--ui-dark-neutral-*` | 0-1200 | Dark theme equivalents |
| `--ui-blue-*` | 100-1200 | Selection, information, in progress |
| `--ui-green-*` | 100-1200 | Compliant, in service, validated |
| `--ui-red-*` | 100-1200 | Breach, alarm, failed validation |
| `--ui-orange-*` | 100-1200 | Warning, degraded, review required |
| `--ui-yellow-*` | 100-1200 | Caution, low-severity flag |
| `--ui-purple-*` | 100-1200 | Modelled or derived data |
| `--ui-*-alpha-*` | — | Overlays, hover fills, focus rings |

Low stops are light. High stops are dark.

### 3.2 Semantic roles

Map the ramp to a role. Use the role in the component.

```css
--text-primary:    var(--ui-light-neutral-1200);
--text-secondary:  var(--ui-light-neutral-900);
--text-tertiary:   var(--ui-light-neutral-700);
--text-disabled:   var(--ui-light-neutral-500);

--surface-page:    var(--ui-light-neutral-100);
--surface-raised:  #FFFFFF;              /* TODO: confirm the token name */
--surface-sunken:  var(--ui-light-neutral-200);

--border-subtle:   var(--ui-light-neutral-300);
--border-strong:   var(--ui-light-neutral-500);
--border-focus:    var(--bs-primary);
```

Repeat the block with `--ui-dark-neutral-*` for the dark theme.

### 3.3 Brand tokens

| Token | Value | Use |
| --- | --- | --- |
| `--bs-primary` | `#231edc` | Primary action, selection, focus |
| `--bs-secondary` | `#666666` | Secondary action |
| `--bs-success` | `#007D55` | Compliant, validated |
| `--bs-danger` | `#D72850` | Breach, alarm |
| `--bs-warning` | `#FF6100` | Warning, review required |
| `--bs-info` | `#0A7DFF` | Information |

### 3.4 State tokens

```css
--state-compliant:  var(--bs-success);
--state-warning:    var(--bs-warning);
--state-breach:     var(--bs-danger);
--state-modelled:   var(--ui-purple-800);   /* TODO: confirm the stop */
--state-excluded:   var(--ui-orange-700);   /* TODO: confirm the stop */
--state-unknown:    var(--ui-light-neutral-600);
```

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
--shadow-overlay: 0 2px 8px var(--ui-light-neutral-alpha-300);  /* TODO: confirm */

--motion-fast:  120ms;
--motion-base:  200ms;
--motion-ease:  cubic-bezier(0.2, 0, 0, 1);
```

No spring, no bounce, no parallax.

---

## 6. Chart palettes

Derive every chart colour from the UI ramps. Use the palette library. Four groups:

| Group | Use | Rule |
| --- | --- | --- |
| **Categorical** | Different assets, sites, or channels | Maximum 6 series. Above 6, group the rest as "Other". |
| **Sequential** | One measure, low to high | Single hue. Light to dark. |
| **Diverging** | Difference from a threshold or a baseline | Neutral midpoint. Equal steps on both sides. |
| **RAG** | Compliance state | Green, amber, red only. Add a shape or a label. |

Rules for every chart:

- Threshold line: `--bs-danger`, dashed, with a text label and the unit.
- Measured data: solid line. Modelled data: dashed line in `--state-modelled`.
- Excluded points: hollow marker with an amber outline.
- Missing data: break the line. Add a hatched band on the time axis.
- Axis labels, tooltips, and legend values: Mono.

> **TODO:** link the 30-palette library file here when it is in the repository.
