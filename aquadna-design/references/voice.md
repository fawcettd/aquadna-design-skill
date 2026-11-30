# Voice and UI writing

How AquaDNA speaks. Read this before you write any text in the UI: a label, a button, an error, an empty state, a confirmation, a tooltip. Formats for dates, numbers, units, and IDs are in `references/content.md`.

Sources: the owner's direction (expert to expert, composed, not friendly or funny), the IBM Carbon content guidelines (writing style, common actions, empty states, notifications), and the Jacobs brand voice (v8.3, pages 15 and 25-26). Where Carbon and AquaDNA differ, the difference is stated.

---

## 1. The voice: expert to expert

AquaDNA speaks like a senior colleague in the control room: it knows the network, it states facts, and it stays calm when something is wrong.

| AquaDNA is | AquaDNA is not | From the Jacobs voice |
| --- | --- | --- |
| **Exact** — the value, the asset, the time | Vague ("some issues", "recently") | Knowledgeable: smart, not technical |
| **Composed** — the same calm tone for a breach and for a saved filter | Alarmed, chatty, or funny | Grounded and confident |
| **Brief** — the fewest words that are complete | Terse to the point of unclear | Driven: concise, not incomplete |
| **Direct** — says what happened and what to do | Apologetic, hedging, or marketing | Minimise qualifying language |
| **Expert** — uses the domain terms the users use | Explaining basics to experts | Thorough, not excessive |

**Modulate, do not change the voice.** The Jacobs voice is "human, knowledgeable, driven, optimistic". In operational software, AquaDNA dials up *knowledgeable* and *driven*, and dials down warmth and optimism. The voice is the same; the tone follows the situation (Section 2). This is the Jacobs principle "modulate for context and relationships".

**Different from Carbon:** Carbon asks for a "friendly, human, and inviting" tone, and allows exclamation marks for good news. AquaDNA is composed: no exclamation marks, no friendliness for its own sake. Carbon's other rules (simple words, sentence case, active voice, present tense, second person) apply in full.

---

## 2. Tone by situation

| Situation | Tone | Length | Example |
| --- | --- | --- | --- |
| Alert, breach, alarm | Factual, calm, specific. The most important fact first. | A phrase or one sentence | `Spill started at Mill Lane CSO (CSO-00418). Level 2.81 m, threshold 2.50 m.` |
| Error | Economical. What happened, where, what to do. | Form: 2 lines max. Page or modal: 3 lines max (Carbon). | `Channel CH-00418-L1 did not respond after 30 s. Try again, or check the logger status.` |
| Confirmation of a state change | States the consequence. Never asks "Are you sure?" | One or two sentences | `This reading will not count towards the annual spill total. The change is recorded with your name.` |
| Success (non-regulatory) | Past tense, a few words. In a toast. | 1-3 words | `Filter saved.` |
| Empty state | What is empty, why, and one action. | One line | `No assets match State: Breach in Upper Mill. Show all catchments.` |
| Help text | What the user must know to do it right. | One sentence | `The regulator sees this text.` |
| Onboarding, brand pages | Fuller sentences are fine. Still no hype. | Short paragraphs | `Every spill, every reading, every decision on the record.` |

---

## 3. Rules

| ID | Level | Rule |
| --- | --- | --- |
| AQ-CNT-01 | MUST | Sentence case for all UI text: titles, labels, buttons, tabs, table headers, menu items. Capitals only for proper nouns, product names, and abbreviations (CSO, EDM, NTU). Uppercase only for the system tags `NO DATA` and `LOADING…`. (Carbon and Jacobs agree.) |
| AQ-CNT-02 | MUST | An error states what happened, which asset or channel, and one recovery action. |
| AQ-CNT-03 | MUST | A button label is a verb and an object: `Exclude reading`, `Export CSV`. Not `OK`, `Submit`, `Yes`, `Continue` on its own. |
| AQ-CNT-04 | MUST | Use the users' domain terms (Section 6). Do not invent synonyms. One term = one meaning. |
| AQ-CNT-05 | MUST | Plain words, short sentences, active voice, simple present tense. Use the passive voice only when the system is the subject: `The logger must be restarted.` |
| AQ-CNT-06 | MUST | A confirmation names the consequence. It never asks "Are you sure?". |
| AQ-CNT-07 | MUST | Never "N/A", "null", "undefined", "--". Type the absence (AQ-ABS-03). |
| AQ-CNT-08 | MUST | No exclamation marks, no humour, no emoji, no "Oops", "Whoops", "Uh oh", "Yay". |
| AQ-CNT-09 | MUST | No qualifying or hedging language: not "seems to", "may possibly", "we are committed to". If the product knows, it says so. If it does not know, it says what is not known: `Gauge assignment not confirmed.` |
| AQ-CNT-10 | SHOULD | Address the user as "you" when a subject is needed (Carbon). Use "we" only to explain why the product asks for something: `We use your email address only to send alert notifications.` Prefer no pronoun in labels and status text. |
| AQ-CNT-11 | SHOULD | No "please" or "thank you", except when the product makes the user wait or redo work (Carbon): `Validation is running. Please wait.` |
| AQ-CNT-12 | SHOULD | "can" for ability, "might" for possibility. Avoid "may" (Carbon). |
| AQ-CNT-13 | SHOULD | No contractions in errors, alerts, and confirmations, so that the text reads as a record. Contractions are fine on brand pages and in onboarding (Jacobs allows them). |
| AQ-CNT-14 | MUST | Refer to a UI element by its exact label, in its own case: `Open the Channels tab.` |

### 3.1 Words to avoid

| Avoid | Why | Use |
| --- | --- | --- |
| simply, just, easy, quick | Experts know when something is easy | Remove the word |
| successfully | Redundant in a success message | `Report exported.` |
| something went wrong, an error occurred | Says nothing | The actual cause |
| invalid | Blames, does not help | What is expected: `Enter a depth between 0 and 10 m.` |
| please (in instructions) | Composure; cultural differences (Carbon) | The instruction |
| click here, here | Not descriptive; fails screen readers | The destination: `Open the channel view` |
| abort, kill, execute, hit | Violent or vague | `Cancel`, `Stop`, `Run`, `Select` |
| alarm and alert (mixed) | Two words for one thing confuse | Use the glossary term (Section 6) |
| real-time (when it is not) | Trust (AQ-PHI-01) | `Updated every 15 min` |

---

## 4. Action labels

Use the same verb for the same action everywhere (adapted from Carbon common actions).

| Verb | Means | Notes |
| --- | --- | --- |
| **Add** | Put an existing thing into a list, a chart, or a group | `Add to chart (3)` in the Add data dialog |
| **Create** | Make a new thing that did not exist | `Create investigation` |
| **Remove** | Take a thing out of a list or a chart. It still exists. | Not the same as Delete |
| **Delete** | Destroy a thing. Usually permanent. | See 4.1 |
| **Edit** | Change a thing in place | |
| **Exclude** | Remove a reading from compliance calculations, with a reason | Regulatory: audit block (AQ-AUD) |
| **Restore** | Undo an exclusion or a deletion | |
| **Cancel** | Stop the current task and close it without changes | Secondary button, left of the primary |
| **Close** | Close a panel or a message that changes nothing | Icon button with `aria-label="Close"` |
| **Clear** | Empty a field or a filter | `Clear all` in the filter bar |
| **Export** | Make a file from the data | `Export CSV` |
| **Copy** | Put a value on the clipboard | Next to an ID |
| **Refresh** | Reload data that might be stale | Show the updated time after it |
| **Acknowledge** | Record that an alert was seen | Records who and when |
| **Assign** | Give a task or an alert to a person or team | |

### 4.1 Deletion by impact (from Carbon)

| Impact | When | Pattern |
| --- | --- | --- |
| Low | Easy to undo or recreate (a saved filter) | Delete at once. Offer `Undo` in a toast for 5 s. |
| Moderate | Cannot be undone easily, or several items | Confirm in a modal that names what is lost. Danger button with the verb and object: `Delete 3 saved views`. |
| High | Expensive to recreate, much data, or other items depend on it | Confirm in a modal, and the user types the name of the item. |

A regulatory record (a decision, an exclusion, an audit entry) is never deleted. It is reversed by a new entry (AQ-AUD-05).

---

## 5. Messages

### 5.1 Notifications (from Carbon, with AQ-CMP-08)

| Type | Use | AquaDNA rule |
| --- | --- | --- |
| Inline (alert in place) | Errors, warnings, and information about this part of the screen | The default for errors. Stays until resolved. |
| Toast | Confirmation of a non-regulatory action | Never an error, an alert, or a regulatory action. Closes after 5 s. |
| Banner | System state that affects the whole product (maintenance, data delay) | Stays until dismissed. Says what is affected and until when. |
| Modal | A decision that needs the user's attention now, or a confirmation with consequences | Never a modal inside a modal. |

### 5.2 Error message structure

```
[What happened] [where: asset, channel, or field]. [What to do].
```

| Instead of | Write |
| --- | --- |
| `Error loading data.` | `Readings for CH-00418-F1 did not load. Try again.` |
| `Invalid input.` | `Enter a depth between 0 and 10 m.` |
| `Something went wrong. Please try again later.` | `The validation service did not respond. Readings after 23:45Z are provisional.` |
| `Oops! You don't have access.` | `You do not have permission to exclude readings. Ask a compliance officer.` |

### 5.3 Empty states (from Carbon, adapted)

Carbon has three kinds of empty state. AquaDNA adds a fourth, because empty data is never the same as no data (AQ-ABS).

| Kind | Example | Pattern |
| --- | --- | --- |
| No data yet (first use) | No investigations created | One line that says what will appear, and the action that creates it. No illustration. |
| No result (from a filter or a search) | No assets match the filter | Name the filter, and offer one action that widens it (AQ-CMP-09). |
| Error or permission | Data could not load; no access | An inline alert with the cause and the next step. |
| **Absence in the data** | A sensor sent nothing | Not an empty state: a typed absence (`NO DATA`, `?`, en dash) with its reason (AQ-ABS). |

### 5.4 Alerts and status text

- The most important fact first: the asset, then the state, then the value: `Mill Lane CSO in breach. 61 spills, limit 60.`
- Always the name and the ID together the first time: `Mill Lane CSO (CSO-00418)`.
- The time in ISO with its offset (AQ-FMT-01). A relative time only next to it: `2026-11-27T14:05Z (12 min ago)`.
- Say what is not known: `Cause not yet identified.` Never guess in the UI.

---

## 6. Glossary

Use these terms. Add new ones here before you use them in the UI.

| Term | Meaning | Not |
| --- | --- | --- |
| Asset | A physical thing in the network (CSO, pumping station, treatment works) | site (unless the product field is "Site name"), device |
| Channel | One measured quantity from a sensor (level, flow) | stream, tag |
| Sensor | The physical device that measures | device, meter (unless it is a meter) |
| CSO / storm overflow | Combined sewer overflow | outfall (different thing) |
| Spill | An overflow event from a CSO | discharge (in UI text; legal documents may differ) |
| EDM | Event duration monitoring | — |
| Permit | The environmental permit that sets the limits for an asset | licence |
| Breach | A permit limit is passed | violation, failure |
| Alert | A notification that a rule has fired and needs attention | alarm (use only for the telemetry system's own alarms) |
| Validated / provisional / failed | Data quality states | good / bad |
| Excluded | A reading removed from compliance calculations, with a reason | deleted, ignored |
| Modelled | A value calculated by a model, not measured | estimated, predicted (unless it is a forecast) |
| Catchment | The area that drains to a point in the network | zone, region (region is a level above catchment) |

---

## 7. Checklist for text

- [ ] Sentence case everywhere; capitals only for names and abbreviations (AQ-CNT-01).
- [ ] Every button is a verb and an object (AQ-CNT-03).
- [ ] Every error says what, where, and what to do, in 2-3 lines (AQ-CNT-02).
- [ ] No exclamation marks, humour, emoji, or hedging (AQ-CNT-08, AQ-CNT-09).
- [ ] Glossary terms only (AQ-CNT-04).
- [ ] Every confirmation names the consequence (AQ-CNT-06).
- [ ] Timestamps, numbers, and units follow `references/content.md`.
