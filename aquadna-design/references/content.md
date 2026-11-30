# Content and format

Rules for text, dates, numbers, units, and icons. The users quote these values to a regulator, so the format must be exact and the same on every screen.

---

## 1. Dates and times (AQ-FMT-01)

**The platform shows UK local time (Europe/London).** Store and send UTC. Convert only for display.

| Context | Format | Example |
| --- | --- | --- |
| Timestamp in a table, an audit entry, a tooltip | `YYYY-MM-DD HH:mm ZZZ` in Mono | `2026-11-27 14:05 GMT` (the prototype shows `2026-11-27T14:05Z`, see GAP-019) |
| Timestamp with seconds (sensor readings) | `YYYY-MM-DD HH:mm:ss ZZZ` | `2026-07-14 03:15:00 BST` |
| Date only, in a table | `YYYY-MM-DD` in Mono | `2026-11-27` |
| Date in prose | `D MMM YYYY` in Sans | `27 Nov 2026` |
| Range | two timestamps and an en dash | `2026-11-20 00:00 GMT – 2026-11-27 14:05 GMT` |
| Relative time | Only next to an absolute time | `14:05 GMT (12 min ago)` |
| Duration | `h:mm` or `d h` | `3:45`, `2 d 6 h` |

Rules:

- **Always show the zone** (GMT or BST). A UK local time without a zone is ambiguous for one hour each October.
- 24-hour clock. No "am" or "pm".
- In the hour that repeats at the end of BST (01:00-02:00 on the last Sunday of October), the zone abbreviation tells the two hours apart. Never hide it.
- A period that crosses a clock change shows the zone on each end.
- Use `Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/London', timeZoneName: 'short' })`. Do not compute the offset by hand.

## 2. Numbers and units (AQ-FMT-02)

- Locale en-GB: decimal point `.`, thousands separator `,` (`12,480`). In a Mono column of IDs or counts below 10,000, the separator is optional, but be consistent in the column.
- The same number of decimals in a column. Decimals follow the measurement precision, not the screen width.
- A space between the value and the unit: `1.24 m`, `38.2 l/s`. Exception: `%` and `°` take no space.
- Negative values use a hyphen-minus (`-0.12`), so that a copy into a spreadsheet works.
- The unit shows once: in the column header, or next to a single value. Not in every cell.

| Quantity | Unit | Decimals (default) |
| --- | --- | --- |
| Level, depth | m | 2 |
| Flow | l/s (or m³/s above 1,000 l/s) | 1 |
| Volume | m³ | 0 |
| Rainfall | mm | 1 |
| Rainfall intensity | mm/h | 1 |
| Spill duration | h (or `h:mm`) | 2 |
| Spill count | events | 0 |
| Concentration | mg/l | 2 |
| Temperature | °C | 1 |

Never mix l/s and m³/h on one screen (AQ-VIZ-02).

## 3. Identifiers

- IDs are in Mono and never wrap (`white-space: nowrap`).
- Show the ID next to the human name, not in place of it: `Mill Lane CSO  CSO-00418`.
- An ID is copyable. On an asset page, put a copy button next to the main ID.

## 4. Text (AQ-CNT)

| ID | Rule |
| --- | --- |
| AQ-CNT-01 | Sentence case everywhere: titles, buttons, labels, tabs, table headers. Uppercase only for the system tags `NO DATA` and `LOADING…` (`.aq-tag`). |
| AQ-CNT-02 | An error states what happened, which asset or channel, and one recovery action. "Channel CH-00418-L1 did not respond after 30 s. Try again." Not "Something went wrong." |
| AQ-CNT-03 | A button label is a verb and an object: "Exclude reading", "Export CSV". Not "OK", "Submit", "Yes". |
| AQ-CNT-04 | Use the domain words that the users use: spill, storm overflow, CSO, permit, EDM, telemetry, catchment. Do not invent synonyms. |
| AQ-CNT-05 | Use plain words. Short sentences. Active voice. No marketing tone. No exclamation marks. |
| AQ-CNT-06 | A confirmation names the consequence: "This reading will not count towards the annual spill total. The change is recorded." |
| AQ-CNT-07 | Do not say "N/A". Type the absence (AQ-ABS-03). |

## 5. Icons (AQ-ICN-01)

Material Symbols Outlined. Weight 400, grade 0, fill 0. Fill 1 only for the active navigation item or a selected toggle.

> **Prototype difference (GAP-018, GAP-028).** The prototype uses Lucide today (size 18, stroke 1.5), and its guidelines plan a later move to Material Symbols **Sharp**, not Outlined. Until a decision, use Material Symbols in skill output, and keep the fixed meanings below when you work in the prototype with Lucide.

```html
<span class="aq-icon" aria-hidden="true">sensors</span>
```

| Size | Token | Use |
| --- | --- | --- |
| 16px | `--icon-size-sm` (`.aq-icon-sm`) | In a badge, next to a caption |
| 20px | `--icon-size-md` (`.aq-icon`) | In a button, a table cell, next to body text |
| 24px | `--icon-size-lg` (`.aq-icon-lg`) | Navigation, page header |

### 5.1 Fixed meanings

The same concept always uses the same icon. Add to this list. Do not choose a different icon for a listed concept.

| Concept | Icon |
| --- | --- |
| Compliant, validated | `check_circle` |
| Warning, review | `warning` |
| Breach, error, failed | `error` |
| Information, provisional | `info` |
| Modelled | `function` |
| Excluded | `block` |
| Out of service | `power_settings_new` |
| Unknown | `help` |
| Missing data | `signal_disconnected` |
| Asset | `location_on` |
| Sensor, channel | `sensors` |
| Rainfall | `rainy` |
| Spill, overflow | `water_drop` |
| Investigation | `search_insights` |
| Audit history | `history` |
| Report, export | `download` |
| Filter | `filter_alt` |
| Settings | `settings` |
| Dashboard | `dashboard` |
| Map | `map` |
| Close | `close` |
| Open in a new view | `open_in_new` |

An icon is never the only label for an action, except in a dense toolbar. Then it has an `aria-label` and a tooltip.
