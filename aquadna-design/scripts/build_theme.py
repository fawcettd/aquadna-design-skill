#!/usr/bin/env python3
"""Generate the Bootstrap mapping in assets/aquadna-bs5.css from assets/bootstrap-map.json.

assets/bootstrap-map.json is the ONE place where Bootstrap names meet AquaDNA tokens.
This script writes, between the @generated markers in aquadna-bs5.css:

  1. the Bootstrap root variables (--bs-body-color, --bs-primary, --bs-primary-bg-subtle, …),
     declared on every theme selector, so that they follow the light and dark tokens;
  2. the --bs-*-rgb triplets for each theme (Bootstrap builds its alpha utilities from them,
     and a triplet cannot be computed from var() in CSS);
  3. theme-aware rules for the theme-colour families that Bootstrap compiles with fixed
     colours: .text-bg-*, .link-*, .btn-*, .btn-outline-*, .table-*, and component variables.
     Hover and active shades use color-mix() at run time, so they follow the theme.

scripts/build_scss.py writes the Sass side ($primary … in _aquadna-theme.scss) from the same file.

Usage:  python3 -I scripts/build_theme.py          (write)
        python3 -I scripts/build_theme.py --check  (exit 1 if out of date)
"""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from aqcolor import resolve_tokens, parse

ROOT = os.path.dirname(HERE)
TOKENS = os.path.join(ROOT, "assets", "tokens.css")
THEME = os.path.join(ROOT, "assets", "aquadna-bs5.css")
MAP = os.path.join(ROOT, "assets", "bootstrap-map.json")
START = "/* @generated bootstrap-map start"
END = "/* @generated bootstrap-map end */"
ALL_THEMES = ':root,\n[data-bs-theme="light"],\n[data-bs-theme="dark"]'

def load_map():
    return json.load(open(MAP, encoding="utf-8"))

def v(token):
    return f"var({token})"

def value(entry):
    return entry["value"] if isinstance(entry, dict) else entry

def shade(token, pct):
    # Toward --text-primary: darker in the light theme, lighter in the dark theme.
    return f"color-mix(in srgb, var({token}) {pct}%, var(--text-primary))"

def root_block(m):
    out = [ALL_THEMES + " {"]
    for section, entries in m["root"].items():
        out.append(f"  /* {section} */")
        for name, entry in entries.items():
            note = f"   /* {entry['note']} */" if isinstance(entry, dict) and entry.get("note") else ""
            out.append(f"  {name}: {value(entry)};{note}")
        out.append("")
    out.append("  /* theme colours -> semantic roles */")
    for name, t in m["theme"].items():
        out.append(f"  --bs-{name}: {v(t['token'])};")
    for suffix, key in (("text-emphasis", "emphasis"), ("bg-subtle", "bgSubtle"), ("border-subtle", "borderSubtle")):
        out.append("")
        for name, t in m["theme"].items():
            out.append(f"  --bs-{name}-{suffix}: {v(t[key])};")
    out.append("}")
    return out

def rgb_blocks(m):
    css = open(TOKENS).read()
    pairs = [(f"--bs-{n}-rgb", t["token"]) for n, t in m["theme"].items()] + list(m["rgb"].items())
    out = []
    for theme, sel in (("light", ':root,\n[data-bs-theme="light"]'), ("dark", '[data-bs-theme="dark"]')):
        t = resolve_tokens(css, theme)
        out.append(sel + " {")
        for bs, sem in pairs:
            r, g, b, _ = parse(t[sem])
            out.append(f"  {bs}: {r}, {g}, {b};")
        out.append("}")
    return out

def family_rules(m):
    out = ["/* Theme-colour families. Bootstrap compiles these with fixed colours from the Sass build;",
           "   these rules make them follow the tokens in both themes. */"]
    for n, t in m["theme"].items():
        solid = t.get("solid", True)
        fill = t["token"] if solid else t["bgSubtle"]
        on = t["on"] if solid else t["emphasis"]
        border = t["token"] if solid else t["borderSubtle"]
        out += [
            f".text-bg-{n} {{ color: {v(on)} !important; background-color: {'RGBA(var(--bs-' + n + '-rgb), var(--bs-bg-opacity, 1))' if solid else v(fill)} !important; }}",
            # Links are text: the emphasis (text) token, not the fill, so they pass 4.5:1.
            f".link-{n}, .link-{n}:hover, .link-{n}:focus {{ color: {v(t['emphasis'])} !important; text-decoration-color: {v(t['emphasis'])} !important; }}",
            f".btn-{n} {{",
            f"  --bs-btn-color: {v(on)}; --bs-btn-bg: {v(fill)}; --bs-btn-border-color: {v(border)};",
            f"  --bs-btn-hover-color: {v(on)}; --bs-btn-hover-bg: {shade(fill, 84)}; --bs-btn-hover-border-color: {shade(border, 84)};",
            f"  --bs-btn-active-color: {v(on)}; --bs-btn-active-bg: {shade(fill, 72)}; --bs-btn-active-border-color: {shade(border, 72)};",
            f"  --bs-btn-focus-shadow-rgb: var(--bs-{n}-rgb);",
            "  --bs-btn-disabled-color: var(--text-disabled); --bs-btn-disabled-bg: var(--surface-sunken); --bs-btn-disabled-border-color: var(--border-subtle);",
            "}",
            f".btn-outline-{n} {{",
            f"  --bs-btn-color: {v(t['emphasis'])}; --bs-btn-border-color: {v(border)};",
            f"  --bs-btn-hover-color: {v(on)}; --bs-btn-hover-bg: {v(fill)}; --bs-btn-hover-border-color: {v(border)};",
            f"  --bs-btn-active-color: {v(on)}; --bs-btn-active-bg: {shade(fill, 84)}; --bs-btn-active-border-color: {v(border)};",
            f"  --bs-btn-focus-shadow-rgb: var(--bs-{n}-rgb);",
            "  --bs-btn-disabled-color: var(--text-disabled); --bs-btn-disabled-bg: transparent; --bs-btn-disabled-border-color: var(--border-subtle);",
            "}",
            f".table-{n} {{",
            f"  --bs-table-color: var(--text-primary); --bs-table-bg: {v(t['bgSubtle'])}; --bs-table-border-color: {v(t['borderSubtle'])};",
            f"  --bs-table-striped-bg: {shade(t['bgSubtle'], 95)}; --bs-table-striped-color: var(--text-primary);",
            f"  --bs-table-active-bg: {shade(t['bgSubtle'], 90)}; --bs-table-active-color: var(--text-primary);",
            f"  --bs-table-hover-bg: {shade(t['bgSubtle'], 92)}; --bs-table-hover-color: var(--text-primary);",
            "  color: var(--bs-table-color); border-color: var(--bs-table-border-color);",
            "}",
        ]
    out.append("/* Component variables that Bootstrap compiles from $component-active-bg and similar. */")
    for sel, entries in m["components"].items():
        out.append(sel + " { " + " ".join(f"{k}: {v(t)};" for k, t in entries.items()) + " }")
    return out

def block():
    m = load_map()
    out = [START + " — scripts/build_theme.py from assets/bootstrap-map.json. Do not edit; change the map. */", ""]
    out += root_block(m) + [""] + rgb_blocks(m) + [""] + family_rules(m) + [END]
    return "\n".join(out)

def main():
    s = open(THEME).read()
    i, j = s.index(START), s.index(END) + len(END)
    new = s[:i] + block() + s[j:]
    if "--check" in sys.argv:
        if new != s:
            print("aquadna-bs5.css: the generated Bootstrap mapping is out of date. Run scripts/build_theme.py")
            return 1
        print("aquadna-bs5.css: generated Bootstrap mapping is current.")
        return 0
    open(THEME, "w").write(new)
    print("aquadna-bs5.css: generated Bootstrap mapping written.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
