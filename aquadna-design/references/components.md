# Components

Patterns for AquaDNA parts. The markup shown is Bootstrap 5, the target stack. For Bootstrap 4.6 legacy screens and other stacks, see `platform-mapping.md`.

Contents:

1. Controls
2. Data display
3. Domain patterns
4. State and absence
5. Checklist

---

## 1. Controls

### 1.1 Buttons

| Type | Class | Use |
| --- | --- | --- |
| Primary | `.btn.btn-primary` | The one main action of the view |
| Secondary | `.btn.btn-outline-secondary` | Cancel, back, alternative |
| Danger | `.btn.btn-danger` | Delete, exclude, override. Always confirm first. |
| Quiet | `.btn.btn-link` | Tertiary action in a dense row |

One primary button per view. Put the primary action on the right of a footer, and the cancel action on its left.

### 1.2 Forms

- Every input has a `<label>`. No placeholder-only fields.
- Show the unit in an input group, not in the placeholder.
- Set values in Mono when they are measurements or identifiers.
- Validate on blur, not on each keystroke.
- Put the error message below the input. Keep it on the screen until the user corrects it.

```html
<div class="mb-3">
  <label class="form-label" for="sensorId">Sensor ID</label>
  <input type="text" class="form-control font-monospace" id="sensorId" value="SEN-12345">
  <div class="form-text">Format: SEN-#####</div>
</div>
```

Error state: add `.is-invalid` to the control and `.invalid-feedback` to the message.

### 1.3 Modals

- Use a modal for one bounded task. Never nest modals.
- `modal-lg` for an asset selector or a complex form.
- Header holds the title and the close control (`.btn-close`).
- Footer: cancel on the left, primary on the right.
- A modal that changes a regulatory state must hold the reason field. See Section 3.4.

---

## 2. Data display

### 2.1 Cards

- 1px border, 2px radius, no shadow.
- Always use `.card-header` for the title.
- Put the record count or the time range in the header, on the right, in Mono.

```html
<div class="card">
  <div class="card-header d-flex justify-content-between align-items-center">
    <h6 class="mb-0">Sensor performance</h6>
    <span class="font-monospace small text-body-secondary">Last 24 h</span>
  </div>
  <div class="card-body"><!-- content --></div>
</div>
```

### 2.2 Tables

- One 1px horizontal line between rows. No zebra stripes. No vertical rules.
- Numbers: Mono, right-aligned, same number of decimals in a column.
- Text: Sans, left-aligned.
- Put the unit in the column header, not in each cell.
- Sticky header for a table longer than one screen.
- Row hover: a neutral alpha fill. Row selection: a 2px left border in `--bs-primary`.

```html
<table class="table">
  <thead>
    <tr>
      <th>Asset ID</th>
      <th class="text-end">Depth (m)</th>
      <th>State</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td class="font-monospace">CSO-00412</td>
      <td class="font-monospace text-end">1.24</td>
      <td><span class="badge rounded-pill text-bg-success">Compliant</span></td>
    </tr>
  </tbody>
</table>
```

### 2.3 Status badge

- Pill radius. Text label always. Colour is the second signal, never the only one.
- Six states: Compliant, Warning, Breach, Out of service, Modelled, Unknown.

### 2.4 Charts

- Put the chart in a card with a title, a time range, and a unit.
- Show the threshold as a labelled dashed line.
- Legend below the plot, values in Mono.
- Hover shows the exact value, the timestamp, and the data source.
- Follow the absence rules in Section 4.

---

## 3. Domain patterns

### 3.1 Asset selector

- Modal, `modal-lg`.
- Left: the hierarchy (region, catchment, site, asset). Right: the result list.
- Filter by asset type, state, and last update.
- Show the asset ID in Mono next to each name.
- Show the count of selected assets in the footer, next to the primary button.

### 3.2 Sensor and channel popover

Triggered from an asset name or a chart series. Show, in this order:

1. Channel name and ID (Mono).
2. Current value with the unit.
3. Data quality: validated, provisional, or failed.
4. Last update timestamp (Mono).
5. A link to the full channel view.

### 3.3 Investigation flow

- The user branches. Do not force a linear stepper.
- Use collapsible panels for each line of enquiry.
- Keep the evidence and the conclusion on one page.
- Keep every panel state in the URL, so the user can share the view.

### 3.4 Audit and defensible decision

Any control that changes a regulatory or operational state uses this block:

```
[ Current state ]  ->  [ New state ]
Reason  (required, free text or a controlled list)
Changed by / at    (Mono, filled by the system)
------------------------------------------------
History: newest entry first, in the same panel
```

Rules:

- The reason field is required.
- Show the previous state after the change, not only the new one.
- Never auto-save this action. Confirm it.
- The history stays visible on the same view.

---

## 4. State and absence

### 4.1 Typed absence

| Type | Cell | Chart | Tooltip must say |
| --- | --- | --- | --- |
| Valid null | En dash, neutral | No mark | "No value expected" |
| Missing | Hatched fill + `NO DATA` | Line break + hatched band | Why it is missing and the last good value |
| Excluded | Strike-through value + amber left border | Hollow marker | The failed rule and the user or system that excluded it |
| Unknown | `?` in Mono | Grey band | What is needed to resolve it |

### 4.2 Loading

Use a thin progress bar at the top of the panel, plus the text `LOADING…` in Mono. No cartoon skeletons for a data table with a known shape — show the header and the column widths.

### 4.3 Empty result

State the filter that produced no result, and give one action to widen it. One line of text. No illustration.

### 4.4 Error

Errors stay on the screen. Show the cause, the affected asset or channel, and one recovery action. No toast for an error.

---

## 5. Checklist

Before you deliver a component:

- [ ] No hex, rgb, or named colour in the file.
- [ ] IBM Plex Sans for language, IBM Plex Mono for data.
- [ ] Radius is 2px, or a pill for a badge.
- [ ] No shadow, except on a true overlay.
- [ ] Every input has a label and a visible focus state.
- [ ] Numeric columns are Mono and right-aligned, with equal decimals.
- [ ] Units are shown once, in the header or next to the value.
- [ ] Absence is typed, and the reason is available in one interaction.
- [ ] Any state change records the user, the time, and the reason.
- [ ] Colour is never the only signal of a state.
- [ ] Contrast checked with APCA.
- [ ] Keyboard path works: tab order, Escape closes the overlay, Enter submits.
- [ ] Light theme and dark theme both tested.
