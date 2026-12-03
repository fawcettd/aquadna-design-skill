#!/usr/bin/env python3
"""Check the AquaDNA tokens. Run after any change to assets/.

1. Every var(--x) used in assets/ and the HTML files resolves to a defined token.
2. The -rgb block in aquadna-bs5.css is current (scripts/build_theme.py).
3. Contrast of each semantic pair, in both themes, meets its target.
5. Every token in assets/bootstrap-map.json exists; its text-on-fill pairs are in check 3.
4. Names (AQ-TOK-06 to AQ-TOK-09): every token in tokens.css starts with an
   approved group; every state has its three suffixes; every state in the
   Sass $aq-states list exists; Sass utility values use var(--token), never
   a Sass primitive or a hex value.

Targets (WCAG 2.2 AA is the gate; APCA Lc is reported for information):
  text   4.5:1   body text, captions, data, state text
  mark   3.0:1   icons, state marks, chart marks, focus ring (WCAG 1.4.11)

Usage:  python3 -I scripts/check_tokens.py [--quiet]
Exit 1 when a check fails.
"""
import glob, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from aqcolor import resolve_tokens, wcag, apca, hexof, blend, parse

ROOT = os.path.dirname(HERE)
TOKENS = os.path.join(ROOT, "assets", "tokens.css")

SURFACES = ["--surface-raised", "--surface-page", "--surface-sunken"]
TEXT = ["--text-primary", "--text-secondary"]
STATES = ["compliant", "warning", "breach", "info", "modelled", "missing", "unknown", "inactive"]

MAP = os.path.join(ROOT, "assets", "bootstrap-map.json")

def map_pairs():
    """Text-on-fill pairs from assets/bootstrap-map.json: .text-bg-*, .btn-*, and .alert-* in both themes."""
    import json
    m = json.load(open(MAP, encoding="utf-8"))
    for name, t in m["theme"].items():
        fill = t["token"] if t.get("solid", True) else t["bgSubtle"]
        on = t["on"] if t.get("solid", True) else t["emphasis"]
        yield on, fill, "text"
        if name not in ("light", "dark"):
            yield t["emphasis"], t["bgSubtle"], "text"      # .alert-*, .table-*
            yield t["emphasis"], "--surface-raised", "text"  # .link-*, .btn-outline-*
            yield t["emphasis"], "--surface-page", "text"

def map_tokens():
    import json
    m = json.load(open(MAP, encoding="utf-8"))
    names = set()
    for t in m["theme"].values():
        names |= {t[k] for k in ("token", "on", "emphasis", "bgSubtle", "borderSubtle")}
    names |= set(m["rgb"].values())
    for entries in m["components"].values():
        names |= set(entries.values())
    for entries in m["root"].values():
        for e in entries.values():
            names |= set(re.findall(r"var\((--[\w-]+)\)", e["value"] if isinstance(e, dict) else e))
    return names

def pairs():
    yield from map_pairs()
    for t in TEXT:
        for s in SURFACES:
            yield t, s, "text"
    for st in STATES:
        yield f"--state-{st}-text", "--surface-raised", "text"
        yield f"--state-{st}-text", "--surface-page", "text"
        yield f"--state-{st}-text", f"--state-{st}-bg", "text"
        yield f"--state-{st}", "--surface-raised", "decor" if st == "missing" else "mark"
    yield "--state-excluded", "--surface-raised", "mark"
    yield "--text-primary", "--state-excluded-bg", "text"
    yield "--action-primary-text", "--surface-raised", "text"
    yield "--action-primary-text", "--surface-page", "text"
    yield "--text-on-primary", "--action-primary", "text"
    yield "--text-on-primary", "--action-primary-hover", "text"
    yield "--text-on-primary", "--action-primary-active", "text"
    yield "--text-on-nav", "--surface-nav", "text"
    yield "--text-on-primary", "--surface-nav", "decor"
    yield "--text-on-action", "--action-danger", "text"
    yield "--text-on-action", "--action-danger-hover", "text"
    yield "--text-inverse", "--surface-inverse", "text"
    yield "--border-focus", "--surface-raised", "mark"
    yield "--border-focus", "--surface-page", "mark"
    yield "--action-primary-mark", "--surface-raised", "mark"
    yield "--action-primary-mark", "--surface-page", "mark"
    for i in range(1, 7):
        yield f"--dataviz-series-{i}", "--surface-raised", "mark"

TARGET = {"text": 4.5, "mark": 3.0, "decor": 0.0}

# Known failures that need a design decision. They print WARN, not FAIL.
# Each one has an entry in the gap log (library.html, section "Gap log").
KNOWN = {
    ("light", "--dataviz-series-3"): "GAP-012  cat6 yellow-700 is below 3:1 on a light surface",
    ("light", "--dataviz-series-5"): "GAP-012  cat6 green-700 is below 3:1 on a light surface",
}

def defined_names():
    names = set()
    for f in glob.glob(os.path.join(ROOT, "assets", "*.css")):
        names |= set(re.findall(r"(--[\w-]+)\s*:", open(f).read()))
    return names

def used_names():
    files = glob.glob(os.path.join(ROOT, "assets", "*.css")) + \
            glob.glob(os.path.join(ROOT, "**", "*.html"), recursive=True)
    used = {}
    for f in files:
        for n in re.findall(r"var\((--[\w-]+)", open(f).read()):
            used.setdefault(n, os.path.relpath(f, ROOT))
    return used

# AQ-TOK-06: the approved first word of a token name, by layer.
GROUPS = {
    "primitive":  {"ui", "brand"},
    "foundation": {"space", "radius", "step", "font", "line", "letter", "icon", "focus", "z",
                   "motion", "shell", "control", "table"},
    "semantic":   {"text", "surface", "border", "action", "state", "chart", "dataviz",
                   "pattern", "shadow"},
}
SCSS = os.path.join(ROOT, "assets", "scss", "aquadna-bootstrap.scss")

def check_names(css):
    fails = 0
    allowed = set().union(*GROUPS.values())
    defined = set(re.findall(r"(--[\w-]+)\s*:", css))
    for n in sorted(defined):
        group = n[2:].split("-")[0]
        if n.startswith(("--bs-", "--aq-")):
            print(f"FAIL  {n}: --bs-* and --aq-* names belong in aquadna-bs5.css, not tokens.css (AQ-TOK-07)"); fails += 1
        elif group not in allowed:
            print(f"FAIL  {n}: unknown group '{group}'. Use an approved group (AQ-TOK-06, references/tokens.md 0.2)"); fails += 1
    states = {m for m in re.findall(r"--state-([a-z]+)\s*:", css)}
    for st in sorted(states):
        for suf in ("", "-text", "-bg"):
            if f"--state-{st}{suf}" not in defined:
                print(f"FAIL  --state-{st}{suf} is missing: a state needs all three suffixes (AQ-TOK-06)"); fails += 1
    if os.path.exists(SCSS):
        scss = open(SCSS).read()
        m = re.search(r"\$aq-states:\s*([^;]+);", scss)
        for st in ([x.strip() for x in m.group(1).split(",")] if m else []):
            if st not in states:
                print(f"FAIL  $aq-states has '{st}', but tokens.css has no --state-{st} (AQ-TOK-09)"); fails += 1
        util = scss[scss.find("// ---------- 6."):scss.find("// ---------- 8.")]
        for ln, line in enumerate(util.splitlines(), 1):
            code = line.split("//")[0]
            if re.search(r"\$(ui|brand)-[\w-]+|#[0-9a-fA-F]{3,8}\b", code):
                print(f"FAIL  aquadna-bootstrap.scss utilities: '{code.strip()}' uses a primitive or a hex value. Use var(--semantic-token) (AQ-TOK-08)"); fails += 1
    return fails

def main():
    quiet = "--quiet" in sys.argv
    fails = 0
    css = open(TOKENS).read()

    # 1. references resolve. --bs-* names are defined by Bootstrap itself.
    names = defined_names()
    for n, f in sorted(used_names().items()):
        if n.endswith("-"):  # a name built in JavaScript, such as var(--step-${n})
            continue
        if n not in names and not n.startswith("--bs-") and not n.startswith("--aq-local-"):
            print(f"FAIL  undefined token {n}  (first used in {f})")
            fails += 1

    # 2. generated block
    r = subprocess.run([sys.executable, "-I", os.path.join(HERE, "build_theme.py"), "--check"],
                       capture_output=True, text=True)
    if r.returncode:
        print("FAIL  " + r.stdout.strip()); fails += 1

    # 4. names and the Sass map
    fails += check_names(css)

    # 5. every token in assets/bootstrap-map.json exists
    defined = defined_names()
    for n in sorted(map_tokens()):
        if n not in defined:
            print(f"FAIL  bootstrap-map.json uses {n}, which no file in assets/ defines"); fails += 1

    # 3. contrast
    for theme in ("light", "dark"):
        t = resolve_tokens(css, theme)
        if not quiet:
            print(f"\n      {'theme':5} {'foreground':28} {'background':24} {'ratio':>6} {'need':>5} {'Lc':>6}")
        for fg, bg, kind in pairs():
            if fg not in t or bg not in t:
                print(f"FAIL  {theme}: token missing: {fg if fg not in t else bg}"); fails += 1; continue
            bgc = hexof(blend(t[bg], t["--surface-raised"])) if "rgba" in t[bg] else t[bg]
            ratio, lc = wcag(t[fg], bgc), abs(apca(t[fg], bgc))
            ok = ratio >= TARGET[kind]
            known = KNOWN.get((theme, fg))
            flag = "ok   " if ok else ("WARN " if known else "FAIL ")
            if not ok and not known:
                fails += 1
            if not quiet or not ok:
                note = f"  {known}" if (known and not ok) else ""
                print(f"{flag} {theme:5} {fg:28} {bg:24} {ratio:6.2f} {TARGET[kind]:5.1f} {lc:6.1f}{note}")
    print(f"\n{'PASS' if not fails else 'FAIL'}: {fails} problem(s).")
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())
