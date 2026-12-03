# Token adoption plan for production (GAP-031)

**Status:** approved by the owner on 2026-11-30 (GAP-031). No production code changes until a team starts Phase 1.

## The problem

- Production uses Bootstrap. Developers mostly reach for Bootstrap classes and `--bs-*` variables.
- The colour values in the prototype and in the skill are the same (152 primitives), but the names differ: `--color-ui-blue-1100` against `--ui-blue-1100`.
- Components also use hex values directly. The lint finds 2,371 raw colour values in the prototype source.
- There is no semantic layer in production. A developer cannot tell if a red means "breach" or "delete".

## The recommendation

**Make Bootstrap the contract, and put the AquaDNA decisions behind it.** Developers keep the habits they have. The design system changes what those habits produce.

| Layer | What developers use | Who owns it |
| --- | --- | --- |
| 3. Component | Bootstrap classes (`.btn-primary`, `.table`, `.text-bg-danger`) and `--bs-*` variables. AquaDNA classes (`.aq-badge-*`, `.aq-null`) where Bootstrap has no part. | Developers |
| 2. Semantic | `--state-*`, `--surface-*`, `--text-*`, `--chart-*`. Only where Bootstrap has no variable for the meaning. | Design system |
| 1. Primitive | `--ui-*`, `--brand-*`. **Never in a component.** Only in `tokens.css`. | Figma export |

`aquadna-bs5.css` already maps layer 2 into Bootstrap. So a developer who writes `.btn-primary` or `.text-danger` gets the correct AquaDNA colour, in both themes, with no new names to learn. This gives most of the consistency at the lowest cost.

## Phases

Each phase can ship on its own. None of them breaks the build.

### Phase 1 — Load the system (1 day)

1. Load `tokens.css`, then `aquadna-bs5.css`, after the compiled Bootstrap.
2. Load `assets/compat-prototype.css` too. It defines every old `--color-*` name as an alias of the canonical name, so old code keeps working.
3. Record a lint baseline: `python3 -I scripts/lint.py src --write-baseline aq-lint-baseline.json`. Add `--baseline aq-lint-baseline.json` to CI. From then on, a change can fix old findings but cannot add new ones.

### Phase 2 — Rename the primitives (1 day, mechanical)

1. `python3 -I scripts/token_aliases.py --rename src` lists every old name (dry run). In the prototype today: 242 names in 7 files.
2. Add `--write` to rename. Each old name has exactly one new name, so the rename is safe.
3. Keep `compat-prototype.css` for one release, for code in other branches.

### Phase 3 — Remove raw values, one area at a time (ongoing)

1. For each raw hex value, use the first that fits: a Bootstrap class, a `--bs-*` variable, an AquaDNA class, a semantic token.
2. If no token fits, that is a gap in the design system. Add a gap-log entry. Do not add a primitive to the component.
3. The baseline makes the count go down and never up. Refresh the baseline only when the count falls.

### Phase 4 — Remove the compatibility file

When `grep -r -- "--color-ui-\|--color-brand-" src` finds nothing, delete `compat-prototype.css`.

## Why these names, and not the prototype's

- They are the names in the skill, the library, the lint, and the checks. One set of names in the tools that enforce consistency.
- They are shorter, and they have no repeated words (`--color-brand-blue-p1-blue`) and no double dash (`--color-ui-dark-neutral--100`), which is easy to mistype.
- The rename is mechanical and reversible.

If the owner prefers the prototype's names, the same script can generate the aliases the other way. The important decision is to choose one set and enforce it with the lint.

## Decisions for the owner

1. Approve the layer model (Bootstrap as the contract).
2. Approve the canonical primitive names (`--ui-*`, `--brand-*`).
3. Choose who owns the baseline file in production, and when Phase 1 starts.
