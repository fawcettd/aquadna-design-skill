#!/usr/bin/env python3
"""Calculate the AquaDNA fluid type scale, and check that tokens.css agrees.

The design (Utopia):  14px at a 320px viewport, ratio 1.125
                      14px at a 1440px viewport, ratio 1.2
                      steps -2 to 5
The rem values are for a 14px root (html { font-size: 87.5% }), because the
product uses a 14px root. Utopia's own output assumes 16px. Do not paste it.

Usage:  python3 -I scripts/type_scale.py           print the CSS and a px table
        python3 -I scripts/type_scale.py --check   exit 1 if tokens.css differs
"""
import os, re, sys

ROOT_PX = 14
MIN_VW, MAX_VW = 320, 1440
MIN_BASE, MIN_RATIO = 14, 1.125
MAX_BASE, MAX_RATIO = 14, 1.2
STEPS = range(-2, 8)     # 6 and 7: brand pages only (AQ-BRD-01)
FLOOR_PX = 12            # AQ-TYP-05

def step(n):
    a, b = MIN_BASE * MIN_RATIO ** n, MAX_BASE * MAX_RATIO ** n
    slope = (b - a) / (MAX_VW - MIN_VW)
    intercept = a - slope * MIN_VW
    lo, hi = sorted([a, b])
    sign = "-" if slope < 0 else "+"
    css = f"clamp({lo/ROOT_PX:.4f}rem, {intercept/ROOT_PX:.4f}rem {sign} {abs(slope*100):.4f}vw, {hi/ROOT_PX:.4f}rem)"
    return css, a, b

def main():
    tokens = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "tokens.css")
    text = open(tokens).read()
    bad = 0
    for n in STEPS:
        css, a, b = step(n)
        m = re.search(rf"--step-{n}:\s*([^;]+);", text)
        have = re.sub(r"\s+", " ", m.group(1)).strip() if m else None
        ok = have == css
        bad += not ok
        if "--check" not in sys.argv:
            note = "  below 12px: not for text" if max(a, b) < FLOOR_PX else ("  floor 12px" if min(a, b) < FLOOR_PX else "")
            print(f"  --step-{n}: {css};   /* {a:5.2f}px at {MIN_VW} -> {b:5.2f}px at {MAX_VW}{note} */")
        elif not ok:
            print(f"tokens.css --step-{n} differs.\n  have: {have}\n  want: {css}")
    if "--check" in sys.argv:
        print("type scale: current." if not bad else "type scale: out of date.")
        return 1 if bad else 0
    return 0

if __name__ == "__main__":
    sys.exit(main())
