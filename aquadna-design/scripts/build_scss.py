#!/usr/bin/env python3
"""Build the AquaDNA Bootstrap: generate the Sass primitives from tokens.css,
then compile assets/scss/aquadna-bootstrap.scss with Dart Sass.

The result, vendor/aquadna-bootstrap.min.css, replaces stock bootstrap.min.css
in every AquaDNA page. It has the AquaDNA values, the extra AquaDNA utilities,
and none of the utilities that break the rules (AQ-GOV-03).

Usage:
  python3 -I scripts/build_scss.py --bootstrap <folder that holds bootstrap/scss> [--sass <sass binary>]
  Use Dart Sass 1.102.0 and Bootstrap 5.3.8 (the versions CI uses), so the output is identical.
  python3 -I scripts/build_scss.py --check      (only: the primitives partial is current)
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

def main(argv):
    text = primitives()
    if "--check" in argv:
        ok = os.path.exists(PARTIAL) and open(PARTIAL).read() == text
        print("scss primitives: current." if ok else "scss primitives: out of date. Run scripts/build_scss.py.")
        return 0 if ok else 1
    open(PARTIAL, "w").write(text)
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
