# AquaDNA design skill

A design skill that lets coding agents (and people) build AquaDNA screens fast and the same way every time.

The skill is in [`aquadna-design/`](aquadna-design/). An agent loads [`aquadna-design/SKILL.md`](aquadna-design/SKILL.md) when a request mentions AquaDNA.

## What is in it

| Path | What it is |
| --- | --- |
| `aquadna-design/SKILL.md` | The rules, each with an ID (`AQ-TOK-01` and others), and the workflow |
| `aquadna-design/references/` | Tokens, components, layouts and archetypes, content and format, platform mapping |
| `aquadna-design/assets/tokens.css` | All tokens: primitives (Figma export), foundation, semantic roles for light and dark |
| `aquadna-design/assets/aquadna-bs5.css` | The Bootstrap 5.3 theme, and the `.aq-*` component classes |
| `aquadna-design/assets/brand.css` | The brand typeface (Jacobs Chronos) for splash, sign-in, and start pages. The font files are not in this repository. |
| `aquadna-design/templates/bs5-starter.html` | The file to start every Bootstrap 5 screen from |
| `aquadna-design/examples/` | Golden example screens. Agents copy their structure. |
| `aquadna-design/library.html` | The component library: every part in every state, live contrast, status, and the gap log |
| `aquadna-design/scripts/` | `lint.py`, `check_tokens.py`, `build_theme.py`, `build_library.py` |
| `docs/decisions.md` | Why the less obvious rules exist |
| `docs/token-adoption.md` | The plan to bring production code onto the tokens (proposal) |

## Use it

Open `aquadna-design/library.html` in a browser to see the system. Start a screen from the starter template. Before you share a screen, run:

```bash
python3 -I aquadna-design/scripts/lint.py path/to/your/screen.html
```

## Change it

Read [`CONTRIBUTING.md`](CONTRIBUTING.md). Every change to `assets/` must pass the checks in CI (`.github/workflows/aquadna-checks.yml`).

## Licence

MIT. Bootstrap (in `aquadna-design/vendor/`) is MIT, © The Bootstrap Authors. Jacobs Chronos is proprietary (© Jacobs, Dalton Maag EULA) and is not included.
