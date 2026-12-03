#!/usr/bin/env python3
"""Build the AquaDNA Bootstrap: generate the Sass primitives from tokens.css,
then compile assets/scss/aquadna-bootstrap.scss with Dart Sass.

The result, vendor/aquadna-bootstrap.min.css, replaces stock bootstrap.min.css
in every AquaDNA page. It has the AquaDNA values, the extra AquaDNA utilities,
and none of the utilities that break the rules (AQ-GOV-03).

Usage:
  python3 -I scripts/build_scss.py --bootstrap <folder that holds bootstrap/scss> [--sass <sass binary>]
  Use Dart Sass 1.102.0 and Bootstrap 5.3.8 (the versions CI uses), so the output is identical.
  python3 -I scripts/build_scss.py --check      (only: the generated partials are current)

Generated partials (do not edit):
  assets/scss/_aquadna-primitives.scss   the primitives, from tokens.css
  assets/scss/_aquadna-theme.scss        $primary, $secondary, … from assets/bootstrap-map.json:
                                         each theme colour is the LIGHT value of its AQUADNA token,
                                         because Bootstrap's Sass needs real colours to compute
                                         shades and contrast. Run-time values (both themes) come
                                         from the CSS variables that build_theme.py writes.
"""
import os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
TOKENS = os.path.join(ROOT, "assets", "tokens.css")
PARTIAL = os.path.join(ROOT, "assets", "scss", "_aquadna-primitives.scss")
ENTRY = os.path.join(ROOT, "assets", "scss", "aquadna-bootstrap.scss")
OUT = os.path.join(ROOT, "vendor", "aquadna-bootstrap.min.css")

def primitives():
    css = open(TOKENS).read()
    first = css[:css.index("/* ---------- 3. DATA VISUALISATION RAMPS")]
    lines = ["// GENERATED from assets/tokens.css by scripts/build_scss.py. Do not edit.",
             "// Build-time copies of the primitives, for Bootstrap's Sass colour functions.",
             "// At run time, aquadna-bs5.css maps Bootstrap to the semantic tokens."]
    for name, val in re.findall(r"--((?:ui|brand)-[\w-]+)\s*:\s*([^;]+);", first):
        lines.append(f"${name}: {val.strip()};")
    return "\n".join(lines) + "\n"

THEME_PARTIAL = os.path.join(ROOT, "assets", "scss", "_aquadna-theme.scss")
MAP = os.path.join(ROOT, "assets", "bootstrap-map.json")

def theme():
    """$primary … = the light value of each mapped token, as a primitive reference where possible."""
    import json
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from aqcolor import parse
    css = open(TOKENS).read()
    nc = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    raw = {}
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", nc):
        sel = [x.strip() for x in m.group(1).split(",")]
        if ":root" in sel or '[data-bs-theme="light"]' in sel:
            raw.update({k: " ".join(v.split()) for k, v in re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", m.group(2))})
    def sass_value(token):
        val = raw[token]
        seen = 0
        while (mm := re.fullmatch(r"var\((--[\w-]+)\)", val)) and seen < 20:
            name = mm.group(1)
            if name.startswith(("--ui-", "--brand-")):
                return "$" + name[2:]
            val, seen = raw[name], seen + 1
        from aqcolor import resolve_tokens, hexof
        return hexof(resolve_tokens(css, "light")[token]).lower()
    m = json.load(open(MAP, encoding="utf-8"))
    lines = ["// GENERATED from assets/bootstrap-map.json and assets/tokens.css by scripts/build_scss.py. Do not edit.",
             "// Bootstrap's Sass theme colours = the light value of each AquaDNA token. Bootstrap computes",
             "// shades and contrast from them at build time; aquadna-bs5.css maps the run-time values (both themes)."]
    for name, t in m["theme"].items():
        lines.append(f"${name + ':':10} {sass_value(t['token'])};   // {t['token']}")
    return "\n".join(lines) + "\n"

def main(argv):
    text, theme_text = primitives(), theme()
    if "--check" in argv:
        ok = (os.path.exists(PARTIAL) and open(PARTIAL).read() == text
              and os.path.exists(THEME_PARTIAL) and open(THEME_PARTIAL).read() == theme_text)
        print("scss partials: current." if ok else "scss partials: out of date. Run scripts/build_scss.py.")
        return 0 if ok else 1
    open(PARTIAL, "w").write(text)
    open(THEME_PARTIAL, "w").write(theme_text)
    if "--bootstrap" not in argv:
        print(__doc__); return 2
    load = argv[argv.index("--bootstrap") + 1]
    sass = argv[argv.index("--sass") + 1] if "--sass" in argv else "sass"
    r = subprocess.run([sass, "--style=compressed", "--no-source-map", "--quiet-deps", "--silence-deprecation=import",
                        "--silence-deprecation=global-builtin", "--silence-deprecation=color-functions", "--silence-deprecation=mixed-decls",
                        f"--load-path={load}", ENTRY, OUT], capture_output=True, text=True)
    if r.returncode:
        print(r.stderr); return 1
    print(f"vendor/aquadna-bootstrap.min.css written ({os.path.getsize(OUT) // 1024} KB).")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
