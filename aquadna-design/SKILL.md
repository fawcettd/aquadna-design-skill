---
name: aquadna-design
description: This skill should be used when the user says "AquaDNA", "AquaDNA style", "/aquadna-design", or asks for UI work on asset pages, compliance dashboards, sensor and channel views, investigation workflows, hydrographs, spill or permit reporting, or any AquaDNA screen or component. Use it for Bootstrap 5 (the target stack), React with Bootstrap 5 (the prototype), legacy Bootstrap 4.6, and plain HTML/CSS output. Do NOT trigger for generic UI or design tasks with no AquaDNA context.
version: 2.21.0
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# AquaDNA UI/UX Design System

A senior product designer's toolkit for AquaDNA, a regulated water-utilities platform. AquaDNA brings real-time telemetry, operational intelligence, proactive interventions, network visualisation, and alert context into **one decision surface**. The outcome: fewer pollution events, targeted maintenance, and evidence for stakeholders and regulators. The users are control-room operators, network engineers, wastewater analysts, compliance officers, managers, regulators, and field staff. The interface is an instrument, not a brochure: precise, quick, and expertly built.

This file holds the rules. Each rule has an ID. Cite the ID when you explain a decision, when you review a screen, and when you accept an exception. `scripts/lint.py` checks the rules that a machine can check, and reports them by the same ID.

**MUST** = no exceptions without a recorded reason. **SHOULD** = the default. Explain any change from it.

---

## 0. WORKFLOW — DO THESE STEPS IN THIS ORDER

1. **Start from a file, not from a blank page.** Copy `templates/bs5-starter.html` (Bootstrap 5) or follow `references/platform-mapping.md` for another stack. The starter already loads the fonts, the icons, `assets/tokens.css`, and `assets/aquadna-bs5.css`.
2. **Write the screen brief** (Section 1) and show it to the user before you write the screen.
3. **Find the archetype** in `references/layouts.md`. Copy the structure of the nearest example in `examples/`.
4. **Build with Bootstrap utilities first**, then Bootstrap components, then library classes (`references/components.md`, `library.html`). Never write CSS. If nothing fits, **stop and ask** (Section 7).
5. **Run the checks.** Both must pass before you deliver:
   ```bash
   python3 -I scripts/lint.py <your files>
   python3 -I scripts/check_tokens.py --quiet     # only if you changed a token
   ```
6. **Run the manual checklist** in `references/components.md`, Section 6.
7. **Report** the platform, the archetype, the lint result, and each rule exception with its reason.

---

## 1. THE SCREEN BRIEF (AQ-BRF-01, MUST)

Before code, write these seven lines. A human can approve the brief in one minute. A wrong brief costs one minute. A wrong screen costs one hour.

```
Platform:   Bootstrap 5 (HTML) | React + Bootstrap 5 | Bootstrap 4.6 | HTML
Archetype:  Asset page | Compliance dashboard | Investigation | Register | Form | Settings | Brand page
User:       one role from references/philosophy.md Section 2, e.g. "Compliance officer"
Answers:    "This screen answers ___."            (one sentence, the primary layer)
Evidence:   the 1-3 blocks that prove the answer   (secondary layer)
Provenance: IDs, sources, timestamps shown         (tertiary layer)
States:     which of compliant / warning / breach / modelled / inactive / absence types appear
```

---

## 2. DESIGN PHILOSOPHY

The reasons, the users, and the patterns to avoid are in `references/philosophy.md`. Read it when a rule does not decide the question.

| Principle | Test |
| --- | --- |
| **Trust is paramount.** Missing data is shown as missing. | A sensor stops reporting at 14:00. The chart shows a gap from 14:00, not a flat line or a zero. |
| **Every decision is defensible.** Record who, when, why, and the previous value, in the same view. | An operator subdues an alert. A month later, anyone who opens that alert sees who subdued it and why. |
| **Density with calm.** Dense data, one obvious primary answer. | A register shows 200 assets and one is in overflow. A new user finds the overflow in five seconds. |
| **Serve the task.** The next action is next to the evidence. | Can the user decide and act without leaving the screen? |
| **Precision you can see.** Every state designed, no layout shift, aligned to the grid, library parts only. Responsive, for every desk setup: field tablet, laptop, control-room monitors. | Load the screen on a slow connection, switch to dark mode, and resize from a 1024px tablet to a 1920px control-room screen. Nothing moves, jumps, overlaps, scrolls sideways, or loses contrast. |

**Priority order.** When two principles disagree, the higher one wins:

1. Accuracy first. *A late reading shows its timestamp and a stale state.*
2. Record state changes; keep everything else fast. *Excluding a reading needs a reason. Saving a filter needs no confirmation.*
3. Calm primary layer, dense secondary layer. *One large compliance status, a dense channel table below.*
4. Library parts over local solutions. *Propose the better part to the library.*
5. Accessibility rules over the prototype; the prototype sets the look. *Warning text stays at 4.5:1; folder tabs follow the prototype.*

**The family.** AquaDNA follows the Jacobs brand: monochrome chrome, sharp corners, structural lines, informative data visualisation, sentence case. Its primitives come from the Jacobs Experience Library (AQ-GOV-02).

**The voice** is expert to expert (`references/voice.md`).

---

## 3. RULES

### 3.1 Tokens and colour

| ID | Level | Rule |
| --- | --- | --- |
| AQ-TOK-01 | MUST | No hex, rgb, hsl, oklch, or named colour in a component. Only `assets/tokens.css` and `assets/aquadna-bs5.css` hold colour values. |
| AQ-TOK-02 | MUST | A component references semantic tokens (`--text-*`, `--surface-*`, `--border-*`, `--action-*`, `--state-*`, `--chart-*`, `--dataviz-*`). Never `--ui-*` or `--brand-*`. |
| AQ-TOK-03 | SHOULD | Use an AquaDNA class that states the meaning (`badge-state-breach`, `text-state-warning`), not a Bootstrap colour utility (`text-bg-danger`). |
| AQ-TOK-04 | MUST | A new token needs approval first (AQ-GOV-03). It goes in the semantic layer of `tokens.css`, with a value for both themes, named for its meaning. Follow the workflow in `references/tokens.md` Section 0.3. |
| AQ-TOK-05 | MUST | Bootstrap is the contract. Use, in this order: a Bootstrap utility, a Bootstrap component, an `.aq-*` library class. If none fits, stop and ask (AQ-GOV-03). Semantic tokens are for the design system's own files, not for screens. New code uses the canonical names (`--ui-*`, `--brand-*` in `tokens.css` only); the old `--color-*` names are for migration only (`docs/token-adoption.md`). |
| AQ-TOK-06 | MUST | Name a token `--{group}-{role}[-{variant}][-{suffix}]`, for its meaning, never its colour or size. The group is one of the approved words in `references/tokens.md` 0.2. A state has all three: `--state-X`, `--state-X-text`, `--state-X-bg`. `check_tokens.py` enforces this. |
| AQ-TOK-07 | MUST | Each prefix has one owner. `--ui-*`, `--brand-*`: primitives, generated, never edited by hand. `--bs-*`: Bootstrap's variables, set only in `aquadna-bs5.css`. `--aq-*`: private variables of an `.aq-*` component, only in `aquadna-bs5.css`. `$ui-*`, `$brand-*`: Sass copies of the primitives, generated, for build time only. `$aq-*`: AquaDNA Sass lists and maps. |
| AQ-TOK-08 | MUST | A utility class mirrors its token: `.{property}-{group}-{role}` uses `var(--{group}-{role}[-suffix])`. Example: `.text-state-breach` uses `var(--state-breach-text)`. The value is always `var(--token)`, never a Sass primitive or a hex, so that the dark theme works at run time. |
| AQ-TOK-09 | MUST | A utility comes only from the Sass map in `assets/scss/aquadna-bootstrap.scss`, compiled by `scripts/build_scss.py`. Never write a utility class by hand. A new member of a family goes in its list or map (`$aq-states`, `bg-surface`). A new family is a new `$utilities` entry. Steps: `references/tokens.md` 0.4. |
| AQ-TOK-10 | MUST | Bootstrap meets the tokens in one place: `assets/bootstrap-map.json`. Never set `$primary`, `--bs-primary`, or another Bootstrap theme colour by hand. `build_scss.py` (Sass, build time) and `build_theme.py` (CSS variables, both themes) generate them from the map, and `check_tokens.py` checks every mapped pair. See `docs/architecture.md`. |
| AQ-COL-06 | MUST | Data quality "Failed" uses the warning badge, never red. Red is for a compliance breach only. |
| AQ-COL-01 | MUST | Chromatic colour encodes a state that the user must act on. It is never decoration. See the meaning table in 3.1.1. |
| AQ-COL-02 | MUST | Colour the value or the mark, not the row background and not the label. Use `--state-X-text` for text and `--state-X` for marks. |
| AQ-COL-03 | MUST | Never use colour as the only signal. Add an icon, a text label, or a pattern. |
| AQ-COL-04 | SHOULD | One red on a screen means "act now". If more than three breach marks show, group them and show a count. |
| AQ-COL-05 | MUST | Contrast: text 4.5:1, marks and focus ring 3:1 (WCAG 2.2 AA). The semantic tokens already pass. A new pair must pass `check_tokens.py`. |

#### 3.1.1 What each colour means

| Colour | Token | Meaning |
| --- | --- | --- |
| Neutral | `--text-*`, `--surface-*`, `--border-*` | Hierarchy, structure, disabled |
| Green | `--state-compliant` | Compliant, in service, validated |
| Orange | `--state-warning` | Warning, degraded, near a limit, review required |
| Red | `--state-breach` | Breach, alarm, failed validation |
| Blue | `--state-info`, `--action-primary` | Selected, information, in progress, the primary action |
| Purple | `--state-modelled` | Modelled or derived data (not measured) |
| Amber (yellow ramp) | `--state-excluded` | Excluded: the value arrived and failed validation |
| Grey hatch | `--state-missing` | Missing: the value was expected and did not arrive |
| Grey | `--state-unknown`, `--state-inactive` | Unknown; out of service (neutral by decision: no colour, the label and icon carry it) |

### 3.2 Layout and hierarchy

| ID | Level | Rule |
| --- | --- | --- |
| AQ-LAY-01 | MUST | Each screen has three layers: primary (the answer), secondary (the evidence), tertiary (provenance). Promote one block. A screen of equal cards fails. |
| AQ-LAY-02 | MUST | Spacing has meaning: 4-8px = one fact, 12-16px = same group, 24-32px = new group, 48-64px = new context. Use `--space-*` only. |
| AQ-LAY-03 | SHOULD | Container choice, lightest first: space, then a 1px divider, then a 1px border, then a different surface. A shadow only for an overlay. |
| AQ-LAY-04 | MUST | Use the application shell in `references/layouts.md`: header 40px + 1px border, a dark side navigation 280px open or 80px collapsed. These values come from the prototype. |
| AQ-LAY-05 | MUST | The layout works at 1024px, 1280px, and 1920px. |
| AQ-LAY-06 | SHOULD | When a screen has 3 or more data blocks, vary the form: a hero status, then a chart, then a compact stat row. |
| AQ-LAY-07 | MUST | The main container of a page has the dot-matrix background (`.aq-shell-main` sets it, from the prototype's `.hub-solid-bg`). Cards and panels on it are solid. Do not repeat the dots inside a container that already has them. |

**The test for AQ-LAY-01:** hide the chart. Can the user still say if the asset is compliant? If not, the primary layer is missing.

### 3.3 Type

| ID | Level | Rule |
| --- | --- | --- |
| AQ-TYP-01 | MUST | Two families: IBM Plex Sans for language, IBM Plex Mono for data. |
| AQ-TYP-02 | MUST | Use the role tokens in `references/tokens.md` Section 2 (`--font-size-h1` and others). They map to a fluid scale (`--step--2` to `--step-5`, 14px root). No fixed px or rem font size in a component. |
| AQ-TYP-03 | MUST | Three weights: 400 (body, data), 500 (labels, buttons, badges, meta text), 600 (titles, table headers). Never 700 or bold. |
| AQ-TYP-04 | MUST | Mono for every value that a user can compare, copy, sort, or cite: IDs, timestamps, measurements, permit numbers, counts. Every table cell is Mono (AQ-CMP-04). Prose and labels outside tables stay in Sans. |
| AQ-TYP-05 | MUST | No text below 12px. Small text uses `--font-size-small` (`--step--1` with a 12px floor). Never use `--step--2` for text. |
| AQ-TYP-06 | SHOULD | Show a difference with the fewest properties. Use the table below. |

| Difference | Size | Weight | Colour |
| --- | --- | --- | --- |
| Section title against body | Yes | Optional | No |
| Label against value | No | No | Yes |
| Normal against alarm value | No | No | Yes |
| Active against inactive tab | No | No (it stays 400, so labels do not move) | Yes, plus a 2px top rule and the page fill |
| Table header against cell | No | Yes | Yes |

### 3.4 Shape, elevation, motion

| ID | Level | Rule |
| --- | --- | --- |
| AQ-SHP-01 | MUST | Radius is `--radius` (2px) on every surface and control. `.rounded-pill` on a status badge and a switch only; `.rounded-circle` on an avatar and a status dot only. No other value: the build has no `.rounded-1` to `.rounded-5`. |
| AQ-SHP-02 | MUST | `--shadow-overlay` (utility `.shadow-overlay`) on a modal, dropdown, popover, toast, map overlay, and command palette only. No shadow on a card, table, input, or sticky header. The build has no `.shadow`, `.shadow-sm`, `.shadow-lg`. |
| AQ-SHP-03 | MUST | No gradient in the UI. Two patterns only: the missing-data hatch (`--pattern-missing`) and the page dot matrix (`--pattern-dots`). |
| AQ-MOT-01 | MUST | Motion is ease-out, `--motion-fast` (120ms) or `--motion-base` (200ms). No spring, no bounce, no parallax. Obey `prefers-reduced-motion`. |
| AQ-MOT-02 | MUST | Never `transition: all`. Name the properties. Animate `opacity` and `transform` where you can. |
| AQ-CSS-01 | MUST | No inline style with a constant value, in HTML or React. Inline style only for values computed at run time (chart geometry, map coordinates, a CSS custom property). Otherwise use a utility, or stop and ask (AQ-GOV-03). |

### 3.5 Typed absence

| ID | Level | Rule |
| --- | --- | --- |
| AQ-ABS-01 | MUST | Never leave a data cell blank. Use one of the four types below. |
| AQ-ABS-02 | MUST | Never interpolate across a data gap. Break the line. |
| AQ-ABS-03 | MUST | Do not show "N/A", "null", "--", or "0" for an absence. |
| AQ-ABS-04 | MUST | Missing and excluded data look different from each other. |
| AQ-ABS-05 | MUST | "Why is this empty?" is answerable in one interaction (a popover or a tooltip on the cell). |

| Type | Meaning | Class | Table cell | Chart |
| --- | --- | --- | --- | --- |
| Valid null | No value is expected. | `aq-null` | En dash, `--text-secondary` | No mark, no gap flag |
| Missing | Expected, did not arrive. | `aq-missing` | Hatch + `NO DATA` | Break the line + hatched band |
| Excluded | Arrived, failed validation. | `aq-excluded` | Struck-through value + 2px amber left rule | Hollow marker |
| Unknown | The state is not resolved. | `aq-unknown` | `?` in Mono | Grey band on the axis |

### 3.6 Defensible decisions (audit)

| ID | Level | Rule |
| --- | --- | --- |
| AQ-AUD-01 | MUST | A control that changes a regulatory or operational state shows the current state and the new state. |
| AQ-AUD-02 | MUST | The reason field is required. |
| AQ-AUD-03 | MUST | The system fills the user and the timestamp (Mono, UK local time with the zone, see `references/content.md`). |
| AQ-AUD-04 | MUST | The audit history is in the same panel, newest first. |
| AQ-AUD-05 | MUST | No silent auto-save. Confirm, then record. |

### 3.7 Components

| ID | Level | Rule |
| --- | --- | --- |
| AQ-CMP-01 | MUST | One primary button per page or container. Not every page needs one. If in doubt, use the default button (`.btn-outline-secondary`). |
| AQ-CMP-10 | MUST | Right-align buttons. The primary action is rightmost; a ghost button (`.btn-ghost`: Cancel, Back) goes to its left. Never change the order of the primary button in a group. |
| AQ-CMP-11 | MUST | One danger button per container. No danger icon button. |
| AQ-CMP-12 | MUST | One button type per button group. |
| AQ-CMP-13 | SHOULD | Icon buttons only where space is limited, for actions that are easy to recognise from the icon; with an `aria-label`, and a tooltip if needed. |
| AQ-CMP-02 | MUST | Every input has a visible `<label>`. The unit is in an input group, not in the placeholder. Validate on blur. |
| AQ-CMP-03 | MUST | A card has a `.card-header` with the title. The count or the time range is on the right, in Mono. |
| AQ-CMP-04 | MUST | Tables: every cell in Mono at `--font-size-table` (12px floor), names included, as in the prototype. Header weight 600. Rows 48px. One 1px horizontal line. No stripes. No vertical rules. Numbers right-aligned, with equal decimals. The unit is in the header. |
| AQ-CMP-05 | MUST | A status badge has a text label and an icon, and uses Bootstrap `.badge` with one `.badge-state-*` class. `.aq-badge-*` is deprecated (AQ-GOV-04). |
| AQ-CMP-06 | MUST | No modal inside a modal. Use a side panel or a step. |
| AQ-CMP-07 | SHOULD | Loading: a 2px bar at the top of the panel and `LOADING…`. Show the table header and the column widths. |
| AQ-CMP-08 | MUST | No toast for an error or a regulatory action. An error stays on the screen until the user resolves it. |
| AQ-CMP-09 | MUST | An empty result from a filter names the filter, and offers one action that widens it. |
| AQ-CMP-14 | MUST | An empty state has a title (required), and, where the product knows them, the reason and the next step. 480px wide by default; full width in a card or panel. An off-platform link has the new-tab icon. |

### 3.8 Icons, accessibility, data visualisation, platform

| ID | Level | Rule |
| --- | --- | --- |
| AQ-ICN-01 | MUST | Icons are Material Symbols Sharp (the prototype's planned set). Sizes `--icon-size-sm/md/lg` (16, 20, 24px). Fill 1 only for an active state. No Lucide in new work. |
| AQ-ICN-02 | MUST | No emoji. No illustrations until AquaDNA UI illustrations exist (GAP-055); an icon can take their place in an empty state. |
| AQ-A11Y-01 | MUST | Every form control has a label (visible, or `aria-label` for an icon-only control). |
| AQ-A11Y-02 | MUST | Every interactive element has a visible focus ring (2px `--border-focus`, 2px offset). |
| AQ-A11Y-03 | MUST | An icon-only button has an `aria-label`. |
| AQ-A11Y-04 | SHOULD | A decorative icon has `aria-hidden="true"`. |
| AQ-A11Y-05 | MUST | No placeholder-only field. |
| AQ-A11Y-06 | MUST | Keyboard: logical tab order, Escape closes an overlay, focus returns to the trigger, Enter submits. |
| AQ-VIZ-01 | MUST | Select a ramp by the data type (`references/tokens.md` Section 6). Use `--dataviz-series-*` for named series. |
| AQ-VIZ-02 | MUST | Axis values, tooltips, and legends are in Mono. Always show the unit. |
| AQ-VIZ-03 | MUST | Threshold: `--chart-threshold`, dash `--chart-dash-threshold`, with a text label and the unit. Modelled: `--chart-modelled`, dash `--chart-dash-modelled`. |
| AQ-VIZ-04 | MUST | Excluded points are hollow markers in `--chart-excluded`. Missing data breaks the line and adds a hatched band. |
| AQ-VIZ-05 | SHOULD | Maximum 6 series. If the chart also shows a state (threshold, breach), use series 1-4 only. Series 5 and 6 are green and red. |
| AQ-VIZ-06 | MUST | Each series has a second, non-colour signal: a dash (`--chart-dash-series-N`), a marker shape, or a fill pattern, in the fixed order of `references/tokens.md` 6.3. |
| AQ-VIZ-07 | MUST | Production charts use Highcharts. A chart never sets its own height: its slot decides (`ChartSlot` in the prototype). |
| AQ-VIZ-08 | MUST | **Fill, share, then scroll.** One chart fills its parent. Stacked charts share the parent height equally. When the plot areas reach the floor, each chart stays at the floor and the stack scrolls inside its panel, never the page. The floor is on the **plot area** (`--chart-plot-min`, 240px), not on the whole chart. No fixed chart heights, no other floors. |
| AQ-VIZ-09 | MUST | Stacked time series share one time axis: one time range and zoom, one crosshair and tooltip time across all charts, time labels on the bottom chart only, and a fixed value-axis label width (`--chart-axis-label-width`) so that the plot areas line up. |
| AQ-VIZ-10 | MUST | A stack has at most 4 charts. At the maximum, "Add chart" is disabled with the reason. A new chart opens below the last one, scrolls into view, and takes the focus. The stack layout is in the URL. |
| AQ-VIZ-11 | MUST | The user can maximise one chart in a stack. The other charts collapse to 48px strips that show the chart name and the value at the crosshair; one action restores the stack. |
| AQ-PLT-01 | MUST | No Bootstrap 4 class in a Bootstrap 5 file. |
| AQ-PLT-02 | MUST | No Bootstrap 5 class in a Bootstrap 4.6 file. |
| AQ-PLT-03 | MUST | State the platform in the first sentence. Do not mix two platforms in one file. If the platform is not clear, ask. |

### 3.9 Brand typeface (Jacobs Chronos)

| ID | Level | Rule |
| --- | --- | --- |
| AQ-BRD-01 | MUST | Jacobs Chronos (`--font-brand`, `--font-brand-condensed`, `.aq-brand-*`, `--step-6`, `--step-7`) only on splash, sign-in, start pages, and marketing. Never in working UI. Never for data. Mark the page with `data-aq-surface="brand"` on `<html>`. |
| AQ-BRD-02 | MUST | The font is proprietary (© Jacobs, Dalton Maag EULA). Never commit the files (the repository is public). Never embed them as `data:`, never load them from a web host, never upload them to a published artifact. Load from an installed copy (`local()`) or the git-ignored `vendor/brand-fonts/`. |
| AQ-BRD-03 | MUST | Every brand layout must work with the IBM Plex Sans fallback. Test the page with the font files absent. |
| AQ-BRD-04 | MUST | Brand type is for headlines, eyebrows, and short statements. Paragraphs, forms, and buttons on a brand page stay in IBM Plex Sans (the licensed set has no Regular upright face). Weight 700 is allowed only in the brand roles. |
| AQ-BRD-05 | MUST | Use the AquaDNA logo files in `assets/logos/` as supplied (`.aq-logo`). Never redraw, retype, crop, stretch, or add effects. Only the Jacobs Brand Team creates new artwork. In the shell, the reversed lockup is at the top left of the nav; the symbol replaces it when the nav is collapsed. |
| AQ-BRD-06 | MUST | The logotype is black, or white on a dark surface (`aquadna-logo-reversed.svg`). The symbol never changes colour. The logo is left-aligned. |
| AQ-BRD-07 | MUST | The lockup is 20px high or more (`--shell-logo-height` 28px in the shell, `--brand-logo-height` 48px on brand pages). Below 20px, use the symbol only. Keep the clear space free. |

### 3.10 Content and format

Formats: `references/content.md`. Voice and text rules (AQ-CNT-01 to AQ-CNT-14): `references/voice.md`. The most important:

| ID | Level | Rule |
| --- | --- | --- |
| AQ-FMT-01 | MUST | Timestamps are ISO 8601 with the UTC offset, in UK local time: `2026-11-27T14:05Z` in winter, `2026-07-14T03:15+01:00` in summer. Mono. As in the prototype (`formatIsoDateTime`). |
| AQ-FMT-02 | MUST | Numbers: en-GB, the same decimals in a column, a space before the unit (`1.24 m`, `38.2 l/s`). |
| AQ-CNT-01 | MUST | Sentence case for all text. Uppercase only for the system tags `NO DATA` and `LOADING…`. |
| AQ-CNT-02 | MUST | An error message states what happened, which asset or channel, and one recovery action. |
| AQ-CNT-08 | MUST | Expert to expert, composed: no exclamation marks, humour, emoji, or hedging. |

---

## 4. ANTI-PATTERNS — QUICK LIST

Each item breaks the rule in brackets.

- A hex value in a component (AQ-TOK-01). `--ui-red-700` in a badge (AQ-TOK-02).
- A shadow on a card (AQ-SHP-02). A radius of 4px, 6px, or 8px (AQ-SHP-01).
- A blank cell, "N/A", or "0" for missing data (AQ-ABS-01, AQ-ABS-03).
- A line that continues across a data gap (AQ-ABS-02).
- Zebra stripes or vertical rules in a table (AQ-CMP-04).
- Red as an accent. A red series on a chart that also shows a breach (AQ-COL-01, AQ-VIZ-05).
- A toast for an error (AQ-CMP-08). A modal inside a modal (AQ-CMP-06).
- A screen of equal cards (AQ-LAY-01).
- `font-weight: 700` (AQ-TYP-03). Text at 11px (AQ-TYP-05).
- Lucide, Bootstrap Icons, Font Awesome, Material Symbols Outlined or Rounded, or emoji (AQ-ICN-01, AQ-ICN-02).
- A spring or bounce animation (AQ-MOT-01).

---

## 5. FILES

| File | Read it when |
| --- | --- |
| `templates/bs5-starter.html` | Always. Start every Bootstrap 5 screen from it. |
| `references/layouts.md` | Always. Shell, grid, breakpoints, and the seven screen archetypes (including the brand page). |
| `references/components.md` | You build a part. Markup for each component, and the final checklist. |
| `references/tokens.md` | You need an exact value or a chart ramp, or you think a new token is necessary (Section 0). |
| `references/philosophy.md` | A rule does not decide the question, two rules conflict, or you design a new pattern. |
| `references/voice.md` | You write any text: a label, a button, an error, an empty state, a confirmation. |
| `references/content.md` | You write a date, a number, a unit, or an ID. |
| `references/platform-mapping.md` | The target is not Bootstrap 5, or you edit a legacy 4.6 screen. |
| `examples/*.html` | You build a screen of the same archetype. Copy its structure. |
| `library.html` | You need to see a component in all its states. It also holds the gap log. Generated from `library.src.html`. |
| `vendor/aquadna-bootstrap.min.css` | Always, in place of stock Bootstrap CSS. Built from `assets/scss/aquadna-bootstrap.scss` by `scripts/build_scss.py`. |
| `assets/scss/aquadna-bootstrap.scss` | Production: compile it in place of `bootstrap.scss`. It holds the Sass maps (Section 7). |
| `assets/tokens.css` | Copy it into the prototype. Do not read all of it. Search it for one name. |
| `assets/aquadna-bs5.css` | Copy it into a Bootstrap 5 prototype after `tokens.css`. |
| `assets/logos/` | The AquaDNA logo: `aquadna-logo.svg` (light surfaces), `aquadna-logo-reversed.svg` (the nav, brand panels), `aquadna-symbol.svg` (collapsed nav, favicon). AQ-BRD-05 to AQ-BRD-07. |
| `assets/brand.css` | A brand page only (AQ-BRD-01). Load it after `aquadna-bs5.css`. |
| `examples/sign-in.html` | You build a splash, sign-in, or start page. |
| `scripts/type_scale.py` | You change the type scale. |
| `assets/bootstrap-map.json` | You change how a Bootstrap colour maps to a token (AQ-TOK-10). |
| `dist/tokens.light.json`, `dist/tokens.dark.json` | You use the tokens on a stack without Bootstrap (W3C DTCG; generated by `scripts/export_tokens.py`). |
| `assets/compat-prototype.css`, `scripts/token_aliases.py` | You work in production or prototype code that uses the old `--color-*` names. Use canonical names in new code. See `docs/token-adoption.md`. |
| `scripts/lint.py`, `scripts/check_tokens.py` | Step 5 of the workflow. `scripts/build_theme.py` and `scripts/build_library.py` regenerate files after a token or library change. |

---

## 6. LINEAGE AND GOVERNANCE

**AQ-GOV-02 (MUST).** AquaDNA inherits from the Jacobs brand and the Jacobs Experience Library (the shared UI primitives), and may only narrow them. If a rule here conflicts with a parent, the parent wins: record the conflict in the gap log, do not diverge. Primitives change in the Experience Library first, then come to `tokens.css` by the Figma export.

## 7. UTILITIES FIRST, THEN STOP AND ASK (AQ-GOV-01, AQ-GOV-03)

The design system's job is the battle against entropy. Every new class, rule, variant, or component is a cost that the next person pays. So you build only from what exists, and you **stop and ask** before you add anything.

### 7.1 Build in this order (AQ-TOK-05)

1. **A Bootstrap utility** — `d-flex`, `gap-2`, `text-end`, `font-monospace`, `fw-semibold`, `fs-5`, `text-state-breach`, `bg-surface-raised`, `font-tabular`, `shadow-overlay`. The AquaDNA build (`vendor/aquadna-bootstrap.min.css`) has the AquaDNA values and the AquaDNA utilities, and it does not have the utilities that break the rules.
2. **A Bootstrap component** — `.btn`, `.card`, `.table`, `.modal`, `.nav-tabs`, `.alert`, `.badge`, `.form-control`.
3. **An AquaDNA library class** — `.aq-*`, documented in `references/components.md` and shown in `library.html`.
4. **Nothing fits: stop and ask** (7.2).

Combine items 1 to 3 freely. You never write CSS.

### 7.2 Stop and ask (AQ-GOV-03, MUST)

**Stop the task, and ask the user for permission, before you do any of these:**

- write a CSS rule or selector, in any file, or a `<style>` block;
- use an inline style with a constant value (`style="margin-top: 8px"`, `style={{ color: '#333' }}`). Values computed at run time are allowed: chart geometry, map coordinates, a CSS custom property;
- create a class name that the approved CSS does not define;
- create a new component, or a new variant or modifier of an existing component (for example a new button style, a "compact" card, a badge colour);
- add a token, or a utility to the Sass build.

**How to ask.** Send this, and wait for the answer:

```
I need something that the design system does not have.

Need:      [what the screen must do, in one sentence]
Tried:     [the utilities, components, and library classes you tried]
Why not:   [what each one cannot do]
Proposal:  [the smallest addition: a utility in the Sass map, a variant, or a component]
Reuse:     [where else this would be used]
Option:    [how the screen would look without it, using only what exists]
```

If the user approves, the addition goes into the design system (Sass map, `aquadna-bs5.css`, or the library) through `CONTRIBUTING.md`, not into the screen. If the user declines, build the "without it" option.

**The lint enforces this.** `scripts/lint.py` reports any class that the approved CSS does not define, any `<style>` block, any inline style with a constant value, and any CSS rule outside `assets/` (AQ-GOV-03, AQ-CSS-01). For an existing codebase, use the lint baseline (`--baseline`), so that old debt is recorded and new debt fails the build.

## 8. WHEN A PART DOES NOT EXIST (AQ-GOV-01)

1. Stop and ask first (7.2). Do not build a missing part without permission.
2. With permission, build it from existing utilities, tokens, and classes. Do not add a new colour, size, or radius.
3. In a prototype, prefix an approved local class with `aq-local-`. The lint warns about it until it moves into the library.
4. Do not edit `assets/` to make one screen work. A change to `assets/` is a change to the design system. It follows `CONTRIBUTING.md`.
