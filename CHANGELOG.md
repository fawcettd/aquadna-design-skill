# Changelog

## 2.23.1 — 2026-12-08

### Changed

- **Design System site navigation:** text only (no icons), and the logo is centred horizontally. The navigation shows at full width from 992px. Below 992px it is hidden, because the specimens need about 500px. The group headings align with the links. This changes the library page only: the product shell (`.nav-shell`) keeps its icons and its collapsed rail.
- Bootstrap mapping cards: long monospace lines wrap (`text-wrap text-break`), so the page does not scroll sideways at 1024px.

## 2.23.0 — 2026-12-04

### Added

- **`references/personas.md`: mini personas for the 7 user roles**, for UK wastewater (England and Wales), December 2026. Each persona has who, work, pressures, and needs from AquaDNA. Every fact has a source number (S1–S18: legislation, Environment Agency reports and blogs, Defra guidance, the Skills England occupation standard, job adverts). Sources read in full are marked *Read*; sources seen only as search summaries are marked *Search*. Every design conclusion is marked **Inference**. No names, ages or photos.
- `references/philosophy.md` Section 2: a one-line summary for each role.
- Design System, philosophy section: each role card shows the summary and the main needs.
- `SKILL.md` Section 5: the new file.

## 2.22.1 — 2026-12-04

### Removed

- **The priority order of the principles** ("when two principles disagree, the higher one wins"), from `SKILL.md`, `references/philosophy.md` (old Section 4; Patterns to avoid is now Section 4, The family Section 5), and the Design System philosophy section. The five principles and their tests stay.

## 2.22.0 — 2026-12-03

The Experience Library neutrals of 2026-12.

### Changed

- **New neutral ramps** in `assets/tokens.css`, from the Jacobs Experience Library export:
  - `--ui-neutral-100…1200` (#FDFDFD → #333333): the light-theme ramp. Same values as the old `--ui-light-neutral-*`.
  - `--ui-neutral-alpha-200…1200`: white 4–72%. Same values as the old `--ui-light-neutral-alpha-*`.
  - `--ui-light-neutral-100…1200` (#FDFDFD → #B1B1B1): **new values**, light greys for the dark theme (text and marks).
  - `--ui-dark-neutral-100…1200` (#161616 → #999999): **new values**, the dark-theme surfaces and greys. The old `n100` and `0` stops are gone.
  - The old black alpha ramp (`--ui-dark-neutral-alpha-*`) is gone. The semantic layer mixes `--brand-core-black` with transparent instead (`color-mix(in srgb, var(--brand-core-black) 8%, transparent)`): same values. GAP-064.
- **Light theme: no visible change.** Every light-theme semantic token keeps its value.
- **Dark theme: kept the look.** Each dark token moved to the nearest new stop; 6 values are identical, the rest move by a few shades: page and on-primary text #272727 → #222222; primary text #C6C6C6 → #C8C8C8; secondary text #B6B6B6 → #BCBCBC; disabled and missing #747474 → #7F7F7F; unknown #858585 → #7F7F7F; inactive #959595 → #999999; missing/unknown text #A5A5A5 → #B1B1B1; nav #131313 → #101010. Every contrast pair still passes.
- **`assets/compat-prototype.css` / `scripts/token_aliases.py`:** aliases for the Experience Library export names (`--color-interface-*`, `--color-brand-*-pN-*`, 151 names, values checked) and for the prototype's older names. Old neutral names point to the new primitive at the same mapping; old black alpha names to the `color-mix()` value. `--rename` reports the black alpha names instead of renaming them.
- `scripts/aqcolor.py` reads `transparent` and `color-mix(…, transparent)`.
- Generated again: the Sass primitives and theme colours (`$secondary: $ui-neutral-1100` …; the compiled CSS is unchanged), the Bootstrap mapping, and the DTCG exports.

## 2.21.1 — 2026-12-03

### Fixed

- **Design System favicon on GitHub Pages:** a version on the favicon links (`?v=2.21.1`), so browsers replace a cached AquaDNA symbol; a 48×48 copy (exact 2× pixels) for high-density screens; a 180×180 `apple-touch-icon`. Also on the Pages index page.

## 2.21.0 — 2026-12-03

### Added

- **Design System: "Bootstrap mapping" section**, built from `assets/bootstrap-map.json` at build time (`build_library.py` injects the map and the generated Sass values):
  - "One map, two layers": the source, the Sass layer (build time), and the CSS layer (run time).
  - Theme colours: for each Bootstrap colour, the Sass value, the token, light and dark swatches, and the measured contrast of the text on the fill and of the text on the subtle fill, in both themes.
  - Live samples in a light and a dark panel: `.text-bg-*`, `.btn-*`, `.btn-outline-*`, `.link-*`, `.alert-*`.
  - Root variables by group, with light and dark chips; component variables; every `-rgb` triplet with its light and dark values.

## 2.20.0 — 2026-12-03

One mapping between Bootstrap and the tokens; exports for other stacks.

### Added

- **`assets/bootstrap-map.json`** — the one mapping from Bootstrap names to AquaDNA tokens (theme colours with their text, subtle fill, and border; root variables; `-rgb` triplets; component variables). Rule **AQ-TOK-10**.
- **Sass side generated:** `build_scss.py` writes `assets/scss/_aquadna-theme.scss` (`$primary: $brand-blue-p1; // --action-primary` …), imported by `aquadna-bootstrap.scss`. The compiled CSS is unchanged.
- **Run-time side generated:** `build_theme.py` now writes all Bootstrap root variables, both themes' `-rgb`, and theme-aware rules for `.text-bg-*`, `.link-*`, `.btn-*`, `.btn-outline-*`, `.table-*`, nav pills, and list-group (hover and active shades with `color-mix()`). Before, these were compiled with fixed light-theme colours, for example white text on the purple dark-theme primary.
- **`check_tokens.py`:** every token in the map must exist; every text-on-fill pair in the map is checked in both themes. In a browser, all 50 theme-colour elements (8 colours × 6 families, nav pills, list-group) reach 4.5:1 in light and dark.
- **`dist/tokens.light.json`, `dist/tokens.dark.json`** — W3C Design Tokens (DTCG) from `tokens.css` by `scripts/export_tokens.py`, for stacks without Bootstrap; 576 tokens each, semantic roles as aliases. Published with the Pages site. CI checks they are current.
- **`docs/architecture.md`** — sources, generators, outputs, consumers; how to change a value or a mapping; how to use the design system on another stack. `references/platform-mapping.md` 3.3 "Any other stack".

### Changed

- **Warning:** `.text-bg-warning` and `.btn-warning` use the subtle fill with the warning text colour, because no text colour reaches 4.5:1 on the light-theme orange. `.link-*` and outline buttons use the text colour, not the fill.
- **The artifact is renamed "AquaDNA Design System"** (page title and header, the Pages workflow, the README). The file is still `library.html`.
- **Design System favicon:** `assets/favicon/design-system.png` (24×24) for the Design System page and the Pages site. Product pages keep the AquaDNA symbol (`assets/logos/aquadna-symbol.svg`).

## 2.19.1 — 2026-12-03

### Added

- **The component library on GitHub Pages** (`.github/workflows/pages.yml`): on each push to `main` that changes the library or its files, the workflow publishes `library.html` with `assets/`, `vendor/`, `examples/`, and `templates/` to https://fawcettd.github.io/aquadna-design-skill/. It never publishes font files (AQ-BRD-02): the Jacobs Chronos files are git-ignored, and the workflow deletes any font file it finds. One-time setup: Settings → Pages → Source: GitHub Actions.

## 2.19.0 — 2026-12-03

### Added

- **AquaDNA.Components 0.2.0-experimental** (`blazor/`): the alert, the modal, and the form controls.
  - `AqAlert`: the kind decides the class, the icon, and the role (`alert` for an error, `status` otherwise); one action; an error cannot be dismissed (AQ-CMP-08).
  - `AqModal`: Bootstrap markup and JavaScript (focus trap, Escape, backdrop); `@bind-Visible`; ghost Cancel then a Primary or Danger action; `FormId` so the primary button submits a form in the body and validation runs; `StaticBackdrop` for a regulatory change; does not open over another modal (AQ-CMP-06); returns focus to the control that opened it (AQ-A11Y-06).
  - `AqTextField`, `AqNumberField<T>`, `AqTextArea`, `AqSelect<T>`, `AqCheckbox` (and switch), `AqRadioGroup<T>`: a visible label, `.aq-required`, the unit in an input group, Mono right-aligned numbers, help text, and an error below the control that stays until the value is correct (AQ-CMP-02). They work with an `EditForm` and `DataAnnotationsValidator`, or alone with `Error`. No Blazor `valid`/`modified` classes.
- 18 new bUnit tests (48 in total), including a real `EditForm` with validation and a check that every label points to its control. The sample app has an "Exclude reading" modal with a form, a warning alert, and a success alert; checked in Chromium: errors below the fields, Escape blocked by the static backdrop, focus back on the trigger, no backdrop left after closing.

## 2.18.0 — 2026-12-02

### Added

- **`blazor/` — AquaDNA.Components 0.1.0-experimental**, a Razor Class Library for Blazor (.NET 8). 20 components write the library markup with typed parameters: `AppShell`, `NavShellLink`, `PageHeader`, `AqButton`, `AqIcon`, `StatusBadge`, `AqCard`, `Stat`, `LabelValueList`/`LabelValue`, `FolderTabs`/`FolderTab`, `FilterBar`, `FilterChip`, `AbsenceCell`, `EmptyState`, `LoadingBar`, `AuditLog`/`AuditEntry`, `StateTransition`. Types: `AqState` (matches `$aq-states`), `AqButtonVariant`, `AqSize`, `AqIconSize`, `AqAbsence`, `AqFormat`.
- **Marked experimental:** `[assembly: Experimental("AQDNA001")]`, so every use is a build error until a project opts in with `NoWarn AQDNA001`; version `0.1.0-experimental`; a banner in `blazor/README.md`; the CI job is `continue-on-error`.
- The library serves the CSS and logos from `_content/AquaDNA.Components/`; the build copies them from `aquadna-design/`.
- 30 bUnit tests, including drift tests (enum vs Sass list, every written class exists in the approved CSS, the copied files are identical). A sample app (`blazor/samples/AquaDNA.Sample`) builds an asset page from the components only; checked in Chromium at 1440px and 1024px.
- Lint: Razor expressions inside `class` attributes are skipped (the component tests check them); `bin/`, `obj/`, and copied `aquadna-bootstrap.min.css` are skipped. CI lints `blazor/` too.

## 2.17.0 — 2026-12-02

Bootstrap first, for every component that has a Bootstrap equivalent.

### Changed

- **Side navigation:** `.nav.nav-shell` with Bootstrap `.nav-link` (was `.aq-nav-list`, `.aq-nav-link`).
- **Filter chip:** `.badge.badge-chip` with Bootstrap `.btn-close` (was `.aq-chip`).
- **Audit log:** `.list-group.list-group-flush.list-group-audit` with `.list-group-item`; the "who" line is `.aq-provenance` (was `.aq-audit-log`, `.aq-audit-who`).
- **Loading bar:** `.progress.progress-indeterminate` with a `.progress-bar` (was `.aq-progress`). It stops moving under reduced motion.
- **Layout-only patterns are utilities:** filter bar and state transition = `d-flex flex-wrap align-items-center gap-2`; primary stat wrapper = `d-flex flex-column gap-1`.
- Checked in the browser against the old classes: navigation identical; chip and audit log within 1–2px.
- Origin tags updated in the library and `components.md`.

### Added

- `references/platform-mapping.md` 3.2: **Blazor (.NET)** — a Razor Class Library writes the library markup, typed parameters (an `AqState` enum that matches `$aq-states`), no CSS isolation, Bootstrap JS through interop, lint in CI.
- The lint checks `.razor` and `.cshtml` files.

### Deprecated

- `.aq-nav-list`, `.aq-nav-link`, `.aq-chip`, `.aq-filter-bar`, `.aq-transition`, `.aq-audit-log`, `.aq-audit-who`, `.aq-progress`, `.aq-stat` stay as aliases. The lint warns (AQ-GOV-04).

### Kept as AquaDNA components (Bootstrap has no equivalent)

- App shell, empty state, typed absence cells, label-value list, stat label and value, provenance line, required marker, external link, chart frame and stack, logo, icon, type roles.

## 2.16.0 — 2026-12-02

### Changed

- **Status badges use Bootstrap's `.badge`.** Markup: `<span class="badge badge-state-breach"><span class="aq-icon">error</span>Breach</span>`. The base `.badge` gets the AquaDNA shape (22px, pill, weight 500, caption size, icon and gap, a 1px border); `.badge-state-{state}` sets the text, fill, border, and icon colour from the state tokens. The Sass build generates one state class for each entry in `$aq-states` (now with `excluded`), so the badge, the `.text-state-*` utilities, and the tokens cannot drift. The look is the same as before (checked property by property).
- A plain `.badge` keeps Bootstrap's contract (fill from a `bg-*` utility) for counts.
- The origin tag of the status badge is now "AquaDNA variant" (of Bootstrap `.badge`).

### Deprecated

- `.aq-badge` and `.aq-badge-*` stay as aliases. The lint warns (AQ-GOV-04).

## 2.15.1 — 2026-12-02

### Fixed

- The Sass build sets `$display-font-weight: 600` and `$lead-font-weight: 400`. Bootstrap's `.display-1`…`.display-6` and `.lead` used weight 300, which AQ-TYP-03 does not allow. The build now has no weight below 400.

## 2.15.0 — 2026-12-02

### Changed

- **Bootstrap 5.3.8**, the version the Kraken prototype uses (was 5.3.3). `vendor/aquadna-bootstrap.min.css` is rebuilt from Bootstrap 5.3.8 Sass. The JavaScript bundle links, the CI pin, and `build_scss.py` say 5.3.8. The two builds have the same class list.

### Added

- **Component origin tags.** The library shows a "Built with" row under each component section, with a tag for each part: Bootstrap + AquaDNA tokens, AquaDNA variant, AquaDNA utility, AquaDNA component, or External. The key is in Library status. `references/components.md` has the same table.

## 2.14.0 — 2026-12-02

### Added

- **Rules AQ-TOK-06 to AQ-TOK-09**: the token name grammar and the approved groups; one owner for each prefix (`--ui-*`, `--brand-*`, `--bs-*`, `--aq-*`, `$ui-*`, `$aq-*`); a utility class mirrors its token and uses `var(--token)`; utilities come only from the Sass map.
- `references/tokens.md` 0.2: approved groups, prefix owners, token-to-class table. New 0.4: how to connect a token to the Sass map (new family member, new family, change a Bootstrap utility), with the build and check commands.
- **`check_tokens.py` check 4**: fails on an unknown group, a `--bs-*` or `--aq-*` name in `tokens.css`, a state without all three suffixes, a `$aq-states` entry with no token, and a Sass primitive or hex value in a utility value.
- Library: prefix owners, token to class (with live samples), and the Sass map examples in the Token architecture section.

## 2.13.0 — 2026-12-02

### Added

- **Token architecture** (`references/tokens.md` Section 0, and a library section): the layers and who changes each one, the one-way flow, the naming grammar, an 8-step workflow for a new semantic token (with the subdued-alert example), and a "never" list. AQ-TOK-04 now needs approval first and points to the workflow.
- Library: semantic icons (check and cross) in the headers of the do and do-not tables.
- GAP-063: the term for quieting an alert (subdue, snooze, mute, acknowledge, suppress). "Subdue" is in the glossary as proposed.

## 2.12.2 — 2026-12-02

### Changed

- Defensibility test: an operator subdues an alert; a month later, anyone sees who subdued it and why.
- Density test: "breach" is now "overflow".
- Precision you can see: screens are responsive for every desk setup (field tablet, laptop, control-room monitors). The test now includes a resize from 1024px to 1920px.

## 2.12.1 — 2026-12-02

### Changed

- The principle tests for trust, defensibility, density with calm, and precision are now concrete examples (a sensor gap, an excluded reading, one breach in 200 assets, a slow load and dark mode).
- Removed "Every value has a source, a time, and a quality" and "One role, one task per screen" from the principle summaries.

## 2.12.0 — 2026-12-02

Plainer philosophy.

### Changed

- **Philosophy rewritten in plain English** (`SKILL.md` Section 2, `references/philosophy.md`, library). The "AquaDNA is / avoids" character copy is removed. "When principles conflict" is now "Priority order", with short rules and examples. The patterns to avoid stay, as a short table.
- **Users are a list of roles.** The moments and decisions are removed for now. The library shows each role as a card.
- The principle "Serve the moment" is now "Serve the task". The screen brief line `Moment:` is now `User:` (one role).
- "Jacobs brand" has no version number in the family diagram and the references.

## 2.11.0 — 2026-12-01

The AquaDNA logo.

### Added

- **Logo files** in `assets/logos/`: the lockup with a black logotype (light surfaces), the reversed lockup with a white logotype (the nav and brand panels), and the symbol only (the collapsed nav and favicons). They are separations of the supplied artwork; no paths are changed. The symbol keeps its colours in all files.
- **`.aq-logo`** (with `.aq-logo-lockup`, `.aq-logo-symbol`, `.aq-logo-brand`) and the tokens `--shell-logo-height` (28px) and `--brand-logo-height` (48px).
- **Rules AQ-BRD-05 to AQ-BRD-07**: use the supplied files; black or white logotype, the symbol never changes colour; left-aligned; 20px minimum height for the lockup; clear space.
- Library: a "Logo" section. Gap GAP-062: get the official variants and the clear-space rule from the Jacobs Brand Team.

### Changed

- The shell brand row (library, starter template, asset page) shows the reversed lockup at the top left. It shows the symbol when the nav is collapsed. The `water_drop` icon and the "AquaDNA" text are removed. The sign-in brand panel shows the reversed lockup.

## 2.10.0 — 2026-12-01

Utilities first, and nothing new without approval.

### Added

- **The AquaDNA Bootstrap build.** `assets/scss/aquadna-bootstrap.scss` uses Bootstrap's Sass maps to set the AquaDNA values, to **add** `.text-state-*`, `.bg-state-*`, `.border-state-*`, `.bg-surface-*`, `.font-tabular`, `.shadow-overlay`, and `.fs-1`…`.fs-6` on the fluid type roles, and to **remove** `.shadow`, `.shadow-sm`, `.shadow-lg`, `.rounded-1`…`.rounded-5`, `.fw-bold`, `.fw-bolder`, `.fw-light`, `.fw-lighter`. Compiled to `vendor/aquadna-bootstrap.min.css` by `scripts/build_scss.py`, which also generates `_aquadna-primitives.scss` from `tokens.css`. A switch puts the spacers on the 4px grid (GAP-060).
- **Rule AQ-GOV-03: stop and ask** before any new CSS rule, `<style>` block, inline style with a constant, unknown class, component, variant, token, or utility. `SKILL.md` Section 7 has the build order and the request template.
- **Lint:** an unknown class (not defined by the approved CSS) is an error; a `<style>` block, an inline style with a constant, and a CSS rule outside `assets/` are errors. AQ-CSS-01 is now an error, for HTML and React. New warning AQ-GOV-04 for deprecated classes.
- Library: a "Utilities first" section. CI: the Sass build must be current.
- `CONTRIBUTING.md` Section 2 (approval first), decision D-015, gap log GAP-060 (spacers) and GAP-061 (prototype CSS debt).

### Changed

- Every skill page loads `vendor/aquadna-bootstrap.min.css`. Stock Bootstrap CSS is removed from the skill.
- AQ-TOK-05: utility, component, library class, then stop and ask. AQ-SHP-01 allows `.rounded-circle` for avatars and status dots. AQ-SHP-02 names `.shadow-overlay`.
- `.aq-value-*` is deprecated; use `.text-state-*`. Removed in 3.0.


## 2.9.0 — 2026-12-01

Chart sizing and stacked time series.

- **Fill, share, then scroll (AQ-VIZ-08).** One chart fills its parent. Stacked charts share the parent height equally. At the floor, each chart stays at the floor and the stack scrolls inside its panel. The floor is 240px on the plot area only (`--chart-plot-min`), not on the whole chart. This replaces fixed slot floors such as 400px.
- **Shared time axis (AQ-VIZ-09).** One time range and zoom, one crosshair across the stack, time labels on the bottom chart only, and a fixed value-axis label width (`--chart-axis-label-width`, 56px).
- **Adding and removing (AQ-VIZ-10).** Maximum 4 charts; at the maximum, "Add chart" is disabled with the reason. A new chart scrolls into view and takes the focus. The layout is in the URL.
- **Maximise (AQ-VIZ-11).** One chart takes the height; the others collapse to 48px strips that keep their name and value; one action or Escape restores the stack.
- New tokens: `--chart-plot-min`, `--chart-stack-gap`, `--chart-stack-max`, `--chart-axis-label-width`, `--chart-time-axis-height`, `--chart-slot-collapsed`, `--chart-height-unbounded`.
- New classes: `.aq-chart-stack`, `.aq-chart-slot` (with header, title, readout, actions, plot), `.is-unbounded`, `.has-maximised`, `.is-maximised`.
- `components.md` 2.6.1 with the Highcharts settings. A working demo in the library.
- Gap log: GAP-058 (the prototype's fixed floors), GAP-059 (shared crosshair, bottom-only labels, and maximise in the prototype).


## 2.8.0 — 2026-11-30

### Changed

- Philosophy: the principles have no IDs. "It never is" is now a neutral "It avoids" list, and the patterns to avoid have neutral names. Each conflict rule has an example.
- Buttons follow the AquaDNA component library: variants Primary, Default, Ghost (new `.btn-ghost`), Danger, button with icon, icon button; sizes 0.25rem 0.5rem and 0.125rem 0.25rem; one primary and one danger per container; one type per group; right-aligned. Rules AQ-CMP-01 changed, AQ-CMP-10 to AQ-CMP-13 new. Cancel buttons are ghost buttons.
- Empty states follow the AquaDNA component library: title required; icon, body, and actions optional; 480px default, full width in a card or panel; off-platform links show the new-tab icon (`.aq-link-external`). Rule AQ-CMP-14 new; AQ-CMP-09 and AQ-ICN-02 changed (no illustrations until they exist, GAP-055).
- Voice: new Section 1.1 "Be precise wherever possible" and rule AQ-CNT-15, with a lint warning for vague words. The empty-state guidance follows the component library.

### Added

- The dot-matrix page background from the prototype: `--pattern-dots`, `--pattern-dots-size`, `--surface-page-dots`, on `.aq-shell-main` and `.aq-page-dots`. Rule AQ-LAY-07. AQ-SHP-03 allows this second pattern.
- Named chart colours and the severity heatmap from the prototype: `--dataviz-semantic-*`, `--dataviz-severity-*`.
- The origin of the foundations: devised with the Flood Intelligence design team, on the Jacobs brand, and developed together through the Jacobs Experience Library (`tokens.md`, README, library).
- Library: colours shown by family, with each token's value, its source primitive, and its use; click to copy. Every primitive ramp and all 33 chart palette families as strips, with the prototype's colour names.
- Gap log: GAP-055 (UI illustrations), GAP-056 (dark dot alpha), GAP-057 (no ghost button in the prototype).


## 2.7.0 — 2026-11-30

- The philosophy and the voice guide no longer compare AquaDNA with other products or systems (owner direction). The sources are recorded in `docs/decisions.md` (D-013).
- Lineage: the Jacobs brand, then the Jacobs Experience Library, then AquaDNA. New rule AQ-GOV-02: the parent wins; record a conflict in the gap log, do not diverge (GAP-051, D-014). The Experience Library owns the primitives.
- Confirmed AQ-CNT-10 and AQ-CNT-13 (GAP-054).
- Icons stay Material Symbols Sharp (GAP-050 deferred). Purple stays "modelled" (GAP-053 decided).
- The glossary now records how the prototype mixes terms (GAP-052).
- Gap-log status "Decided" (closed).


## 2.6.0 — 2026-11-30

The design philosophy, from the owner's answers, the Jacobs Brand Guidelines v8.3, the Flood Intelligence skill, and the IBM Carbon content guidelines.

### Added

- `references/philosophy.md`: the purpose, the seven users and their moments, five principles AQ-PHI-01 to AQ-PHI-05 (each with a reason and a test), the order for conflicts, the character (precise, quick, expertly built; never sluggish, generic, simplistic), what AquaDNA is never, the family (Jacobs, shared primitives, Flood Intelligence), and what it takes from Jacobs, Linear, Flood Intelligence, and Carbon.
- `references/voice.md`: expert to expert, composed. Tone by situation, rules AQ-CNT-01 to AQ-CNT-14, words to avoid, action labels, deletion by impact, notifications, error structure, empty states, alert text, a glossary, and a checklist.
- The screen brief has a new line: the user and the moment (AQ-BRF-01).
- Lint warnings for exclamation marks, casual or vague phrases (AQ-CNT-08), and vague button labels (AQ-CNT-03).
- Jacobs rules in `content.md`: a non-breaking space between a value and its unit, an en dash without spaces for a numeric range, and the UI icon rules.
- Library: a design philosophy section.
- Gap log: GAP-050 (icon family with Flood Intelligence), GAP-051 (the shared layer and lineage), GAP-052 (glossary review), GAP-053 (family differences), GAP-054 (two voice rules to confirm).

### Changed

- `SKILL.md` Section 2 is replaced by the principles with their tests. The intro names the purpose and all seven users. The description says React + Bootstrap, not Tailwind.
- The text rules move from `content.md` to `voice.md`.


## 2.5.0 — 2026-11-30

- Data quality "Failed" uses the warning badge, never red (GAP-023, option B). New rule AQ-COL-06.
- The token adoption plan is approved (GAP-031). New rule AQ-TOK-05: Bootstrap is the contract; then `.aq-*` classes; then semantic tokens.


## 2.4.0 — 2026-11-30

Owner decisions on the gap log.

### Changed

- **`--text-tertiary` removed (GAP-005).** Every use is now `--text-secondary`. `--bs-tertiary-color` maps to `--text-secondary`.
- **Timestamps are ISO 8601 with the offset (GAP-019):** `2026-11-27T14:05Z` in winter, `+01:00` in summer, in UK local time. All examples, the library, and AQ-FMT-01 changed. New lint warning AQ-FMT-01 for other formats.
- **Out of service is final and neutral (GAP-004):** no colour; the label and the icon carry the meaning.
- Warning colour (GAP-013) and amber for excluded (GAP-014) are confirmed.

### Added

- Library: three options for data quality "Failed" side by side, for the GAP-023 decision.
- Token adoption for production (GAP-031, proposal): `docs/token-adoption.md`, `assets/compat-prototype.css` (152 aliases from the prototype names), `scripts/token_aliases.py` (aliases and a safe 1:1 rename, dry run by default).
- Lint ratchet: `--write-baseline FILE` and `--baseline FILE`. A change fails only when a file gets a new finding for a rule.
- Gap-log statuses "Accepted risk" (GAP-006, GAP-012, GAP-048) and "Deferred" (GAP-041). New GAP-049 (the prototype formats times in the device time zone).


## 2.3.0 — 2026-11-30

### Changed — fluid type

- The fixed type sizes are replaced by a fluid scale, `--step--2` to `--step-5` (Utopia: 14px base, ratio 1.125 at 320px to 1.2 at 1440px). The rem values are recalculated for a 14px root.
- `aquadna-bs5.css` sets `html { font-size: 87.5% }` (14px, as in the prototype, and it keeps the user's browser text-size setting).
- Roles map to steps: page title step 4, display step 5, section step 3, subsection step 2, card title step 1, body and label step 0.
- New `--font-size-small: max(12px, var(--step--1))` for tables, captions, meta text, and badges. The fixed 13px table size is removed. `--step--2` is not for text.
- Line heights are unitless.
- New `scripts/type_scale.py` calculates and checks the steps. CI runs it.
- Lint: a fixed font size is a warning (AQ-TYP-02); `--step--2` as a font size is an error and `--step--1` alone is a warning (AQ-TYP-05). The rem floor is now for a 14px root.

### Added — brand typeface

- Jacobs Chronos as the parent brand typeface: `--font-brand`, `--font-brand-condensed`, brand-only `--step-6` and `--step-7`, and `assets/brand.css` (faces and `.aq-brand-*` roles).
- Rules AQ-BRD-01 to AQ-BRD-04, with lint checks.
- `vendor/brand-fonts/` (git-ignored; only its README is committed) and `.gitignore` rules for font files. The files are never committed, embedded, or published.
- `examples/sign-in.html`, the brand-page archetype (layouts.md 3.7).
- The library has a brand-typeface section that reports whether Jacobs Chronos or the fallback is in use, and a live table of the type steps.
- Gap log: GAP-046 (no Regular face), GAP-047 (prototype uses fixed sizes), GAP-048 (web licence not confirmed).


## 2.2.0 — 2026-11-30

Decisions by the owner on four differences with the prototype.

| Decision | Change |
| --- | --- |
| Type (GAP-026): adopt the prototype | Scale 12/14/16/20/24/30px (13px for tables). Weights 400, 500, 600. New roles: page title 30/600, section 24/600, subsection 20/600, card title 16/600, label 14/500, button 14/500, meta 12/500. New tokens `--font-weight-medium`, `--font-size-h3`, `--font-size-card-title`, `--font-size-table`. Body line height 21px. |
| Tables (GAP-027): adopt the prototype | Every cell in Mono 13px, header 13px/600 in the primary text colour, 48px rows (`--table-row-height`), cell padding 7px 14px. Dense rows 32px. |
| Icons (GAP-018, GAP-028): Material Symbols Sharp | `--font-icon`, the font link, the `.material-symbols-sharp` class, the rule, and the lint. Lucide and Material Symbols Outlined or Rounded are now lint errors. |
| Badges (GAP-029): keep the pill | No shape change. The badge weight is 500 (from the type decision), and its font follows the context (Mono in a table). |

New gap-log entries: GAP-044 (the prototype renders some type differently from its own tokens) and GAP-045 (the prototype still uses Lucide).


## 2.1.0 — 2026-11-30

Aligned with the product prototype (`fawcettd/krakenproto`, Kraken 0.7). The prototype is the source of truth for the UI. Each remaining difference is a gap-log entry (GAP-026 to GAP-043).

### Changed — to match the prototype

| Item | Was | Now |
| --- | --- | --- |
| Shell | header 48px, light navigation 240px / 56px, brand in the header | header 40px + 1px border, always-dark navigation 280px / 80px, 34px items, brand at the top of the navigation, breadcrumb in the header |
| Tabs | underline, weight 600 when active | folder tabs: 2px top rule, page fill, side borders, weight 400 in both states |
| Light surfaces | page #FAFAFA, card #FDFDFD | page light neutral 300 (#F7F7F7), card white |
| Dark surfaces | card dark neutral 100, sunken 0 | card dark neutral 0, sunken 200 |
| Dark primary | UI blue 800, white text | UI purple 500, dark text (`--text-on-primary`); focus ring purple 500 |
| Dark chart ramps | categorical and diverging midpoint only | all ramps, from the prototype's dark values |
| Dark series | `cat6light` | `cat6` dark values (as in the prototype) |
| `--bs-light` | `--surface-sunken` | `--surface-page` |
| Type tokens | rem | px (the prototype root font size is 14px) |
| React platform | Tailwind + shadcn/ui | React + Bootstrap 5.3; Tailwind legacy only |

### Added

- `--text-on-primary`, `--text-on-nav`, `--surface-nav`, `--surface-nav-hover`, `--shell-nav-item-height`, `--chart-dash-series-1..6`.
- Rules AQ-MOT-02 (no `transition: all`), AQ-CSS-01 (no constant inline styles in React), AQ-VIZ-06 (non-colour series encoding), AQ-VIZ-07 (Highcharts, slot-sized charts).
- AQ-SHP-02 allows a shadow on a map overlay and a command palette.
- Lint checks for AQ-MOT-02, AQ-CSS-01, and Lucide imports (AQ-ICN-01).
- The "Add data" dialog specification, from the prototype (GAP-008 stays open for markup).

### Not changed — decisions needed

Type weights and scale (GAP-026), table font (GAP-027), icon set (GAP-018, GAP-028), badge shape (GAP-029), token naming and the semantic layer (GAP-031), timestamp format (GAP-019).


## 2.0.0 — 2026-11-27

A major release. Some tokens change value, and the Bootstrap mapping moves to a file. Screens built on 1.2.0 must load `assets/aquadna-bs5.css` and must replace removed class patterns.

### Added

- Rule IDs for every rule (`AQ-TOK`, `AQ-COL`, `AQ-LAY`, `AQ-TYP`, `AQ-SHP`, `AQ-MOT`, `AQ-ABS`, `AQ-AUD`, `AQ-CMP`, `AQ-ICN`, `AQ-A11Y`, `AQ-VIZ`, `AQ-PLT`, `AQ-FMT`, `AQ-CNT`, `AQ-BRF`, `AQ-GOV`), with MUST and SHOULD levels.
- The screen brief (AQ-BRF-01), as a required step before code.
- `assets/aquadna-bs5.css`: the complete Bootstrap 5.3 theme for both themes, and the `.aq-*` component classes.
- `tokens.css` FOUNDATION block: fonts, weights, type scale, icon sizes, space, radius, borders, focus, motion, layers, shell, control and row heights, chart dash patterns.
- Semantic tokens: `-text` and `-bg` for every state; `--state-info`, `--state-missing`, `--state-inactive` (provisional); `--action-primary-hover/-active/-text/-mark/-bg`; `--action-danger*`; `--text-on-action`; `--surface-inverse`; `--pattern-missing`; `--chart-*`; `--dataviz-series-*`; `--dataviz-midpoint`.
- `references/layouts.md` (shell, breakpoints, six archetypes) and `references/content.md` (dates in UK local time, numbers, units, identifiers, text, Material Symbols icons).
- `templates/bs5-starter.html`, `examples/asset-page.html`.
- `library.html`: the component library with status and the gap log.
- `scripts/lint.py`, `scripts/check_tokens.py`, `scripts/build_theme.py`, `scripts/build_library.py`, and a CI workflow.
- `CONTRIBUTING.md`, `docs/decisions.md`, a pull request template.

### Changed — token values

| Token | Theme | Was | Now | Why |
| --- | --- | --- | --- | --- |
| `--text-tertiary` | light | light-neutral-1000 (2.7:1) | light-neutral-1100 | Contrast |
| `--text-secondary` | dark | dark-neutral-1000 | dark-neutral-1100 | Keep it above tertiary |
| `--text-tertiary` | dark | dark-neutral-800 (3.4:1) | dark-neutral-1000 | Contrast |
| `--text-disabled` | light / dark | 900 / 600 | 1000 / 700 | Visible, still exempt |
| `--state-warning` | light | brand-orange-p1 (2.9:1) | ui-orange-800 | Contrast of a mark (GAP-013) |
| `--state-excluded` | light / dark | ui-orange-700 / 500 | ui-yellow-1100 / 600 (amber) | Rules say amber; contrast (GAP-014) |
| `--state-unknown` | light | light-neutral-1000 | light-neutral-1100 | Contrast |
| `--action-primary` | dark | ui-blue-700 (white text 3.4:1) | ui-blue-800 | Contrast (GAP-015) |
| `--bs-warning`, `--bs-info` | both | brand orange p1, brand blue p2 | follow `--state-warning`, `--state-info` | One meaning per colour |

### Changed — rules

- Radius: 2px or a pill. The "maximum 4px" wording is removed.
- Shadow: overlays only. A sticky table header uses its border, not a shadow.
- Type: five sizes exist, a screen uses a maximum of four.
- Threshold and modelled lines have different dash patterns (tokens).
- Categorical series: use `--dataviz-series-*`. Green and red are series 5 and 6 (AQ-VIZ-05).
- The trigger word "Aqua" is removed from the skill description.
- Icons: Material Symbols Outlined (AQ-ICN-01).
- Timestamps: UK local time with the zone (AQ-FMT-01).

### Removed

- The hand-written `--bs-*` mapping in `platform-mapping.md` (it used hex values and did not work in dark panels).
- The Sass utilities example.
- The `text-bg-success` badge example. Use `aq-badge-*`.

### Fixed

See the `FIX-*` entries in the library gap log.

## 1.2.0

The version before this changelog started.
