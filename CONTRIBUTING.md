# Contributing to the AquaDNA design skill

The skill is a product. Agents obey it exactly, so a small error in it becomes the same error on every screen. These rules apply to people and to agents.

## 1. What needs a pull request

| Change | Who approves | Also update |
| --- | --- | --- |
| A rule in `SKILL.md` (add, remove, change level) | Design lead | `CHANGELOG.md`, `docs/decisions.md` if the reason is not obvious, `scripts/lint.py` if a machine can check it |
| A token in `assets/tokens.css` | Design lead | Run `scripts/build_theme.py` and `scripts/check_tokens.py`. The library. |
| A primitive value | The Jacobs Experience Library owners: the AquaDNA design owner and the Flood Intelligence design lead. Change it in the Experience Library first, then export (AQ-GOV-02). | `tokens.css` by the export; the gap log if a product needs to differ |
| A component class in `assets/aquadna-bs5.css` | Design lead + one developer | `references/components.md`, `library.src.html` |
| A gap-log entry | Anyone | `library.src.html` (`GAPS`) |
| An example screen | Design lead | `references/layouts.md` |

## 2. Nothing new without approval

The design system exists to stop entropy. People and agents build screens from Bootstrap utilities, Bootstrap components, and library classes only (`SKILL.md` Section 7). **A new CSS rule, class, inline style, component, variant, token, or utility needs the design-system owner's approval first.** The lint enforces this (AQ-GOV-03), and CI fails on any new finding.

To ask, use the template in `SKILL.md` 7.2 (need, tried, why not, proposal, reuse, option). An approved addition goes into the design system, never into the screen:

| Addition | Where it goes |
| --- | --- |
| A utility (for example a new colour or spacing class) | The Sass map in `assets/scss/aquadna-bootstrap.scss`, then `scripts/build_scss.py` |
| A variant of a component | `assets/aquadna-bs5.css` (or the Sass map, for a Bootstrap component), the library, and `references/components.md` |
| A new component | `assets/aquadna-bs5.css`, the library in every state, and `references/components.md` |

Prefer, in this order: no addition (use what exists); a utility; a variant; a component.

## 2a. How to add a component (after approval)

1. **Check the gap log.** If the part is listed, take that entry.
2. **Write the rule first.** Add the rules to `references/components.md`, with IDs where a rule is new.
3. **Build it from existing tokens.** No new colour, size, or radius. If you need a new token, that is a separate change (see 1).
4. **Add it to the library** (`library.src.html`) in every state: default, hover, focus, disabled, error, loading, empty, and each absence type that applies. Light and dark.
5. **Set its status** in the `PARTS` array.
6. **Run the checks** (Section 4).
7. **Open a pull request** with screenshots in both themes.

## 3. Rules for any screen (people and agents)

- Start from `aquadna-design/templates/bs5-starter.html`.
- Write the screen brief (SKILL.md Section 1) before you design or code.
- Use only library classes and semantic tokens. A part that is not in the library gets the prefix `aq-local-` and a gap-log entry.
- Pass `scripts/lint.py` with 0 errors.
- An exception to a MUST rule needs the comment `aq-lint-ignore AQ-XXX-00` with a reason on that line, and a reviewer must agree.

## 4. Brand fonts

Jacobs Chronos is proprietary. Never commit a font file, and never publish one. To see it locally, follow `aquadna-design/vendor/brand-fonts/README.md`. `lint.py` fails if a Chronos font file is not git-ignored.

## 5. Checks

```bash
python3 -I aquadna-design/scripts/build_theme.py --check
python3 -I aquadna-design/scripts/type_scale.py --check
python3 -I aquadna-design/scripts/check_tokens.py
python3 -I aquadna-design/scripts/build_library.py
python3 -I aquadna-design/scripts/lint.py aquadna-design
```

CI runs the same commands on every pull request. `library.html` is generated: edit `library.src.html`, then run `build_library.py`.

## 6. Versions

The skill uses semantic versions in `SKILL.md`:

- **Major:** a rule or token is removed or changes meaning. Screens built on the old version can break.
- **Minor:** a new rule, token, component, or example.
- **Patch:** a correction that does not change a rule.

Each release has an entry in `CHANGELOG.md` that names the rule IDs and tokens that changed.
