---
name: aquadna-design
description: This skill should be used when the user says "AquaDNA", "Aqua", "AquaDNA style", "/aquadna-design", or asks for UI work on asset pages, compliance dashboards, sensor and channel views, investigation workflows, hydrographs, or any AquaDNA screen or component. Use it for Bootstrap 5 (the target stack), legacy Bootstrap 4.6, React with Tailwind, and plain HTML/CSS output. Do NOT trigger for generic UI or design tasks with no AquaDNA context.
version: 1.2.0
allowed-tools: Read, Write, Edit, Glob, Grep
---

# AquaDNA UI/UX Design System

A senior product designer's toolkit for a regulated water-utilities platform. The users are network engineers, wastewater analysts, and compliance officers. They read evidence and then defend a decision to a regulator. The interface is an instrument, not a brochure.

**Before you start any design work, declare two things:** the target platform (see `references/platform-mapping.md`) and the fonts (IBM Plex Sans and IBM Plex Mono). Never assume that tokens or fonts are already loaded. Emit the token block or link `tokens.css`.

---

## 1. DESIGN PHILOSOPHY

- **Evidence before assertion.** Show the value, the source, and the time. A number with no provenance is an opinion.
- **Absence is data.** "No value" has four different meanings. Never collapse them into a blank cell. See Section 2.6.
- **Every decision is defensible.** If the user changes a state, record who, when, and why. Show that record in the same view.
- **Tokens are the only colour.** No hex value in a component. Ever. And no primitive either: a component uses a semantic token, because `--state-breach` states a meaning and `--ui-red-700` does not.
- **Structure comes from lines and space.** Use 1px borders and 2px radius. Shadows are for elements that truly float.
- **Density with calm.** The user scans 500 rows. Make density possible, but let the primary answer stay obvious.

---

## 2. CRAFT RULES — HOW TO COMPOSE

### 2.1 Three layers of importance

Each screen has three layers. Not two. Not five.

| Layer | What | How |
| --- | --- | --- |
| **Primary** | The one answer the screen exists to give. A status, a count, a compliance result. | Large. Plex Sans or Plex Mono. Top-left or top of the content column. |
| **Secondary** | The evidence for that answer. Chart, table, related assets. | Body size. Grouped tight below the primary. |
| **Tertiary** | Provenance and system data. Asset ID, last update, data source, user actions. | Small. Plex Mono. Neutral-700 or lower. Pushed to edges. |

**The test:** hide the chart. Can the user still say if the asset is compliant? If not, the primary layer is missing.

**Common mistake:** a screen of equal cards. Equal weight tells the user nothing. Promote one card.

### 2.2 Type discipline

Per screen, use a maximum of:

- **2 families** — IBM Plex Sans for language, IBM Plex Mono for data.
- **4 sizes** — display, heading, body, caption.
- **2 weights** — Regular (400) and SemiBold (600). Never Bold for body text.

**Mono rule:** if a user can compare, copy, sort, or cite the value, set it in Mono. Examples: asset IDs, timestamps, depths, flow rates, permit numbers, spill counts. Prose and labels stay in Sans.

| Decision | Size | Weight | Colour |
| --- | --- | --- | --- |
| Section title vs body | Yes | Optional | No |
| Label vs value | No | No | Yes |
| Normal vs alarm value | No | No | Yes |
| Active vs inactive tab | No | Yes | Yes |
| Table header vs cell | No | Yes | Yes |

### 2.3 Spacing as meaning

```
Tight  (4-8px)    = "one fact"        (value + unit, icon + label)
Medium (12-16px)  = "same group"      (form fields, list rows, stat cards)
Wide   (24-32px)  = "new group"       (section breaks, panel gaps)
Vast   (48-64px)  = "new context"     (page header to workspace)
```

If a divider is needed to separate two blocks, first try more space. Use dividers only inside dense repeating lists.

### 2.4 Container strategy (prefer the top)

1. Space alone.
2. A single 1px divider.
3. A 1px border with 2px radius.
4. A surface with a different background.
5. A shadow. Only for a true overlay: modal, dropdown, popover.

Use the lightest tool that works.

### 2.5 Colour as meaning

Neutrals build the hierarchy. Chromatic colour is not decoration — it encodes a state that a user must act on.

```
Neutral scale  -> text hierarchy, borders, surfaces, disabled
Green          -> compliant, in service, validated
Amber/Orange   -> warning, degraded, near a limit, review required
Red            -> breach, alarm, failed validation
Blue           -> selected, informational, in progress
Purple         -> modelled or derived data (not measured)
Grey hatch     -> excluded or unknown (see 2.6)
```

**Rules:**

- Colour the value, not the row background and not the label.
- Never use colour alone to encode a state. Add an icon, a text label, or a pattern.
- One red on a screen means "act now". Ten reds mean nothing.
- Verify contrast with APCA before you finalise.

### 2.6 Typed absence states

This is the signature pattern of the platform. Each empty value has a type.

| Type | Meaning | Table cell | Chart |
| --- | --- | --- | --- |
| **Valid null** | No value is expected. | En dash, neutral-600 | No mark, no gap flag |
| **Missing** | A value was expected but did not arrive. | Hatched cell + `NO DATA` | Break the line. Never interpolate. |
| **Excluded** | A value arrived and failed validation. | Value in strike-through + amber left border | Show as a hollow point |
| **Unknown** | The state is not resolved. | `?` in Mono, neutral-700 | Grey band on the axis |

Always give the reason on hover or in a popover. "Why is this empty?" must be answerable in one interaction.

### 2.7 Defensible decisions

Any control that changes a regulatory or operational state must show:

1. The current state and the previous state.
2. The user and the timestamp (Mono, ISO 8601 or the platform format).
3. The reason. Make the reason field required, not optional.
4. A permanent audit entry in the same panel, not on a different page.

Never use a silent auto-save for these actions. Confirm and record.

### 2.8 Data visualisation

- Use token-derived palettes. See `references/tokens.md`, Section 6.
- Set all axis values, tooltips, and legends in Mono.
- Always show the unit. Never make the user guess between l/s and m³/h.
- Show thresholds (permit limits, alarm levels) as a labelled reference line.
- Differentiate series by opacity or pattern first. Add hue last.
- Show the data gap. A continuous line across missing data is a false statement.

### 2.9 Consistency and variance

**Be consistent in:** type roles, label treatment, state colours, radius, border weight, table alignment (numbers right, text left).

**Vary the form when a screen holds 3 or more data blocks:** a hero status, then a chart, then a compact stat row. The form changes. The voice does not.

---

## 3. ANTI-PATTERNS — NEVER DO

- No hardcoded hex, rgb, or named colours.
- No shadow on a card, a table, or an input.
- No radius larger than 4px, except a pill for a status badge.
- No blank cell for missing data. Type the absence.
- No interpolation across a data gap in a chart.
- No zebra striping and no vertical rules in tables. Use one horizontal 1px line.
- No colour as the only signal of a state.
- No red for a decorative accent.
- No emoji, no illustration, and no cartoon empty state.
- No toast for an error or for a regulatory action. Errors stay on the screen until the user resolves them.
- No modal inside a modal. Use a side panel or a step.
- No spring or bounce motion. Use ease-out, 120-200 ms.
- No gradient in the UI chrome.

---

## 4. WORKFLOW

1. **Declare the platform** — read `references/platform-mapping.md` and tell the user the output stack.
2. **Declare the fonts and tokens** — IBM Plex Sans and Mono. Emit or link the token block.
3. **Name the primary layer** — write one sentence: "This screen answers ___".
4. **Sketch the three layers** — before you write any code.
5. **Compose** — apply Sections 2.1 to 2.9.
6. **Get exact values** — read `references/tokens.md`. Copy `assets/tokens.css` if the output must stand alone.
7. **Build the parts** — read `references/components.md`.
8. **Check** — run the checklist in Section 5 of `references/components.md`.

---

## 5. REFERENCE FILES

- **`references/tokens.md`** — fonts, type scale, neutral and chromatic ramps, brand tokens, spacing, radius, borders, motion, chart palettes.
- **`references/components.md`** — buttons, forms, tables, cards, modals, status badges, sensor popovers, asset selectors, audit blocks, absence states, charts, and the final checklist.
- **`references/platform-mapping.md`** — Bootstrap 5, legacy Bootstrap 4.6, React with Tailwind v4 and shadcn/ui, and plain HTML/CSS conventions.
- **`assets/tokens.css`** — the complete token file: brand and UI primitives, the semantic layer for both themes, and the data visualisation ramps. Copy this file into a prototype. Read it only when you need an exact value.
