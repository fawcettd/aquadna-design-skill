#!/usr/bin/env python3
"""Export assets/tokens.css as W3C Design Tokens (DTCG) JSON, for stacks that do not use Bootstrap.

  dist/tokens.light.json   primitives, foundation, and semantic roles for the light theme
  dist/tokens.dark.json    the same, for the dark theme

Semantic roles are aliases to primitives ("{ui.light-neutral.1200}"), so a tool such as
Style Dictionary keeps the token architecture. A value that tokens.css computes (color-mix)
is exported as its resolved colour. Every token has its CSS name in $extensions.

tokens.css stays the source. Never edit dist/ by hand.

Usage:  python3 -I scripts/export_tokens.py          (write)
        python3 -I scripts/export_tokens.py --check  (exit 1 if out of date)
"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from aqcolor import parse, hexof, resolve_tokens

ROOT = os.path.dirname(HERE)
TOKENS = os.path.join(ROOT, "assets", "tokens.css")
DIST = os.path.join(ROOT, "dist")
EXT = "com.jacobs.aquadna"

def blocks(css):
    nc = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", nc):
        sel = [s.strip() for s in " ".join(m.group(1).split()).split(",")]
        yield sel, {k: " ".join(v.split()) for k, v in re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", m.group(2))}

def path_of(name):
    """--ui-light-neutral-1200 -> ['ui', 'light-neutral', '1200']; --state-breach-text -> ['state', 'breach-text']."""
    s = name[2:]
    if s.startswith(("ui-", "brand-")):
        parts = s.split("-")
        mid = "-".join(parts[1:-1])
        return [parts[0], mid, parts[-1]] if mid else [parts[0], parts[-1]]
    if s.startswith("dataviz-"):
        rest = s[8:]
        head, _, tail = rest.rpartition("-")
        return ["dataviz", head, tail] if head and tail.isdigit() else ["dataviz", rest]
    group, _, rest = s.partition("-")
    return [group, rest] if rest else [group]

def put(tree, path, leaf):
    for p in path[:-1]:
        tree = tree.setdefault(p, {})
        if "$value" in tree:  # a group and a token share a name: keep the token under "_"
            tree = tree.setdefault("_", {})
    tree[path[-1]] = leaf

COLOR = re.compile(r"^(#|rgba?\(|color-mix\()")

def leaf(name, raw, resolved, prims):
    ext = {EXT: {"css": f"var({name})"}}
    m = re.fullmatch(r"var\((--[\w-]+)\)", raw)
    if m:
        target = m.group(1)
        typ = "color" if COLOR.match(resolved.get(target, "")) or target.startswith(("--ui-", "--brand-")) else None
        return {"$type": typ or "string", "$value": "{" + ".".join(path_of(target)) + "}", "$extensions": ext}
    if COLOR.match(raw):
        r, g, b, a = parse(resolved[name])
        val = f"#{r:02X}{g:02X}{b:02X}" + (f"{round(a * 255):02X}" if a < 1 else "")
        if raw.startswith("color-mix"):
            ext[EXT]["computed"] = raw
        return {"$type": "color", "$value": val, "$extensions": ext}
    if re.fullmatch(r"-?[\d.]+px", raw):
        return {"$type": "dimension", "$value": raw, "$extensions": ext}
    if re.fullmatch(r"[\d.]+ms", raw):
        return {"$type": "duration", "$value": raw, "$extensions": ext}
    if re.fullmatch(r"[1-9]00", raw):
        return {"$type": "fontWeight", "$value": int(raw), "$extensions": ext}
    if re.fullmatch(r"-?[\d.]+", raw):
        return {"$type": "number", "$value": float(raw) if "." in raw else int(raw), "$extensions": ext}
    if raw.startswith("cubic-bezier("):
        return {"$type": "cubicBezier", "$value": [float(x) for x in re.findall(r"[\d.]+", raw)], "$extensions": ext}
    if name.startswith("--font-") and "," in raw:
        return {"$type": "fontFamily", "$value": [f.strip().strip('"') for f in raw.split(",")], "$extensions": ext}
    ext[EXT]["css-value"] = raw   # clamp(), gradients, shadows: kept as CSS
    return {"$type": "string", "$value": raw, "$extensions": ext}

def export(theme):
    css = open(TOKENS).read()
    raw = {}
    for sel, decls in blocks(css):
        if ":root" in sel or f'[data-bs-theme="{theme}"]' in sel:
            raw.update(decls)
    resolved = resolve_tokens(css, theme)
    tree = {"$description": f"AquaDNA design tokens, {theme} theme. GENERATED from aquadna-design/assets/tokens.css by scripts/export_tokens.py. Do not edit."}
    prims = {n for n in raw if n.startswith(("--ui-", "--brand-"))}
    for name in sorted(raw, key=lambda n: (n not in prims, n)):
        put(tree, path_of(name), leaf(name, raw[name], resolved, prims))
    return tree

def main():
    out = {f"tokens.{t}.json": json.dumps(export(t), indent=2, ensure_ascii=False) + "\n" for t in ("light", "dark")}
    if "--check" in sys.argv:
        bad = [f for f, text in out.items() if not os.path.exists(os.path.join(DIST, f)) or open(os.path.join(DIST, f)).read() != text]
        print("dist tokens: out of date: " + ", ".join(bad) + ". Run scripts/export_tokens.py." if bad else "dist tokens: current.")
        return 1 if bad else 0
    os.makedirs(DIST, exist_ok=True)
    for f, text in out.items():
        open(os.path.join(DIST, f), "w").write(text)
    print("dist/tokens.light.json and dist/tokens.dark.json written.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
