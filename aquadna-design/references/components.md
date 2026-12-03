# Components

Markup for each AquaDNA part, in Bootstrap 5 (the target stack). For other stacks, see `platform-mapping.md`. To see each part in all its states, open `library.html`.

All markup assumes that the page loads the AquaDNA Bootstrap 5.3.8 build (`vendor/aquadna-bootstrap.min.css`), `assets/tokens.css`, and `assets/aquadna-bs5.css`, in that order, and the Bootstrap 5.3.8 JavaScript bundle. Copy `templates/bs5-starter.html` to get this.

**What each component is built from.** The library shows the same tags under each section ("Built with"). Use a Bootstrap component first (AQ-TOK-05).

| Tag | Meaning | Components |
| --- | --- | --- |
| Bootstrap + AquaDNA tokens | A Bootstrap 5.3.8 component or utilities only. Only its `--bs-*` variables are set, in `aquadna-bs5.css`. Use the Bootstrap markup unchanged. | Layout-only patterns as utilities: filter bar and state transition (`d-flex flex-wrap align-items-center gap-2`), primary stat wrapper (`d-flex flex-column gap-1`). Button (`.btn`), button group, card, table, form controls, checkbox, radio, switch, input group, breadcrumb, folder tabs (`.nav-tabs`), pagination, alert, toast, modal, dropdown, popover, tooltip, the grid |
| AquaDNA variant | A new variant of a Bootstrap component. | Status badge (`.badge` + `.badge-state-*`), filter chip (`.badge.badge-chip` + `.btn-close`), side navigation (`.nav.nav-shell` + `.nav-link`), audit log (`.list-group.list-group-flush.list-group-audit`), loading bar (`.progress.progress-indeterminate`), ghost button (`.btn-ghost`), icon button (`.aq-btn-icon`), primary card (`.aq-card-primary`), sticky table (`.aq-table-sticky`) |
| AquaDNA utility | A utility from the Sass map (`aquadna-bootstrap.scss`). | `.text-state-*`, `.bg-state-*`, `.border-state-*`, `.bg-surface-*`, `.fs-1`…`.fs-6`, `.font-tabular`, `.shadow-overlay` |
| AquaDNA component | Custom CSS on the tokens. Bootstrap has no equivalent. | App shell, empty state, typed absence cells, stat label and value (type roles), label-value list, provenance line, required marker, chart frame and stack, logo, icon class, type roles |
| External | Not CSS. | Material Symbols Sharp (icon font); the plot inside a chart (Highcharts in production) |

Contents:

1. Controls — buttons, forms, modals
2. Data display — cards, tables, badges, stats, label-value lists
3. Feedback — alert, loading, empty, toast
4. Domain patterns — asset selector, channel popover, investigation, audit block, filter bar
5. Typed absence
6. Checklist

---

## 1. Controls

### 1.1 Buttons (AQ-CMP-01, AQ-CMP-10 to AQ-CMP-13)

Buttons trigger an action. The label describes the action that happens when the user presses it. Source: the AquaDNA component library (Figma, Aqua Component Library, Button; working examples on CodePen).

**Anatomy**

1. **Label** — describes the action. Sentence case, a verb and an object (AQ-CNT-03).
2. **Icon** (optional) — supports the label. It can be before **or** after the label. In an icon button, the icon alone must show the action.
3. **Button** — the selectable area.

**Variants**

| Variant | Class | Use |
| --- | --- | --- |
| Primary | `.btn.btn-primary` | The most prominent action. **One per container.** Not every page needs one. |
| Default | `.btn.btn-outline-secondary` | Any action that is not the main action. **If in doubt, use the default button.** |
| Ghost | `.btn.btn-ghost` | A subordinate action that goes with the primary button, for example Cancel or Back. Also where a subtle button is needed. |
| Danger | `.btn.btn-danger` | An action that destroys or removes (delete, exclude, override). **Once per container.** Confirm first (`references/voice.md` 4.1). |
| Button with icon | any variant + `.aq-icon` before or after the label | The icon must be relevant to the action. |
| Icon button | `.btn.btn-outline-secondary.aq-btn-icon` (or `.btn-ghost`) | Common actions that are easy to recognise from the icon, where space is limited. Requires `aria-label` (AQ-A11Y-03). A tooltip on hover is optional. **Do not use a danger icon button.** |

`.btn-link` stays for a link-styled action inside text or a dense row.

**Sizes**

| Size | Class | Padding |
| --- | --- | --- |
| Regular | `.btn` | `0.25rem 0.5rem` (3.5px 7px at the 14px root) |
| Small | `.btn.btn-sm` | `0.125rem 0.25rem` (1.75px 3.5px) |

Content is centred on both axes. Do not use `.btn-lg`.

**Usage**

| Do | Do not |
| --- | --- |
| Use one primary button per page or container. | Use more than one primary button in a page or container. |
| Use one button type consistently in a button group (for example all default buttons in a toolbar). | Mix button types in a button group. |
| Right-align buttons: in toolbars, card headers, and modal and form footers. Put the primary action rightmost. | Change the order of the primary button in a button group. |
| Put a ghost button (Cancel, Back) to the left of the primary button. | Put descriptive text or status on the right; it goes on the left. |

```html
<!-- Footer: ghost (subordinate) on the left, primary rightmost -->
<div class="d-flex justify-content-end gap-2">
  <button type="button" class="btn btn-ghost">Cancel</button>
  <button type="button" class="btn btn-primary">
    <span class="aq-icon" aria-hidden="true">check</span>Confirm exclusion
  </button>
</div>

<!-- Toolbar: one type in the group -->
<div class="d-flex justify-content-end gap-2" role="group" aria-label="Table tools">
  <button type="button" class="btn btn-outline-secondary aq-btn-icon" aria-label="Download CSV" data-bs-toggle="tooltip" data-bs-title="Download CSV">
    <span class="aq-icon" aria-hidden="true">download</span>
  </button>
  <button type="button" class="btn btn-outline-secondary aq-btn-icon" aria-label="Column settings" data-bs-toggle="tooltip" data-bs-title="Column settings">
    <span class="aq-icon" aria-hidden="true">view_column</span>
  </button>
</div>
```

### 1.2 Forms (AQ-CMP-02)

- Every input has a `<label>`. No placeholder-only fields.
- The unit goes in an input group (`.input-group-text`), not in the placeholder.
- Measurements and identifiers are in Mono (`.font-monospace`).
- Validate on blur. The error goes below the input and stays until the user corrects it.
- A required field has `.aq-required` on the label and `required` on the input.

```html
<div class="mb-3">
  <label class="form-label aq-required" for="sensorId">Sensor ID</label>
  <input type="text" class="form-control font-monospace" id="sensorId" value="SEN-12345" required aria-describedby="sensorIdHelp">
  <div class="form-text" id="sensorIdHelp">Format: SEN-#####</div>
</div>

<div class="mb-3">
  <label class="form-label" for="depth">Weir depth</label>
  <div class="input-group">
    <input type="number" class="form-control font-monospace text-end" id="depth" value="1.24" step="0.01">
    <span class="input-group-text">m</span>
  </div>
</div>

<!-- Error state -->
<div class="mb-3">
  <label class="form-label aq-required" for="reason">Reason</label>
  <textarea class="form-control is-invalid" id="reason" rows="3" aria-describedby="reasonError" required></textarea>
  <div class="invalid-feedback" id="reasonError">Enter a reason. The regulator sees this text.</div>
</div>
```

### 1.3 Modals (AQ-CMP-06)

- One bounded task. Never nest modals.
- `modal-lg` for an asset selector or a complex form.
- The header has the title and `.btn-close` with `aria-label="Close"`.
- The footer: cancel on the left, the primary action on the right.
- A modal that changes a regulatory state holds the audit block (Section 4.4).

```html
<div class="modal fade" id="excludeModal" tabindex="-1" aria-labelledby="excludeTitle" aria-hidden="true">
  <div class="modal-dialog">
    <div class="modal-content">
      <div class="modal-header">
        <h2 class="modal-title" id="excludeTitle">Exclude reading</h2>
        <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
      </div>
      <div class="modal-body"><!-- audit block, Section 4.4 --></div>
      <div class="modal-footer">
        <button type="button" class="btn btn-ghost" data-bs-dismiss="modal">Cancel</button>
        <button type="button" class="btn btn-danger">Exclude reading</button>
      </div>
    </div>
  </div>
</div>
```

---

## 2. Data display

### 2.1 Cards (AQ-CMP-03)

1px border, 2px radius, no shadow. Always a `.card-header` with the title. The count or the time range is on the right, in `.aq-meta` (Mono). Promote the one card that holds the primary answer with `.aq-card-primary` (AQ-LAY-01).

```html
<section class="card">
  <div class="card-header">
    <h3>Sensor performance</h3>
    <span class="aq-meta">Last 24 h</span>
  </div>
  <div class="card-body"><!-- content --></div>
</section>
```

### 2.2 Tables (AQ-CMP-04)

- Every cell is Mono at `--font-size-table` (`--step--1` with a 12px floor), names included, as in the prototype. The header is weight 600 in the primary text colour. Rows are 48px.
- One 1px horizontal line. No stripes, no vertical rules.
- Numbers: `.aq-num` (right-aligned, tabular figures). The same decimals in a column.
- Text: left-aligned.
- The unit is in the header: `<th class="text-end">Depth <span class="aq-unit">(m)</span></th>`.
- Wrap the table in `.aq-table-wrap`. Add `.aq-table-sticky` when the table is longer than one screen.
- Row hover: automatic (`--surface-hover`). Selected row: `tr.aq-row-selected` (2px rule + `--surface-active`).
- `.table-sm` for a dense table (32px rows).

```html
<div class="aq-table-wrap">
  <table class="table table-hover aq-table-sticky">
    <thead>
      <tr>
        <th scope="col">Asset ID</th>
        <th scope="col">Name</th>
        <th scope="col" class="text-end">Depth <span class="aq-unit">(m)</span></th>
        <th scope="col" class="text-end">Spills <span class="aq-unit">(YTD)</span></th>
        <th scope="col">State</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="aq-mono">CSO-00412</td>
        <td>Riverside Road CSO</td>
        <td class="aq-num">1.24</td>
        <td class="aq-num">12</td>
        <td><span class="badge badge-state-compliant"><span class="aq-icon" aria-hidden="true">check_circle</span>Compliant</span></td>
      </tr>
      <tr class="aq-row-selected" aria-selected="true">
        <td class="aq-mono">CSO-00418</td>
        <td>Mill Lane CSO</td>
        <td class="aq-num text-state-breach">2.81</td>
        <td class="aq-num">61</td>
        <td><span class="badge badge-state-breach"><span class="aq-icon" aria-hidden="true">error</span>Breach</span></td>
      </tr>
    </tbody>
  </table>
</div>
```

### 2.3 Status badge (AQ-CMP-05)

Bootstrap `.badge` with one state class, `.badge-state-{state}` (origin: AquaDNA variant). The Sass build makes one state class for each entry in `$aq-states` (`assets/scss/aquadna-bootstrap.scss`, section 9), so a new state gets its badge automatically. Do not add `rounded-*`, `fw-*`, `px-*`, `py-*`, or `bg-*-subtle` to a status badge: the state class sets them. `.aq-badge` and `.aq-badge-*` are deprecated aliases (AQ-GOV-04).

Pill shape (a decision: the prototype uses a 4px radius, GAP-029). Weight 500. The font follows its context, so a badge in a table is Mono. Always a text label and an icon. Colour is the third signal. The icon list is fixed so that the same state always has the same shape.

| State | Class | Icon | Label |
| --- | --- | --- | --- |
| Compliant | `badge-state-compliant` | `check_circle` | Compliant |
| Warning | `badge-state-warning` | `warning` | Warning / Review |
| Breach | `badge-state-breach` | `error` | Breach |
| Information | `badge-state-info` | `info` | In progress, Selected |
| Modelled | `badge-state-modelled` | `function` | Modelled |
| Excluded | `badge-state-excluded` | `block` | Excluded |
| Out of service | `badge-state-inactive` | `power_settings_new` | Out of service (neutral, no colour) |
| Unknown | `badge-state-unknown` | `help` | Unknown |

```html
<span class="badge badge-state-warning"><span class="aq-icon" aria-hidden="true">warning</span>Review</span>
```

**A count is not a status.** A plain `.badge` takes its fill from a Bootstrap `bg-*` utility, as in Bootstrap: `<span class="badge bg-primary">12</span>`. Use it only for a count (for example, unread alerts on a tab). Never show a state with a plain badge.

**Prototype migration:** `badge d-inline-flex align-items-center gap-1 rounded-1 fw-medium px-2 py-1 border bg-danger-subtle` becomes `badge badge-state-breach`.

### 2.4 Primary stat (AQ-LAY-01)

The primary answer of a screen. One per screen. Value in Display Mono, the unit in Body, provenance below.

```html
<div class="d-flex flex-column gap-1">
  <span class="aq-stat-label">Spills this year</span>
  <span class="aq-stat-value">61<span class="aq-unit">events</span></span>
  <span class="aq-provenance">EDM · validated to 2026-11-26T23:45Z</span>
</div>
```

A row of secondary stats: wrap several `.aq-stat` in `.aq-stat-row`. They render at Heading 1 size.

### 2.5 Label-value list

Use `<dl class="aq-dl">` for asset metadata. Never a table with two columns.

```html
<dl class="aq-dl">
  <dt>Asset ID</dt>   <dd class="aq-mono">CSO-00418</dd>
  <dt>Permit</dt>     <dd class="aq-mono">EPR/AB1234CD</dd>
  <dt>Catchment</dt>  <dd>Upper Mill</dd>
</dl>
```

### 2.6 Charts (AQ-VIZ)

- The chart is in a card with a title, a time range, and the unit.
- The threshold is a labelled dashed line. The legend is below the plot, in Mono.
- Hover shows the exact value, the timestamp, and the data source.
- Follow the absence rules (Section 5).
- For inline SVG, use the `.aq-chart` classes (`series-1`, `threshold`, `modelled`, `gap-band`, `excluded-point`). See the hydrograph in `library.html`.
- For a chart library, read the colours from CSS at run time. See `platform-mapping.md` Section 3.

### 2.6.1 Chart sizing and stacked time series (AQ-VIZ-08 to AQ-VIZ-11)

Users can add a time-series chart below the previous one, to compare series. The layout follows one model: **fill, share, then scroll.**

| Charts | Behaviour |
| --- | --- |
| 1 | The chart fills its parent. |
| 2 to 4 | The charts share the parent height equally, with no scroll, while each plot area is at least `--chart-plot-min` (240px). |
| More than fit | Each chart stays at the floor; the stack scrolls inside its panel. |

**The floor is on the plot area.** The header (title, legend, readout) and the time axis are added on top of it, so the floor stays true when a legend wraps. A slot is about 275px with its 32px header; the bottom slot is about 299px with the time labels. Two charts need about 582px; three need about 865px.

| Screen | Chart panel (about) | Charts visible with no scroll |
| --- | --- | --- |
| Tablet 1024×768 | 560px | 1 (the second scrolls in) |
| Laptop 1280×800 | 600px | 2 |
| Desktop 1920×1080 | 880px | 3 |

**The parent must have a definite height.** On a chart-first screen (sensor data, levels), the chart panel is a flex column that reaches the bottom of the viewport, with `min-height: 0` on every ancestor. On a normal scrolling page, one chart uses `.is-unbounded` (`--chart-height-unbounded`: `clamp(320px, 60vh, 720px)`).

```html
<div class="aq-chart-stack" aria-label="Chart stack">
  <section class="aq-chart-slot" aria-labelledby="c1">
    <header class="aq-chart-slot-header">
      <h3 class="aq-chart-slot-title" id="c1">Level, CH-00418-L1 (m)</h3>
      <span class="aq-chart-slot-readout">2.81 m</span>
      <div class="aq-chart-slot-actions">
        <button type="button" class="btn btn-ghost btn-sm aq-btn-icon" aria-label="Maximise chart" aria-pressed="false"><span class="aq-icon aq-icon-sm" aria-hidden="true">open_in_full</span></button>
        <button type="button" class="btn btn-ghost btn-sm aq-btn-icon" aria-label="Remove chart"><span class="aq-icon aq-icon-sm" aria-hidden="true">close</span></button>
      </div>
    </header>
    <div class="aq-chart-slot-plot"><!-- the chart, absolutely positioned --></div>
  </section>
  <!-- up to 4 slots -->
</div>
<button type="button" class="btn btn-outline-secondary"><span class="aq-icon" aria-hidden="true">add</span>Add chart</button>
```

**Shared time axis (AQ-VIZ-09).** In Highcharts:

- One range and zoom: in `xAxis.events.afterSetExtremes`, call `setExtremes(min, max)` on the other charts, with a trigger that the handler ignores (the prototype's `useChartSlots` does this).
- One crosshair: on `mousemove` over any plot, find the point at that time in each chart, and call `point.onMouseOver()` and `chart.xAxis[0].drawCrosshair(e, point)` on each (the Highcharts "synchronised charts" pattern). Show the value at the crosshair in each chart's `.aq-chart-slot-readout`.
- Time labels: `xAxis.labels.enabled: false` on every chart except the bottom one. Keep the grid lines on all of them.
- Aligned plots: `chart.marginLeft` = `--chart-axis-label-width` (56px) on every chart, so that a time is at the same x position in each one.
- Never `chart.height`. Fit the chart to `.aq-chart-slot-plot` with a ResizeObserver and `chart.reflow()` (`FillChart` in the prototype).

**Adding and removing (AQ-VIZ-10).**

- "Add chart" goes below the stack. A new chart opens below the last one (200ms), scrolls into view, and its header takes the focus.
- At 4 charts, the button is disabled and says why: `Maximum 4 charts. Remove one to add another.`
- Removing a chart moves the focus to the chart above it. Removing the last chart leaves one chart, which fills the parent again.
- The stack layout (which series are in which chart, and which one is maximised) goes in the URL.

**Maximise (AQ-VIZ-11).** The maximise button (`open_in_full`, then `close_fullscreen`, `aria-pressed`) gives one chart all the height. The other charts collapse to 48px strips (`.aq-chart-stack.has-maximised`) that keep the name and the readout, so the user still sees their values at the crosshair. Selecting the same button, or a collapsed strip's header, restores the stack. Escape restores it too.

### 2.7 Tabs

Folder tabs, as in the prototype. The active tab has a 2px top rule in `--action-primary-mark`, the page fill, side borders, and the primary text colour. The weight stays 400 in both states, so the labels do not move (AQ-TYP-06).

```html
<ul class="nav nav-tabs" role="tablist">
  <li class="nav-item" role="presentation"><button class="nav-link active" data-bs-toggle="tab" data-bs-target="#t1" role="tab" aria-selected="true">Asset</button></li>
  <li class="nav-item" role="presentation"><button class="nav-link" data-bs-toggle="tab" data-bs-target="#t2" role="tab" aria-selected="false">Sensor data</button></li>
</ul>
```

---

## 3. Feedback

### 3.1 Alert — for errors and persistent messages (AQ-CMP-08, AQ-CNT-02)

An error stays on the screen until the user resolves it. It states the cause, the affected asset or channel, and one recovery action.

```html
<div class="alert alert-danger" role="alert">
  <span class="aq-icon" aria-hidden="true">error</span>
  <div>
    <p class="alert-heading">Channel data did not load</p>
    <p class="mb-2">Level channel <span class="aq-mono">CH-00418-L1</span> did not respond after 30 s.</p>
    <button type="button" class="btn btn-sm btn-outline-secondary">Try again</button>
  </div>
</div>
```

### 3.2 Loading (AQ-CMP-07)

A 2px bar at the top of the panel, and `LOADING…` in Mono. For a table with a known shape, show the header and the column widths. No cartoon skeletons.

```html
<div class="progress progress-indeterminate" role="progressbar" aria-label="Loading channel data"><div class="progress-bar"></div></div>
<p class="aq-tag text-body-secondary mt-2">Loading…</p>
```

### 3.3 Empty state (AQ-CMP-09, AQ-CMP-14)

An empty state appears when there is no data to show. It gives the reason (when the product can know it), what to do next, or reassurance that this is expected. It can sign-post a third-party platform where the data is held. It can fill a page, or sit inside a card or another container. Source: the AquaDNA component library (Figma, Aqua Component Library, Empty State).

**Anatomy**

| Part | Class | Required |
| --- | --- | --- |
| Icon | `.aq-icon.aq-empty-icon` | No. Use an icon only if it relates to the message and reads well at 32px. |
| Title | `.aq-empty-title` | **Yes.** The only required part. |
| Body | `.aq-empty-body` | No. Why it is empty, and what to do. |
| Actions | `.aq-empty-actions` | No. Buttons or links. |

**Behaviour**

- The default width is 480px, which is 6 columns of the grid. `.aq-empty` sets it.
- In a card, a drawer, or a smaller container, it takes the full width (12 columns). This happens automatically inside `.card`, `.aq-side-panel`, `.offcanvas`, and `.aq-table-wrap`.
- Left-aligned.
- No illustrations yet: there are no AquaDNA UI illustrations and no guidance for them (GAP-055). An icon can take their place.

**Accessibility**

- Use simple language. Domain terms are fine; system jargon is not.
- Make links describe their destination.
- A link that takes the user off-platform (for example to Aquasuite) has the new-tab icon: add `.aq-link-external`.

**Content:** see `references/voice.md` 5.3.

```html
<!-- Nothing yet, in a card -->
<div class="aq-empty">
  <span class="aq-icon aq-empty-icon" aria-hidden="true">forum</span>
  <h3 class="aq-empty-title">No comments yet</h3>
  <p class="aq-empty-body">Comments on this asset appear here, newest first.</p>
  <div class="aq-empty-actions"><button type="button" class="btn btn-outline-secondary">Add comment</button></div>
</div>

<!-- No result from a filter -->
<div class="aq-empty">
  <h3 class="aq-empty-title">No assets match these filters</h3>
  <p class="aq-empty-body">State: Breach, in Upper Mill catchment.</p>
  <div class="aq-empty-actions"><button type="button" class="btn btn-outline-secondary">Show all catchments</button></div>
</div>

<!-- Held elsewhere: an off-platform link -->
<div class="aq-empty">
  <h3 class="aq-empty-title">Pump run times are in Aquasuite</h3>
  <p class="aq-empty-body">AquaDNA does not store run times for this pumping station.</p>
  <div class="aq-empty-actions"><a class="aq-link-external" href="#" target="_blank" rel="noopener">Open Aquasuite</a></div>
</div>
```

### 3.4 Toast

Only to confirm a non-regulatory action that succeeded (for example, "Filter saved"). Never for an error. Never for a regulatory action. It closes after 5 s, and it has a close button.

---

## 4. Domain patterns

### 4.1 Add data dialog (asset and sensor selector)

The prototype has one pattern for adding assets or data to a chart, a canvas, or a list: the "Add data" dialog (`AddDataDialog.tsx`; the chart version is `AddSensorModal.tsx`). Do not build a different tray or picker.

- Modal, `modal-lg`.
- Tabs across the top for each source type, and an **Active** tab that lists what is already added.
- A search field above a list of selectable rows. Each row shows the name and the ID in Mono.
- The footer has the count and the primary action: `Add to chart (3)`. Cancel is on its left.
- Empty search: one line that names the search, and one action (AQ-CMP-09).

The skill has no markup for it yet (GAP-008). Copy the structure from the prototype file.

### 4.2 Sensor and channel popover

Triggered from an asset name or a chart series. Show, in this order:

```html
<div class="popover-body">
  <dl class="aq-dl">
    <dt>Channel</dt>  <dd>Level <span class="aq-mono">CH-00418-L1</span></dd>
    <dt>Value</dt>    <dd class="aq-mono">2.81 m</dd>
    <dt>Quality</dt>  <dd><span class="badge badge-state-compliant"><span class="aq-icon" aria-hidden="true">check_circle</span>Validated</span></dd>
    <dt>Updated</dt>  <dd class="aq-mono">2026-11-27T14:05Z</dd>
  </dl>
  <a class="d-inline-block mt-2" href="#">Open channel view</a>
</div>
```

Data quality has three values, each with a fixed badge: Validated (`badge-state-compliant`, `check_circle`), Provisional (`badge-state-info`, `info`), Failed (`badge-state-warning`, `warning`). Failed is never red: red is kept for a compliance breach (AQ-COL-04, decision GAP-023).

### 4.3 Investigation flow

- The user branches. Do not force a linear stepper.
- One collapsible panel (`.accordion`) for each line of enquiry.
- The evidence and the conclusion are on one page.
- Each panel state is in the URL, so the user can share the view.
- Details open in `.aq-side-panel`, never in a second modal.

### 4.4 Audit and defensible decision (AQ-AUD-01..05)

Any control that changes a regulatory or operational state uses this block.

```html
<div class="d-flex flex-wrap align-items-center gap-2 mb-3">
  <span class="badge badge-state-compliant"><span class="aq-icon" aria-hidden="true">check_circle</span>Validated</span>
  <span class="aq-icon text-body-secondary" aria-hidden="true">arrow_forward</span>
  <span class="badge badge-state-excluded"><span class="aq-icon" aria-hidden="true">block</span>Excluded</span>
</div>
<div class="mb-3">
  <label class="form-label aq-required" for="exReason">Reason</label>
  <select class="form-select mb-2" id="exReason" required>
    <option value="">Select a reason</option>
    <option>Sensor fouled</option>
    <option>Maintenance in progress</option>
    <option>Other (describe below)</option>
  </select>
  <label class="form-label" for="exNote">Note</label>
  <textarea class="form-control" id="exNote" rows="2"></textarea>
</div>
<p class="aq-provenance">Recorded as J. Patel · 2026-11-27T14:12Z</p>
<h3 class="aq-label mt-4">History</h3>
<ol class="list-group list-group-flush list-group-audit">
  <li class="list-group-item">
    <div class="d-flex flex-wrap align-items-center gap-2"><span>Provisional</span><span class="aq-icon aq-icon-sm text-body-secondary" aria-hidden="true">arrow_forward</span><span>Validated</span></div>
    <span class="aq-provenance">A. Okafor · 2026-11-26T09:30Z</span>
    <span>Calibration checked on site.</span>
  </li>
</ol>
```

Rules: the reason is required; the previous state stays visible after the change; never auto-save; the history is on the same view.

### 4.5 Filter bar

The active filters show as chips. Each chip has a remove button with an `aria-label`.

```html
<div class="d-flex flex-wrap align-items-center gap-2">
  <select class="form-select form-select-sm w-auto" aria-label="Asset type"><option>All asset types</option></select>
  <span class="badge badge-chip">State: Breach <button type="button" class="btn-close" aria-label="Remove filter State: Breach"></button></span>
  <button type="button" class="btn btn-link btn-sm">Clear all</button>
</div>
```

### 4.6 Date range

Use two `<input type="datetime-local">` fields with labels, plus preset buttons (24 h, 7 d, 30 d, Year to date). Show the resolved range in Mono with the zone: `2026-11-20T00:00Z – 2026-11-27T14:05Z`. A custom date-range picker is a gap (GAP-009).

---

## 5. Typed absence (AQ-ABS-01..05)

| Type | Markup | Tooltip must say |
| --- | --- | --- |
| Valid null | `<td class="aq-num aq-null"></td>` | "No value expected" |
| Missing | `<td class="aq-missing"></td>` (shows `NO DATA`) | Why it is missing, and the last good value |
| Excluded | `<td class="aq-num aq-excluded">3.02</td>` | The failed rule, and who excluded it |
| Unknown | `<td class="aq-unknown"></td>` (shows `?`) | What is needed to resolve it |

Each absence cell is a trigger for its reason (AQ-ABS-05):

```html
<td class="aq-missing">
  <button type="button" class="aq-absence-reason" data-bs-toggle="tooltip"
          data-bs-title="No reading from 02:00 to 05:15. Last good value 1.12 m at 01:45Z.">NO DATA</button>
</td>
```

When the cell has content (a button), the CSS does not add `NO DATA`, so write it in the button.

---

## 6. Checklist

Before you deliver a screen, run `python3 -I scripts/lint.py <files>`. Then check the items that a machine cannot check:

- [ ] The screen brief exists, and the screen answers its sentence (AQ-BRF-01).
- [ ] One block is promoted. The test: hide the chart; the answer is still visible (AQ-LAY-01).
- [ ] Spacing follows the four distances (AQ-LAY-02).
- [ ] Every value that a user can compare, copy, sort, or cite is in Mono (AQ-TYP-04).
- [ ] Numbers in a column have equal decimals. The unit shows once (AQ-CMP-04, AQ-FMT-02).
- [ ] Every timestamp is ISO 8601 with its offset, for example `2026-11-27T14:05Z` (AQ-FMT-01).
- [ ] Each absence is typed, and its reason is one interaction away (AQ-ABS-01, AQ-ABS-05).
- [ ] Each state change shows the previous and new state, the user, the time, and a required reason (AQ-AUD).
- [ ] Colour is never the only signal (AQ-COL-03).
- [ ] Keyboard: tab order, Escape closes the overlay, focus returns, Enter submits (AQ-A11Y-06).
- [ ] Light and dark themes both look correct (`data-bs-theme` on `<html>`).
- [ ] The layout works at 1024px, 1280px, and 1920px (AQ-LAY-05).
- [ ] Each part that is not in the library is reported (AQ-GOV-01).
- [ ] One primary button per container, one danger button per container, buttons right-aligned (AQ-CMP-01, AQ-CMP-11).
- [ ] Every empty state has a title, and a reason or next step where the product knows it (AQ-CMP-14).
