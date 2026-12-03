#!/usr/bin/env python3
"""Build library.html from library.src.html, and refresh the example hydrograph.

library.src.html is the source. It has no <html>/<head>/<body> tags, because
the artifact host wraps the page itself. This script writes:
  library.html            a complete document, for use from the repository
  --fragment <path>       the same content without the wrapper, for publishing

Usage:  python3 -I scripts/build_library.py [--fragment <path>]
"""
import json, math, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def make(idp="hg", W=960, H=260):
    X0,X1,Y0,Y1=56,W-16,16,H-40
    x=lambda h: X0+(X1-X0)*h/24
    y=lambda v: Y1-(Y1-Y0)*v/3.0
    level=lambda h: 0.95+0.2*math.sin(h/2.6)+1.825*math.exp(-((h-24)/2.2)**2)
    g0,g1=19.5,22.0
    seg1=[i/4 for i in range(0,int(g0*4)+1)]; seg2=[i/4 for i in range(int(g1*4),24*4+1)]
    mod=[i/4 for i in range(int(g0*4),int(g1*4)+1)]
    P=lambda seg,d=0:"M"+" L".join(f"{x(h):.1f},{y(level(h)+d):.1f}" for h in seg)
    thr=y(2.5); exh=14.25
    grid="".join(f'<line x1="{X0}" x2="{X1}" y1="{y(v):.1f}" y2="{y(v):.1f}"/>' for v in (0.5,1,1.5,2,2.5,3))
    ylab="".join(f'<text x="{X0-8}" y="{y(v)+4:.1f}" text-anchor="end">{v:.1f}</text>' for v in (0,1,2,3))
    xlab="".join(f'<text x="{x(h):.1f}" y="{Y1+18}" text-anchor="middle">{t}</text>' for h,t in [(0,"14:00"),(6,"20:00"),(10,"00:00"),(16,"06:00"),(22,"12:00")])
    xlab+=f'<text x="{x(10):.1f}" y="{Y1+33}" text-anchor="middle">27 Nov</text>'
    return f'''<svg class="aq-chart" viewBox="0 0 {W} {H}" role="img" aria-labelledby="{idp}Title {idp}Desc">
              <title id="{idp}Title">Level at Mill Lane CSO, channel CH-00418-L1, last 24 hours</title>
              <desc id="{idp}Desc">Level rises from 12:30Z to {level(24):.2f} m at 14:00Z, above the 2.50 m spill threshold. No data from 09:30 to 12:00Z; a modelled estimate is shown. One reading at 04:15Z is excluded.</desc>
              <defs>
                <pattern id="{idp}Hatch" width="6" height="6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
                  <line class="gap-hatch" x1="0" y1="0" x2="0" y2="6"/>
                </pattern>
              </defs>
              <g class="grid">{grid}</g>
              <rect class="gap-band" x="{x(g0):.1f}" y="{Y0}" width="{x(g1)-x(g0):.1f}" height="{Y1-Y0}"/>
              <rect x="{x(g0):.1f}" y="{Y0}" width="{x(g1)-x(g0):.1f}" height="{Y1-Y0}" fill="url(#{idp}Hatch)"/>
              <text x="{(x(g0)+x(g1))/2:.1f}" y="{Y0+14}" text-anchor="middle">NO DATA</text>
              <g class="axis"><line x1="{X0}" x2="{X1}" y1="{Y1}" y2="{Y1}"/><line x1="{X0}" x2="{X0}" y1="{Y0}" y2="{Y1}"/></g>
              <line class="threshold" x1="{X0}" x2="{X1}" y1="{thr:.1f}" y2="{thr:.1f}"/>
              <text class="threshold-label" x="{X0+8}" y="{thr-6:.1f}">Spill threshold 2.50 m</text>
              <path class="series series-1" d="{P(seg1)}"/>
              <path class="series series-1" d="{P(seg2)}"/>
              <path class="series modelled" d="{P(mod,0.04)}"/>
              <circle class="excluded-point" cx="{x(exh):.1f}" cy="{y(level(exh)+0.9):.1f}" r="4"><title>Excluded: 2.14 m at 2026-11-27T04:15Z. Spike rule.</title></circle>
              {ylab}{xlab}
              <text x="14" y="{(Y0+Y1)/2:.0f}" transform="rotate(-90 14 {(Y0+Y1)/2:.0f})" text-anchor="middle">Level (m)</text>
            </svg>'''


def aliases():
    """The direct source of each token (the var() it points to), per theme."""
    import json
    sys.path.insert(0, os.path.join(ROOT, "scripts"))
    from aqcolor import _blocks
    css = open(os.path.join(ROOT, "assets", "tokens.css")).read()
    out = {"light": {}, "dark": {}}
    for sel, decls in _blocks(css):
        parts = [x.strip() for x in sel.split(",")]
        for theme in ("light", "dark"):
            if ":root" in parts or f'[data-bs-theme="{theme}"]' in parts:
                for k, v in decls.items():
                    m = re.search(r"var\((--[\w-]+)", v)
                    if m and (k.startswith(("--text", "--surface", "--border", "--action", "--state", "--chart", "--dataviz", "--brand", "--ui"))):
                        out[theme][k] = m.group(1)
                    elif k in out[theme] and not m:
                        out[theme].pop(k, None)
    return json.dumps(out, separators=(",", ":"))

def bootstrap_map():
    """assets/bootstrap-map.json plus the generated Sass theme values, for the Bootstrap mapping section."""
    m = json.load(open(os.path.join(ROOT, "assets", "bootstrap-map.json"), encoding="utf-8"))
    sass = {}
    for line in open(os.path.join(ROOT, "assets", "scss", "_aquadna-theme.scss")):
        mm = re.match(r"\$([\w-]+):\s*([^;]+);", line)
        if mm:
            sass[mm.group(1)] = mm.group(2).strip()
    m["sass"] = sass
    m.pop("$description", None)
    return json.dumps(m, separators=(",", ":"), ensure_ascii=False)

def main():
    src = open(os.path.join(ROOT, "library.src.html")).read()
    body = src.replace("<!-- @hydrograph -->", make("lib"))
    body = body.replace("/* @token-aliases */", "const TOKEN_ALIASES = " + aliases() + ";")
    body = body.replace("/* @bootstrap-map */", "const BOOTSTRAP_MAP = " + bootstrap_map() + ";")
    title = re.search(r"<title>.*?</title>", body).group(0)
    rest = body.replace(title, "", 1)
    doc = ("<!doctype html>\n<!-- GENERATED from library.src.html by scripts/build_library.py. Do not edit. -->\n"
           '<html lang="en-GB" data-bs-theme="light">\n<head>\n<meta charset="utf-8">\n'
           '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
           + title + "\n</head>\n<body>\n" + rest + "\n</body>\n</html>\n")
    open(os.path.join(ROOT, "library.html"), "w").write(doc)
    print("library.html written.")
    if "--fragment" in sys.argv:
        out = sys.argv[sys.argv.index("--fragment") + 1]
        open(out, "w").write(body)
        print(out, "written.")
    # Keep the example hydrograph in step with the library.
    ex = os.path.join(ROOT, "examples", "asset-page.html")
    t = open(ex).read()
    t2 = re.sub(r'<svg class="aq-chart" viewBox="0 0 960 260".*?</svg>', lambda m: make("hg"), t, count=1, flags=re.S)
    if t2 != t:
        open(ex, "w").write(t2); print("examples/asset-page.html hydrograph refreshed.")

if __name__ == "__main__":
    main()
