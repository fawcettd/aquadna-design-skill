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
| `aquadna-design/library.html` | The AquaDNA Design System page: every part in every state, live contrast, status, and the gap log. Published at **https://fawcettd.github.io/aquadna-design-skill/** by `.github/workflows/pages.yml`. |
| `aquadna-design/scripts/` | `lint.py`, `check_tokens.py`, `build_theme.py`, `build_library.py` |
| `blazor/` | **Experimental.** `AquaDNA.Components`, a Razor Class Library for Blazor (.NET 8) that writes the library markup, with bUnit tests and a sample app. See `blazor/README.md`. |
| `aquadna-design/assets/bootstrap-map.json` | The one mapping between Bootstrap and the tokens. Generates the Sass theme colours and the run-time `--bs-*` variables. |
| `aquadna-design/dist/` | The tokens as W3C Design Tokens JSON (light and dark), for stacks without Bootstrap |
| `docs/architecture.md` | How the sources, generators, and outputs fit together, and how to use the design system on another stack |
| `docs/decisions.md` | Why the less obvious rules exist |
| `docs/token-adoption.md` | The plan to bring production code onto the tokens (proposal) |

## Shared foundations

**Where these foundations come from.** The AquaDNA and Flood Intelligence design teams devised these foundations together, to give both products a strong shared foundation built on the Jacobs brand: the same primitive colour ramps, taken from the Jacobs brand colours, and the same typefaces, IBM Plex Sans and IBM Plex Mono. Each product then builds its own semantic layer and components on these shared primitives. The two teams continue to develop them together, through the Jacobs Experience Library (AQ-GOV-02). A change to a shared foundation is agreed by both teams; a product-only need is recorded in the gap log.

## Use it

Open `aquadna-design/library.html` in a browser to see the system. Start a screen from the starter template. Before you share a screen, run:

```bash
python3 -I aquadna-design/scripts/lint.py path/to/your/screen.html
```

## Change it

Read [`CONTRIBUTING.md`](CONTRIBUTING.md). Every change to `assets/` must pass the checks in CI (`.github/workflows/aquadna-checks.yml`).

## Licence

MIT. Bootstrap (in `aquadna-design/vendor/`) is MIT, © The Bootstrap Authors. Jacobs Chronos is proprietary (© Jacobs, Dalton Maag EULA) and is not included.
