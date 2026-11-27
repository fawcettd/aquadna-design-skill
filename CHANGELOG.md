# Changelog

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
