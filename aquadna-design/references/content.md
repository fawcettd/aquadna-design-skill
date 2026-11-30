# Content and format

Rules for dates, numbers, units, identifiers, and icons. For the voice and the text rules, read `references/voice.md`. The users quote these values to a regulator, so the format must be exact and the same on every screen.

---

## 1. Dates and times (AQ-FMT-01)

**Timestamps are ISO 8601, with the UTC offset, in UK local time (Europe/London).** This is the prototype's format (`formatIsoDateTime` in `src/app/lib/dateFormat.ts`). Store and send UTC. Convert only for display.

| Context | Format | Example |
| --- | --- | --- |
| Timestamp (table, audit entry, tooltip, provenance) | `YYYY-MM-DDTHH:mm±hh:mm` in Mono. `Z` when the offset is zero. | `2026-11-27T14:05Z` (GMT), `2026-07-14T03:15+01:00` (BST) |
| Timestamp with seconds (sensor readings) | `YYYY-MM-DDTHH:mm:ss±hh:mm` | `2026-07-14T03:15:00+01:00` |
| Time only, when the date is clear from context | `HH:mm±hh:mm` | `09:30Z` |
| Date only | `YYYY-MM-DD` in Mono | `2026-11-27` |
| Range | two timestamps and an en dash, with spaces | `2026-11-20T00:00Z – 2026-11-27T14:05Z` |
| Range in an export or a URL | ISO interval with `/` | `2026-11-20T00:00Z/2026-11-27T14:05Z` |
| Date in prose | `D MMM YYYY` in Sans | `27 Nov 2026` |
| Relative time | Only next to an absolute time | `2026-11-27T14:05Z (12 min ago)` |
| Duration | `h:mm`, or ISO 8601 in an export | `3:45`, `PT3H45M` |

Rules:

- **Always show the offset.** `Z` means GMT (UTC+0). `+01:00` means BST. A UK local time without an offset is ambiguous for one hour each October.
- 24-hour clock. No "am" or "pm".
- In the hour that repeats at the end of BST (01:00-02:00 on the last Sunday of October), the offset tells the two hours apart: `01:30+01:00` is before `01:30Z`.
- A period that crosses a clock change shows each end with its own offset.
- Convert with the time zone `Europe/London`. Do not compute the offset by hand, and do not use the device time zone (the prototype does today, GAP-019).
- Exports (CSV, API) use the same format. A consumer can parse it without knowing the time zone.

## 2. Numbers and units (AQ-FMT-02)

- Locale en-GB: decimal point `.`, thousands separator `,` (`12,480`). In a Mono column of IDs or counts below 10,000, the separator is optional, but be consistent in the column.
- The same number of decimals in a column. Decimals follow the measurement precision, not the screen width.
- A non-breaking space between the value and the unit, so they never split across lines: `1.24 m`, `38.2 l/s` (Jacobs brand rule). Exception: `%` and `°` take no space (`12°C`).
- A range of numbers uses an en dash with no spaces: `10–20 m` (Jacobs brand rule). A range of timestamps uses an en dash with spaces, because ISO timestamps are long (Section 1).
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

The voice, the tone by situation, the text rules (AQ-CNT-01 to AQ-CNT-14), action labels, message patterns, and the glossary are in `references/voice.md`.

## 5. Icons (AQ-ICN-01)

Material Symbols Sharp. Weight 400, grade 0, fill 0. Fill 1 only for the active navigation item or a selected toggle.

> **Prototype difference (GAP-045).** The prototype uses Lucide today (size 18, stroke 1.5) and plans to move to Material Symbols Sharp. New work uses Sharp. When you edit an existing prototype file that uses Lucide, keep the fixed meanings below, and do not mix the two sets in one component.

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

From the Jacobs brand (UI iconography, v8.3 pages 153-162):

- Do not use an icon when text will do. An icon must carry meaning; never use one as decoration.
- Use the familiar icon for a common function (magnifying glass for search, gear for settings).
- One colour per icon. The icon and its label are one unit, in the same colour.
- The default is the outline. The active state is the filled form or the colour, where a filled form exists.
- No containers around icons, no gradients, no effects.
