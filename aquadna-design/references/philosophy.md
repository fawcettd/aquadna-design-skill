# Design philosophy

Read this file when a rule does not decide the question, when two rules conflict, or when you design a new pattern. `SKILL.md` Section 2 has the short form with the IDs. This file has the reasons.

Sources: the AquaDNA owner's answers (2026-11-30) and the Jacobs Brand Guidelines.

---

## 1. What AquaDNA is for

> AquaDNA brings real-time telemetry, operational intelligence, proactive interventions, network visualisation, and alert context into **one decision surface**.

The outcome for a utility: **fewer pollution events, targeted maintenance, and evidence for stakeholders and regulators.**

Two consequences follow for every screen:

- **It is a decision surface, not a report.** A screen exists so that a person can decide something. If it only displays data, it is not finished.
- **The evidence is part of the product.** What a user sees today can be examined by a regulator later. The interface must be correct then, too.

---

## 2. Users

| Role | In one line |
| --- | --- |
| Control-room operator | Triages telemetry alarms on a 24/7 shift and sends work to field teams; must not miss a pollution risk in a storm. |
| Network engineer | Models and improves the sewer network to cut floods and spills; needs spill history next to rainfall and monitor uptime. |
| Wastewater analyst | Checks EDM, flow and permit data, and counts spills with the 12/24 method; needs gaps shown as gaps. |
| Compliance officer | Owns permit compliance, self-reporting and the annual PIRP; needs who, when and why for every event. |
| Manager | Accountable for EPA metrics and Ofwat performance commitments; needs one primary answer and the evidence under it. |
| Regulator | Environment Agency officer who inspects assets and writes compliance assessment reports; needs the record as the company saw it. |
| Field staff (tablet, 1024px) | Works alone outdoors at pumping stations and overflows; needs the job and the asset on one screen. |

The screen brief names one of these roles (AQ-BRF-01). The mini personas, with their sources, are in `references/personas.md`.

---

## 3. Principles

Five principles. Each has the reason, what it means for design, and a test. The tests are first drafts: an agent can run them on a screen, and a designer can refine them.

### Trust is paramount

**Users must know that what they see is accurate to what is happening in real life.** A wrong number, a stale reading shown as current, or a gap drawn as a line can cause a spill to go unreported or a crew to go to the wrong place.

It means:
- Evidence before assertion. Every value has its source, its time, and its quality. A number with no provenance is an opinion.
- Absence is data. Never show a blank, a zero, or an interpolated line where data is missing (AQ-ABS).
- Modelled, provisional, and excluded data never look like measured, validated data (AQ-VIZ-03, AQ-ABS-04).
- Show how fresh the data is. A live screen says when it last updated; stale data looks stale.

**Test:** A sensor stops reporting at 14:00. The chart shows a gap from 14:00, not a flat line or a zero. The last reading shows its timestamp.

Rules: AQ-ABS-01..05, AQ-VIZ-02..04, AQ-FMT-01, AQ-COL-06, AQ-TYP-04.

### Every decision is defensible

**Utilities must constantly show what happened and what they did.** The product is often the only record. A decision without a reason, or a change without a name, fails the user at the worst moment: an investigation.

It means:
- A change to a regulatory or operational state shows the before and after, who, when, and a required reason, and keeps the history in the same view (AQ-AUD).
- No silent auto-save for these changes. Confirm, then record.
- System decisions are attributed too ("System · 2026-11-27T14:05Z"), with the rule that made them.

**Test:** An operator subdues an alert. A month later, anyone who opens that alert sees who subdued it and why. The alert history shows when it was subdued.

Rules: AQ-AUD-01..05, AQ-CMP-08.

### Density with calm

**This is highly technical software for wastewater professionals, and space is at a premium.** Users scan hundreds of assets and long time series. A sparse, padded interface wastes their time. A dense interface without hierarchy wastes their attention.

It means:
- Make density possible: tight rows, Mono data, small but readable text (12px floor), many columns when the task needs them.
- Keep the primary answer obvious: three layers, one promoted block (AQ-LAY-01).
- Colour is spent only on states that need action. One red means "act now" (AQ-COL-04).
- Calm is not empty. Calm is order: alignment, consistent rhythm, and quiet chrome.

**Test:** A register shows 200 assets and one is in overflow. A new user finds the overflow in five seconds. The overflow is the only red on the screen.

Rules: AQ-LAY-01..06, AQ-COL-01..04, AQ-TYP-02..05.

### Serve the task

**The next action is next to the evidence.** The control room during an incident and a quarterly compliance review need different screens, even with the same data.

It means:
- The brief names the role. The primary layer answers their question.
- Put the next action next to the evidence. The user does not leave the screen to act.
- An alert must be readable in seconds. An investigation can ask for more reading.

**Test:** name the role and the task. Can the user decide and act without leaving the screen?

Rules: AQ-BRF-01, AQ-LAY-01, AQ-CMP-01.

### Precision you can see

**Users judge the data by the quality of the interface.** Sloppy alignment, layout shift, a broken dark mode, or a layout that fails on their screen make people doubt the numbers.

It means:
- Every surface is finished: every state is designed (loading, empty, error, no permission, dense, sparse), in light and dark.
- It is quick: immediate feedback, no layout shift, fast keyboard paths, motion of 120-200ms that explains cause and effect (AQ-MOT).
- It is exact: on the grid, tokens only, the same part looks and behaves the same everywhere.
- It is responsive. Users work at many desk setups: a tablet in the field, a laptop, one or more large monitors in the control room. Every screen works from 1024px to 1920px and wider (`references/layouts.md`).
- The code is part of the craft. Smart implementation choices show in the UI.

**Test:** Load the screen on a slow connection, switch to dark mode, and resize from a 1024px tablet to a 1920px control-room screen. Nothing moves, jumps, overlaps, scrolls sideways, or loses contrast. Every state (loading, empty, error, no permission) is designed.

Rules: AQ-TOK, AQ-SHP, AQ-MOT, AQ-A11Y, AQ-GOV-01.

---

## 4. Patterns to avoid

| Pattern | Looks like | Do instead |
| --- | --- | --- |
| Equal-tile dashboards | Tiles of equal weight, numbers with no source or time, decorative charts | One primary answer, evidence with provenance, chart type set by the data |
| Template styling | Gradients, emoji, rounded cards with shadows, placeholder text, invented icons | Library parts, tokens, real domain content |
| Unfinished behaviour | Layout shift, an incomplete dark theme, unlabelled inputs, dead controls | Every state designed, lint clean, keyboard paths |
| Inconsistent detail | Misaligned columns, mixed decimals, mixed timestamp formats, cut-off IDs | The grid, AQ-FMT, Mono for data |
| Alert overload | Many reds, flashing, alert counts with no context | One red per action, context with every alert |

---

## 5. The family

```
Jacobs brand                     black and white, neutrals, six colour families,
 │                               Chronos, voice, sentence case, structure
 └─ Jacobs Experience Library    shared UI primitives for Jacobs digital products:
     │                           neutral and chromatic ramps, Plex, spacing, radius
     └─ AquaDNA                  THIS SKILL — regulated water utilities
```

AquaDNA inherits from the two layers above it, and may only narrow them. **If a rule here conflicts with the Jacobs brand or the Experience Library, the parent wins: record the conflict in the gap log, do not diverge** (AQ-GOV-02). A pattern that other Jacobs products could use belongs in the Experience Library, not only here.

### 6.1 What AquaDNA takes from the Jacobs brand

The Jacobs brand is monochrome, with sharp corners and structural lines. AquaDNA follows it where it makes sense for working software:

| Jacobs brand | In AquaDNA |
| --- | --- |
| Black and white ground the palette; neutrals frame the message; colour shows content; the extended palette is reserved for data | Neutral chrome. Chromatic colour only for states and data (AQ-COL-01). |
| Sequence frames and keylines give structure | 1px borders and dividers carry the structure, not shadows or fills (AQ-LAY-03). |
| Sharp corners | 2px radius (AQ-SHP-01). |
| Data visualisation at the informative end of the spectrum: clarity, speed, confidence | Every chart is informative, not narrative. No gradients, no 3D, no decoration. |
| Day mode and night mode; night mode for confidence and dark rooms | Light and dark themes, both complete. Dark suits the control room. |
| Sentence case for headings; all caps only for small labels and reference numbers; left alignment | AQ-CNT-01: sentence case; uppercase only for system tags. Left-aligned text. |
| En dash for ranges, values and units kept together, ° for degrees | `references/content.md` (non-breaking space between value and unit). |
| UI icons: use the familiar ones; do not use an icon when text will do; one colour; the icon and its label are one unit, in one colour; active = filled or coloured; no containers, no gradients | AQ-ICN rules and `references/content.md` Section 5. |
| Motion: easing with finesse, never playful; never take away from what the user wants to do | AQ-MOT-01, AQ-MOT-02. |
| Brand voice: human, knowledgeable, driven, optimistic — modulated for context | Expert to expert, composed (`references/voice.md`). Knowledgeable and driven are dialled up; warmth and optimism are dialled down for operational software. |
| Chronos for the brand | Brand pages only. Not in working UI (AQ-BRD-01). |
