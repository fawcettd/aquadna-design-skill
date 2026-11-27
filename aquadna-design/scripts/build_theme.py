#!/usr/bin/env python3
"""Regenerate the -rgb triplets in assets/aquadna-bs5.css from assets/tokens.css.

Bootstrap 5.3 builds .text-*, .bg-*, .border-* and alpha utilities from
--bs-*-rgb triplets. A triplet cannot be computed from var() in CSS, so this
script resolves each semantic token per theme and writes the numbers.

Usage:  python3 -I scripts/build_theme.py          (write)
        python3 -I scripts/build_theme.py --check  (exit 1 if out of date)
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from aqcolor import resolve_tokens, parse

ROOT = os.path.dirname(HERE)
TOKENS = os.path.join(ROOT, "assets", "tokens.css")
THEME = os.path.join(ROOT, "assets", "aquadna-bs5.css")

# Bootstrap rgb variable  ->  AquaDNA semantic token
MAP = [
    ("--bs-primary-rgb", "--action-primary"),
    ("--bs-secondary-rgb", "--text-secondary"),
    ("--bs-success-rgb", "--state-compliant"),
    ("--bs-info-rgb", "--state-info"),
    ("--bs-warning-rgb", "--state-warning"),
    ("--bs-danger-rgb", "--state-breach"),
    ("--bs-light-rgb", "--surface-sunken"),
    ("--bs-dark-rgb", "--surface-inverse"),
    ("--bs-body-color-rgb", "--text-primary"),
    ("--bs-body-bg-rgb", "--surface-page"),
    ("--bs-emphasis-color-rgb", "--text-primary"),
    ("--bs-secondary-color-rgb", "--text-secondary"),
    ("--bs-secondary-bg-rgb", "--surface-sunken"),
    ("--bs-tertiary-color-rgb", "--text-tertiary"),
    ("--bs-tertiary-bg-rgb", "--surface-sunken"),
    ("--bs-link-color-rgb", "--action-primary-text"),
    ("--bs-link-hover-color-rgb", "--action-primary-text"),
    ("--aq-raised-rgb", "--surface-raised"),
]
START, END = "/* @generated rgb start", "/* @generated rgb end */"

def block():
    css = open(TOKENS).read()
    out = [START + " — scripts/build_theme.py. Do not edit. */"]
    for theme, sel in (("light", ':root,\n[data-bs-theme="light"]'), ("dark", '[data-bs-theme="dark"]')):
        t = resolve_tokens(css, theme)
        out.append(sel + " {")
        for bs, sem in MAP:
            r, g, b, _ = parse(t[sem])
            out.append(f"  {bs}: {r}, {g}, {b};")
        out.append("}")
    out.append(END)
    return "\n".join(out)

def main():
    s = open(THEME).read()
    i, j = s.index(START), s.index(END) + len(END)
    new = s[:i] + block() + s[j:]
    if "--check" in sys.argv:
        if new != s:
            print("aquadna-bs5.css: the -rgb block is out of date. Run scripts/build_theme.py")
            return 1
        print("aquadna-bs5.css: -rgb block is current.")
        return 0
    open(THEME, "w").write(new)
    print("aquadna-bs5.css: -rgb block written.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
