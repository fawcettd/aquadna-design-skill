# Layouts and screen archetypes

Every AquaDNA screen sits in one shell, and each screen is one of seven archetypes (six working-UI archetypes and the brand page). Find the archetype first. Then copy the structure of its example.

> **Source of truth.** The shell values below are measured from the prototype (`fawcettd/krakenproto`, Kraken 0.7, `Sidebar.tsx` and `Header.tsx`). When the prototype and this file disagree, the prototype wins, and the gap log gets an entry.

---

## 1. Application shell (AQ-LAY-04)

```
+-----------+--------------------------------------------------+
| nav 280px | header 40px + 1px border: breadcrumb · client ·  |
| (80px     | version · help                                   |
| collapsed)+--------------------------------------------------+
| always    | main  (padding 24px)                             |
| dark      |  page header: title + primary action             |
|           |  workspace                                       |
+-----------+--------------------------------------------------+
```

| Part | Class | Size |
| --- | --- | --- |
| Shell grid | `.aq-shell` (`.is-collapsed` for the 80px nav). The navigation runs the full height; the header sits to its right. | full viewport |
| Header | `.aq-shell-header` | `--shell-header-height` 40px + 1px border, sticky, `--surface-raised` |
| Brand row | `.aq-shell-brand` at the top of the nav, with two `<img class="aq-logo">`: `aquadna-logo-reversed.svg` (`.aq-logo-lockup`) and `aquadna-symbol.svg` (`.aq-logo-symbol`) | Same height as the header row. Logo `--shell-logo-height` 28px. The CSS shows the symbol only when the nav is collapsed (AQ-BRD-05 to AQ-BRD-07). |
| Side navigation | `.aq-shell-nav` with `.nav.nav-shell` and Bootstrap `.nav-link` items (`.active` + `aria-current="page"`) | `--shell-sidebar-width` 280px (80px collapsed), 34px items, `--surface-nav` (dark in both themes). The active item is filled with `--action-primary`. |
| Main | `.aq-shell-main` | padding `--shell-content-padding` 24px. The dot-matrix page background (`--pattern-dots` on `--surface-page-dots`, AQ-LAY-07). |
| Page header | `.aq-page-header` + `.aq-page-title` | 32px gap below |

- Below 1280px, the navigation collapses to 80px (icons only, labels hidden). In the prototype, the user can also collapse it with a toggle bar on its right edge. Each link then needs `aria-label` or a tooltip.
- The active navigation item uses `aria-current="page"`.
- The page title is the only `h1`.
- In the prototype, the breadcrumb is in the header, not above the title. The skill example follows the product. (Differs from earlier skill versions.)
- Use the Bootstrap grid (`.row.g-4`) inside the main area. The shell itself is CSS Grid.

## 2. Breakpoints (AQ-LAY-05)

| Width | Who | Layout |
| --- | --- | --- |
| 1024px | Field engineer on a tablet | Navigation collapsed. One column for evidence. Tables scroll horizontally in `.aq-table-wrap`. |
| 1280px | Office laptop | Navigation collapsed by default. Two columns. |
| 1920px | Control room, analyst desktop | Navigation open. Up to three columns. Do not stretch a table wider than its content needs. |

Test at all three widths before you deliver.

---

## 3. The seven archetypes

Each archetype names its primary layer. Use the example as the starting structure.

### 3.1 Asset page — `examples/asset-page.html`

**Answers:** "Is this asset compliant now, and why?"

```
Breadcrumb: Region / Catchment / Site
Title: asset name + ID (Mono) + status badge          [primary action]
+-----------------------------+------------------------+
| PRIMARY: status stat card   | Metadata <dl>          |
| (.aq-card-primary)          | permit, type, location |
+-----------------------------+------------------------+
| SECONDARY: hydrograph card (threshold, gaps)         |
+------------------------------------------------------+
| Channel table              | Audit / recent decisions|
+------------------------------------------------------+
TERTIARY: provenance line — source, last update, validated to
```

### 3.2 Compliance dashboard

**Answers:** "Which assets are not compliant, and how many?"

- PRIMARY: one count of the breaches, with the period. Not six equal tiles.
- SECONDARY: a stat row (warning, out of service, missing data), then a register of the assets in breach, sorted by severity.
- TERTIARY: the reporting period, the data cut-off time, the regulation.
- Example: not yet built (GAP-007).

### 3.3 Investigation

**Answers:** "What caused this event, and what is the conclusion?"

- PRIMARY: the event summary and the current conclusion (or "Open").
- SECONDARY: one accordion panel for each line of enquiry. Each panel holds its evidence (chart, table) and a finding.
- Details open in `.aq-side-panel`. Every panel state is in the URL.
- The conclusion uses the audit block (AQ-AUD).
- Example: not yet built (GAP-007).

### 3.4 Register (list and filter)

**Answers:** "Which records match, and what state is each in?"

- PRIMARY: the result count and the active filters.
- SECONDARY: the table. The first column is the ID (Mono). The state column uses badges.
- Filter bar above the table. Pagination or a "Load more" below. Sticky header.
- Selecting a row opens a side panel, not a new page, when the user compares records.

### 3.5 Form (create or change a record)

**Answers:** "What will change, and is it valid?"

- One column, 560px maximum width for the fields.
- Group the fields with headings at 24-32px gaps (AQ-LAY-02).
- For a regulatory change: the audit block at the end, above the footer.
- The footer is sticky at the bottom of the form: cancel on the left, the primary action on the right.

### 3.6 Settings

**Answers:** "How is this configured, and who changed it last?"

- Left: a list of sections. Right: the section content.
- Each setting shows its current value, and the last change (user and time) in `.aq-provenance`.

---

### 3.7 Brand page (splash, sign-in, start) — `examples/sign-in.html`

**Answers:** "Where am I, and how do I get in?"

- `data-aq-surface="brand"` on `<html>`, and `assets/brand.css` loaded (AQ-BRD-01).
- Two columns: a brand panel on `--surface-nav` (the reversed logo at `--brand-logo-height`, eyebrow, hero, statement), and the task (the form) on the page surface. One column below 992px.
- The headline is Jacobs Chronos. The form, labels, buttons, and help text are IBM Plex Sans (AQ-BRD-04).
- Check the page with the font files absent (AQ-BRD-03).

---

## 4. Composition rules (summary)

- Three layers on each screen. Promote one block (AQ-LAY-01).
- Spacing: 4-8 one fact, 12-16 same group, 24-32 new group, 48-64 new context (AQ-LAY-02).
- Container: space, then divider, then border, then surface (AQ-LAY-03).
- Three or more data blocks: vary the form (AQ-LAY-06).
- Provenance goes to the edges: the card header meta, or a line below the primary stat.
