"""Shared colour helpers for the AquaDNA scripts. No dependencies.

resolve_tokens(css_text, theme) -> {name: '#RRGGBB' or 'rgba(...)'}
wcag(fg, bg) -> contrast ratio
apca(fg, bg) -> APCA-W3 0.1.9 Lc value (signed; use abs())
"""
import re

def _blocks(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    for m in re.finditer(r"([^{}]+)\{([^{}]*)\}", css):
        sel = " ".join(m.group(1).split())
        decls = dict(re.findall(r"(--[\w-]+)\s*:\s*([^;]+);", m.group(2)))
        yield sel, {k: v.strip() for k, v in decls.items()}

def resolve_tokens(css, theme="light"):
    """Flatten custom properties for a theme. Later blocks win, as in a browser."""
    raw = {}
    for sel, decls in _blocks(css):
        parts = [s.strip() for s in sel.split(",")]
        applies = ":root" in parts or f'[data-bs-theme="{theme}"]' in parts
        if applies:
            raw.update(decls)
    def res(v, depth=0):
        if depth > 20:
            return v
        return re.sub(r"var\((--[\w-]+)(?:\s*,\s*([^)]+))?\)",
                      lambda m: res(raw.get(m.group(1), m.group(2) or m.group(0)), depth + 1), v)
    return {k: res(v) for k, v in raw.items()}

def parse(c):
    c = c.strip()
    if c == "transparent":
        return (0, 0, 0, 0.0)
    m = re.match(r"color-mix\(in srgb,\s*(.+?)\s+([\d.]+)%\s*,\s*(.+)\)$", c)
    if m:
        a, p, b = parse(m.group(1)), float(m.group(2)) / 100, parse(m.group(3))
        if m.group(3).strip() == "transparent":     # colour at p% opacity
            return a[:3] + (round(a[3] * p, 4),)
        return tuple(round(a[i] * p + b[i] * (1 - p)) for i in range(3)) + (1.0,)
    if c.startswith("#"):
        h = c[1:]
        if len(h) == 3:
            h = "".join(x * 2 for x in h)
        return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) + (1.0,)
    m = re.match(r"rgba?\(([^)]+)\)", c)
    if m:
        p = [x.strip() for x in m.group(1).replace("/", ",").split(",")]
        a = float(p[3]) if len(p) > 3 else 1.0
        return tuple(int(float(x)) for x in p[:3]) + (a,)
    raise ValueError(f"cannot parse colour {c!r}")

def hexof(c):
    r, g, b, _ = parse(c) if isinstance(c, str) else c
    return f"#{r:02X}{g:02X}{b:02X}"

def blend(fg, bg):
    """Composite fg (maybe alpha) over an opaque bg. Returns an RGB tuple."""
    r, g, b, a = parse(fg) if isinstance(fg, str) else fg
    R, G, B, _ = parse(bg) if isinstance(bg, str) else bg
    return (round(r * a + R * (1 - a)), round(g * a + G * (1 - a)), round(b * a + B * (1 - a)), 1.0)

def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def wcag(fg, bg):
    f = blend(fg, bg); b = parse(bg) if isinstance(bg, str) else bg
    L = lambda t: 0.2126 * _lin(t[0]) + 0.7152 * _lin(t[1]) + 0.0722 * _lin(t[2])
    a, z = sorted([L(f), L(b)], reverse=True)
    return (a + 0.05) / (z + 0.05)

def apca(fg, bg):
    f = blend(fg, bg); b = parse(bg) if isinstance(bg, str) else bg
    Y = lambda t: sum(((t[i] / 255) ** 2.4) * k for i, k in enumerate((0.2126729, 0.7151522, 0.0721750)))
    def clamp(y):
        return y + (0.022 - y) ** 1.414 if y < 0.022 else y
    yt, yb = clamp(Y(f)), clamp(Y(b))
    if abs(yb - yt) < 0.0005:
        return 0.0
    if yb > yt:
        s = (yb ** 0.56 - yt ** 0.57) * 1.14
        return 0.0 if s < 0.1 else (s - 0.027) * 100
    s = (yb ** 0.65 - yt ** 0.62) * 1.14
    return 0.0 if s > -0.1 else (s + 0.027) * 100
