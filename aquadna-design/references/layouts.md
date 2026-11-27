# Layouts and screen archetypes

Every AquaDNA screen sits in one shell, and each screen is one of six archetypes. Find the archetype first. Then copy the structure of its example.

> **Source of truth.** The shell dimensions below are the design-system default. They are not yet compared with the current prototype (GAP-001). When the prototype and this file disagree, the prototype wins, and the gap log gets an entry.

---

## 1. Application shell (AQ-LAY-04)

```
+--------------------------------------------------------------+
| header 48px: brand · global search · environment · user      |
+-----------+--------------------------------------------------+
| nav 240px | main  (padding 24px)                             |
| (56px     |  breadcrumb                                      |
| collapsed)|  page header: title + primary action  --48px-->  |
|           |  workspace                                       |
+-----------+--------------------------------------------------+
```

| Part | Class | Size |
| --- | --- | --- |
| Shell grid | `.aq-shell` (`.is-collapsed` for 56px nav) | full viewport |
| Header | `.aq-shell-header` | `--shell-header-height` 48px, sticky |
| Side navigation | `.aq-shell-nav` with `.aq-nav-link` items | `--shell-sidebar-width` 240px, 40px items, 24px icons |
| Main | `.aq-shell-main` | padding `--shell-content-padding` 24px |
| Page header | `.aq-page-header` + `.aq-page-title` | 32px gap below |

- Below 1280px, the navigation collapses to 56px (icons only, labels hidden). Each link then needs `aria-label` or a tooltip.
- The active navigation item uses `aria-current="page"`.
- The page title is the only `h1`.
- Use the Bootstrap grid (`.row.g-4`) inside the main area. The shell itself is CSS Grid.

## 2. Breakpoints (AQ-LAY-05)

| Width | Who | Layout |
| --- | --- | --- |
| 1024px | Field engineer on a tablet | Navigation collapsed. One column for evidence. Tables scroll horizontally in `.aq-table-wrap`. |
| 1280px | Office laptop | Navigation collapsed by default. Two columns. |
| 1920px | Control room, analyst desktop | Navigation open. Up to three columns. Do not stretch a table wider than its content needs. |

Test at all three widths before you deliver.

---

## 3. The six archetypes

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

## 4. Composition rules (summary)

- Three layers on each screen. Promote one block (AQ-LAY-01).
- Spacing: 4-8 one fact, 12-16 same group, 24-32 new group, 48-64 new context (AQ-LAY-02).
- Container: space, then divider, then border, then surface (AQ-LAY-03).
- Three or more data blocks: vary the form (AQ-LAY-06).
- Provenance goes to the edges: the card header meta, or a line below the primary stat.
