# Design philosophy

Read this file when a rule does not decide the question, when two rules conflict, or when you design a new pattern. `SKILL.md` Section 2 has the short form with the IDs. This file has the reasons.

Sources: the AquaDNA owner's answers (2026-11-30), the Jacobs Brand Guidelines v8.3 (September 2024), the Flood Intelligence design skill (the sibling product), and the IBM Carbon content guidelines.

---

## 1. What AquaDNA is for

> AquaDNA brings real-time telemetry, operational intelligence, proactive interventions, network visualisation, and alert context into **one decision surface**.

The outcome for a utility: **fewer pollution events, targeted maintenance, and evidence for stakeholders and regulators.**

Two consequences follow for every screen:

- **It is a decision surface, not a report.** A screen exists so that a person can decide something. If it only displays data, it is not finished.
- **The evidence is part of the product.** What a user sees today can be examined by a regulator later. The interface must be correct then, too.

---

## 2. The people and their moments

The users, roughly in order of importance. Each has one moment that the product must serve best. Design for the moment, not for the role in general.

| User | The moment | What they must decide | What the screen must give them |
| --- | --- | --- | --- |
| **Control-room operator** | A new alert comes in. | Is it real, and is action necessary? | The alert, its context (recent readings, rainfall, other alerts nearby), the data quality, and the next action, without a click. |
| **Network engineer** | A fault occurs again. | What is the cause, and where in the network? | The history of this fault, the network position, related assets, and a comparison of the events. |
| **Wastewater analyst** | The data shows an unusual pattern. | Is it a network event or a sensor fault? | The raw and validated series side by side, quality flags, neighbouring sensors, and rainfall. |
| **Compliance officer** | A possible reportable spill occurs. | Is a report necessary? Can I prove the decision? | The spill against the permit rules, the evidence, the decision record with a required reason, and the audit history. |
| **Manager** | A major incident grows, and senior people ask for the status. | How bad is it, and where must help go? | One summary of scale and trend, the affected assets ranked, and the resources in use. |
| **Regulator** | An event or a decision is examined. | What occurred, who knew, and what did they do? | A timeline of readings, alerts, decisions, and people, with nothing missing and nothing hidden. |
| **Field staff (tablet)** | Arrival at the site, before work starts. | Am I at the correct asset, and is it safe? | The asset identity (name, ID, photo or map position), its current state, and the hazards, at 1024px, readable outside. |

**Use in a brief:** the screen brief names the user and the moment (AQ-BRF-01). If you cannot name them, the screen has no primary layer yet.

---

## 3. Principles

Five principles. Each has the reason, what it means for design, and a test. The tests are first drafts: an agent can run them on a screen, and a designer can refine them.

### AQ-PHI-01 Trust is paramount

**Users must know that what they see is accurate to what is happening in real life.** A wrong number, a stale reading shown as current, or a gap drawn as a line can cause a spill to go unreported or a crew to go to the wrong place.

It means:
- Evidence before assertion. Every value has its source, its time, and its quality. A number with no provenance is an opinion.
- Absence is data. Never show a blank, a zero, or an interpolated line where data is missing (AQ-ABS).
- Modelled, provisional, and excluded data never look like measured, validated data (AQ-VIZ-03, AQ-ABS-04).
- Show how fresh the data is. A live screen says when it last updated; stale data looks stale.

**Test:** point at any number on the screen. Can the user find its source, its time, and its quality in one interaction? Hide the "last updated" line: can the user still tell if the data is live?

Rules: AQ-ABS-01..05, AQ-VIZ-02..04, AQ-FMT-01, AQ-COL-06, AQ-TYP-04.

### AQ-PHI-02 Every decision is defensible

**Utilities must constantly show what happened and what they did.** The product is often the only record. A decision without a reason, or a change without a name, fails the user at the worst moment: an investigation.

It means:
- A change to a regulatory or operational state shows the before and after, who, when, and a required reason, and keeps the history in the same view (AQ-AUD).
- No silent auto-save for these changes. Confirm, then record.
- System decisions are attributed too ("System · 2026-11-27T14:05Z"), with the rule that made them.

**Test:** take any state on the screen. Could a regulator reconstruct who set it, when, why, and what it was before, without leaving this view?

Rules: AQ-AUD-01..05, AQ-CMP-08.

### AQ-PHI-03 Density with calm

**This is highly technical software for wastewater professionals, and space is at a premium.** Users scan hundreds of assets and long time series. A sparse, padded interface wastes their time. A dense interface without hierarchy wastes their attention.

It means:
- Make density possible: tight rows, Mono data, small but readable text (12px floor), many columns when the task needs them.
- Keep the primary answer obvious: three layers, one promoted block (AQ-LAY-01).
- Colour is spent only on states that need action. One red means "act now" (AQ-COL-04).
- Calm is not empty. Calm is order: alignment, consistent rhythm, and quiet chrome.

**Test:** hide the chart: can the user still give the screen's answer? Blur the screenshot: is the brightest, most saturated area the thing that needs attention? Count the red marks: is each one an action?

Rules: AQ-LAY-01..06, AQ-COL-01..04, AQ-TYP-02..05.

### AQ-PHI-04 Serve the moment

**Each screen exists for one user's decision in one moment** (Section 2). The control room at 03:00 and a quarterly compliance review need different things, even when the data is the same.

It means:
- The brief names the user and the moment. The primary layer is what they must decide.
- The next action is on the screen, close to the evidence. The user does not leave to act.
- Speed matches the moment. An alert must be readable in seconds; an investigation can ask for more reading.

**Test:** name the user and the moment. Can they make the decision, and start the action, without leaving the screen?

Rules: AQ-BRF-01, AQ-LAY-01, AQ-CMP-01.

### AQ-PHI-05 Precision you can see

**AquaDNA must feel precise, quick, and expertly built.** Users judge the accuracy of the data by the care in the interface. Sloppy alignment, layout shift, or a broken dark mode make people doubt the numbers.

It means:
- Every surface is finished: every state is designed (loading, empty, error, no permission, dense, sparse), in light and dark.
- It is quick: immediate feedback, no layout shift, fast keyboard paths, motion of 120-200ms that explains cause and effect (AQ-MOT).
- It is exact: on the grid, tokens only, the same part looks and behaves the same everywhere.
- The code is part of the craft. Smart implementation choices show in the UI (Linear is the reference).

**Test:** run the lint and the checklist. Then look for: a state that is not designed, a value that moves when data loads, a misaligned edge, a part that differs from the library. Each one fails the test.

Rules: AQ-TOK, AQ-SHP, AQ-MOT, AQ-A11Y, AQ-GOV-01.

---

## 4. When principles conflict

Pick the higher one, and say why (owner-approved order):

1. **Trust over everything.** Never trade accuracy for speed, density, or looks.
2. **Defensibility over speed** for a regulatory or operational change. **Speed over ceremony** for everything else: do not add a confirm step or a reason field to an action that changes no state.
3. **Calm over density in the primary layer. Density over calm in the secondary layer.**
4. **Consistency over a better local solution.** If the local solution is better, propose it to the design system (AQ-GOV-01), then use it everywhere.
5. **The rules over the prototype** where a rule protects users (contrast, typed absence, errors that stay on screen). **The prototype over the rules** for how the UI looks (decision D-010).

---

## 5. Character

| AquaDNA feels | AquaDNA must never feel |
| --- | --- |
| **Precise** — exact values, exact alignment, exact words | **Sluggish** — waits, spinners without reason, layout shift |
| **Quick** — fast to read, fast to act, fast to respond | **Generic** — a template that could be any product |
| **Expertly built** — every detail considered, in code and in design | **Simple(-istic)** — hiding the detail experts need |

**AquaDNA is never:**

| Never | What it looks like | Instead |
| --- | --- | --- |
| A generic Power BI dashboard | A grid of equal tiles, KPI numbers with no source or time, decorative charts, a donut for everything | One promoted answer, evidence with provenance, the chart type chosen by the data type |
| Vibe-coded slop | Template look, gradients, emoji, rounded cards with shadows, lorem ipsum, invented icons, inconsistent spacing | The library parts, tokens only, real domain content |
| A dodgy front end | Layout shift, broken dark mode, unlabelled inputs, controls that look interactive but are not | Every state designed, lint clean, keyboard paths |
| Sloppy implementation | Misaligned columns, mixed decimals, timestamps in three formats, truncated IDs | The grid, the format rules (AQ-FMT), Mono for data |
| A glorified alarm interface | Everything red, flashing, sounds, alert counts with no context, alarm fatigue | One red per action, context with every alert, a clear "is it real?" path |

---

## 6. The family

```
Jacobs brand (v8.3)              black and white, neutrals, six colour families,
 │                               Chronos, voice, sentence case, structure
 └─ Shared UI primitives         neutral and chromatic ramps, Plex, spacing, radius
     ├─ AquaDNA                  THIS SKILL — regulated water utilities
     └─ Flood Intelligence       sibling — flood modelling, forecasting, alerting
```

AquaDNA and Flood Intelligence share the same primitives and serve the same industry. A user who knows one must recognise the other. If AquaDNA needs a pattern that Flood Intelligence already has (provenance, typed absence, the suite shell, map controls), align with it before you invent one, and record the difference in the gap log.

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

### 6.2 What AquaDNA takes from the references

| Reference | What AquaDNA takes |
| --- | --- |
| **Linear** | Real care in every surface. Speed and keyboard paths. Implementation quality that shows in the UI. Restraint. |
| **Flood Intelligence** | The family: shared primitives, the provenance and absence grammar, and the precision of its iconography. |
| **IBM Carbon** | IBM Plex, a structured and productive look, sentence case, and its content guidelines (adapted in `references/voice.md`). |
