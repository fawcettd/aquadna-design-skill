#!/usr/bin/env python3
"""AquaDNA lint. Finds breaks of the rules in SKILL.md, by rule ID.

Usage:  python3 -I scripts/lint.py <file or folder> [...]
        python3 -I scripts/lint.py --list         (print the rules it checks)

Checks .html, .htm, .css, .scss, .jsx, .tsx, .js, .ts, .vue, .svelte, .razor, .cshtml files.
The token files (assets/tokens.css, assets/aquadna-bs5.css) are the only files
that may hold raw colour values, so the lint skips them.

To accept one line on purpose, add the comment  aq-lint-ignore AQ-XXX-00
on that line, with a reason. A reviewer must agree.

Exit 0 = no errors. Exit 1 = errors. Warnings do not fail the run.

For an existing codebase with old findings (a ratchet, as in the prototype):
  python3 -I scripts/lint.py src --write-baseline aq-lint-baseline.json
  python3 -I scripts/lint.py src --baseline aq-lint-baseline.json
The second command fails only when a file gets a new finding for a rule.
"""
import os, re, sys

EXT = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".js", ".ts", ".vue", ".svelte", ".razor", ".cshtml"}
SKIP_FILES = {"aquadna-bootstrap.min.css", "tokens.css", "aquadna-bs5.css", "brand.css", "compat-prototype.css", "aquadna-bootstrap.scss", "_aquadna-primitives.scss"}
SKIP_DIRS = {"node_modules", ".git", "dist", "build", ".next", "vendor", "bin", "obj"}

NAMED = ("red|blue|green|yellow|orange|purple|pink|gray|grey|black|white|navy|teal|"
         "maroon|olive|lime|aqua|cyan|magenta|fuchsia|silver|gold|indigo|violet|brown|coral|crimson|salmon|tomato")
COLOR_PROPS = r"(?:color|background(?:-color)?|border(?:-(?:top|right|bottom|left))?(?:-color)?|outline(?:-color)?|fill|stroke|stop-color|box-shadow|text-decoration-color|caret-color|accent-color)"

RULES = []
def rule(rid, level, desc, pattern, flags=re.I, when=None):
    RULES.append((rid, level, desc, re.compile(pattern, flags), when))

def is_bs5(text):
    return not re.search(r"bootstrap@4|bootstrap/4\.|bootstrap-4|bootstrap\.min\.css\?v=4", text)

# AQ-TOK — tokens
rule("AQ-TOK-01", "error", "Raw colour value. Use a semantic token.",
     r"(?<![\w&-])#[0-9a-f]{3,8}\b(?![\w-]*\s*[:=]\s*['\"]?\w)|\b(?:rgba?|hsla?|oklch|oklab|lab|lch)\(\s*[\d.]")
rule("AQ-TOK-01", "error", "Named colour. Use a semantic token.",
     COLOR_PROPS + r"\s*:\s*[^;\"'}]*\b(?:" + NAMED + r")\b(?![-\w])")
rule("AQ-TOK-02", "error", "Primitive token in a component. Use a semantic token (Layer 2).",
     r"var\(\s*--(?:ui|brand)-")
rule("AQ-TOK-03", "warning", "Bootstrap colour utility. Prefer an AquaDNA class (badge-state-*, text-state-*) that states the meaning.",
     r"class(?:Name)?\s*=\s*[\"'][^\"']*\b(?:text-bg-(?:success|danger|warning|info|primary)|bg-(?:success|danger|warning|info)|text-(?:success|danger|warning|info))\b")

# AQ-SHP — shape and elevation
rule("AQ-SHP-01", "error", "Radius is not 2px or a pill. Use var(--radius) or var(--radius-pill).",
     r"border-radius\s*:(?!\s*(?:0\b|0px|var\(--radius|var\(--bs-border-radius|50%|inherit|unset))[^;]+")
rule("AQ-SHP-01", "error", "Bootstrap rounded utility changes the radius.",
     r"\bclass(?:Name)?\s*=\s*[\"'][^\"']*(?<![\w-])rounded-(?:[1-5]|top|bottom|start|end)(?![\w-])")
rule("AQ-SHP-02", "error", "Shadow on a component. Shadows are for overlays only: var(--shadow-overlay).",
     r"box-shadow\s*:(?!\s*(?:none|var\(--shadow-overlay\)|inset\b|var\(--bs-))[^;]+")
rule("AQ-SHP-02", "error", "Bootstrap shadow utility. Use .shadow-overlay on an overlay only.",
     r"\bclass(?:Name)?\s*=\s*[\"'][^\"']*(?<![\w-])shadow(?:-sm|-lg)?(?![\w-])")
rule("AQ-SHP-03", "error", "Gradient in the UI chrome. Only the patterns --pattern-missing and --pattern-dots may be used.",
     r"(?<!repeating-)(?:linear|radial|conic)-gradient\(")

# AQ-TYP — type
rule("AQ-TYP-01", "error", "Font family is not IBM Plex. Use var(--font-sans) or var(--font-mono).",
     r"font-family\s*:(?!\s*(?:var\(--font-|var\(--bs-font|inherit|\"?IBM Plex|'IBM Plex))[^;]+")
rule("AQ-TYP-03", "error", "Bold weight. Use 400, 500, or 600 only (700 is for brand pages only).",
     r"font-weight\s*:\s*(?:bold|bolder|[7-9]00)\b|\bfw-(?:bold|bolder)\b|font-(?:bold|extrabold|black)\b", when="not-brand")
# The root is 14px, so 12px = 0.8571rem. Smaller rem values are below the floor.
rule("AQ-TYP-05", "error", "Text smaller than 12px.",
     r"font-size\s*:\s*(?:(?:[0-9]|1[01])(?:\.\d+)?px|0?\.(?:[0-7]\d*|8[0-4]\d*|85[0-6]\d*)rem)\b")
rule("AQ-TYP-05", "error", "--step--2 is below 12px. It is not for text.",
     r"font-size\s*:\s*var\(--step--2\)")
rule("AQ-TYP-05", "warning", "--step--1 alone is 11.7px on wide screens. Use var(--font-size-small), which has the 12px floor.",
     r"font-size\s*:\s*var\(--step--1\)")
rule("AQ-TYP-02", "warning", "Fixed font size. Use a role token (--font-size-*) or a step (--step-*), so the text scales.",
     r"font-size\s*:\s*\d+(?:\.\d+)?(?:px|rem|em|pt)\b(?![^;]*aq-lint-fixed-size)")

# AQ-BRD — brand typeface (Jacobs Chronos)
rule("AQ-BRD-01", "error", "Jacobs Chronos in a working-UI file. The brand typeface is for splash, sign-in, start, and marketing pages only. Mark a brand page with data-aq-surface=\"brand\".",
     r"font-family\s*:[^;]*(?:Jacobs\s*Chronos|AquaDNA Brand)|var\(--font-brand|var\(--step-[67]\)|class(?:Name)?\s*=\s*[\"'][^\"']*\baq-brand-", when="not-brand")
rule("AQ-BRD-02", "error", "Jacobs Chronos must not be embedded or loaded from a web host (EULA). Use local() and a local file only.",
     r"(?:url\(\s*['\"]?(?:data:|https?:)[^)]*(?:chronos|Chronos))|(?:Chronos[^;]*url\(\s*['\"]?(?:data:|https?:))")

# AQ-CMP — components
rule("AQ-CMP-04", "error", "Striped or bordered table. Use one horizontal 1px line.",
     r"(?<![\w-])table-(?:striped|bordered|striped-columns)\b")
rule("AQ-CMP-06", "warning", "Two modals in one file. Check that no modal opens inside a modal.",
     r"class(?:Name)?\s*=\s*[\"'][^\"']*\bmodal-dialog\b", when="count>1")
rule("AQ-CMP-08", "error", "Error in a toast. Errors stay on the screen in an alert.",
     r"class(?:Name)?\s*=\s*[\"'][^\"']*(?:(?<![\w-])toast\b[^\"']*(?:danger|error|breach)|(?:danger|error|breach)[^\"']*(?<![\w-])toast\b)")

# AQ-ICN — icons
rule("AQ-ICN-01", "error", "Icon set is not Material Symbols Sharp.",
     r"\bclass(?:Name)?\s*=\s*[\"'][^\"']*\b(?:bi bi-|fa[srb]? fa-|fa-solid|glyphicon|feather-|lucide-|material-icons\b|material-symbols-(?:outlined|rounded)\b)")
rule("AQ-ICN-01", "error", "Icon set is not Material Symbols Sharp. lucide-react is imported.",
     r"from\s+['\"]lucide-react['\"]")
rule("AQ-ICN-02", "error", "Emoji in the UI.",
     r"[\U0001F300-\U0001FAFF☀-➿]", flags=0)

# AQ-MOT — motion
rule("AQ-MOT-01", "error", "Motion longer than 200 ms. Use var(--motion-fast) or var(--motion-base).",
     r"(?:transition|animation)(?:-duration)?\s*:[^;]*\b(?:(?:2[0-9][1-9]|2[1-9]\d|[3-9]\d\d|\d{4,})ms|(?:0?\.(?:[3-9]|2[1-9])|[1-9](?:\.\d+)?)s)\b(?![^;]*aq-lint-motion-ok)")
rule("AQ-MOT-02", "error", "transition: all. Name the properties. Animate opacity and transform where you can.",
     r"transition(?:-property)?\s*:\s*all\b")
rule("AQ-CSS-01", "error", "Inline style object with a constant value. Use a Bootstrap utility or a library class; if none fits, stop and ask (AQ-GOV-03).",
     r"style=\{\{(?![^}]*(?:\$\{|width:\s*[a-zA-Z_]|height:\s*[a-zA-Z_]|left:\s*[a-zA-Z_]|top:\s*[a-zA-Z_]))", when="jsx")
rule("AQ-MOT-01", "error", "Spring or bounce easing.",
     r"cubic-bezier\([^)]*(?:-\d|\b1\.[0-9]*[1-9])|ease-in-out-back|bounce|elastic")

# AQ-ABS — absence
rule("AQ-ABS-01", "warning", "Empty table cell. Type the absence: aq-null, aq-missing, aq-excluded or aq-unknown.",
     r"<td(?![^>]*\baq-(?:null|missing|excluded|unknown)\b)[^>]*>\s*</td>")
rule("AQ-ABS-01", "warning", "N/A or a blank placeholder. Type the absence.",
     r">\s*(?:N/?A|n/a|null|undefined|NaN|--)\s*<")

# AQ-FMT — format
rule("AQ-FMT-01", "warning", "Timestamp not in ISO 8601. Use 2026-11-27T14:05Z (or +01:00 in summer).",
     r"\b\d{4}-\d{2}-\d{2} \d{2}:\d{2}|\b\d{2}:\d{2}(?::\d{2})? (?:GMT|BST|UTC)\b")

# AQ-CNT — voice (references/voice.md). Text between tags only.
rule("AQ-CNT-08", "warning", "Exclamation mark in UI text. AquaDNA is composed.",
     r">[^<>{}]*[A-Za-z0-9)]![^<>{}=]*<")
rule("AQ-CNT-08", "warning", "Casual or vague phrase. State what happened, where, and what to do.",
     r">[^<>{}]*\b(?:Oops|Whoops|Uh oh|Yay|Something went wrong|An error occurred|successfully)\b", flags=re.I)
rule("AQ-GOV-04", "warning", "Deprecated class .aq-value-*. Use the utility .text-state-* (same colour, one way to do it).",
     r"(?<![\w-])aq-value-(?:compliant|warning|breach|modelled)\b")
rule("AQ-GOV-04", "warning", "Deprecated class .aq-badge / .aq-badge-*. Use Bootstrap .badge with .badge-state-* (same look, generated from the Sass build).",
     r"class(?:Name)?=[\"'{][^\"'}]*(?<![\w-])aq-badge(?:-[a-z]+)?(?![\w-])")
rule("AQ-GOV-04", "warning", "Deprecated class. Use the Bootstrap version: .aq-nav-list/.aq-nav-link -> .nav.nav-shell .nav-link; .aq-chip -> .badge.badge-chip + .btn-close; .aq-filter-bar, .aq-transition -> d-flex flex-wrap align-items-center gap-2; .aq-audit-log -> .list-group.list-group-flush.list-group-audit; .aq-audit-who -> .aq-provenance; .aq-progress -> .progress.progress-indeterminate; .aq-stat -> d-flex flex-column gap-1.",
     r"class(?:Name)?=[\"'{][^\"'}]*(?<![\w-])aq-(?:nav-list|nav-link|chip|filter-bar|transition|audit-log|audit-who|progress|stat)(?![\w-])")
rule("AQ-CNT-15", "warning", "Vague word in UI text. Give the exact value, time, count, or cause where it is known.",
     r">[^<>{}]*\b(?:recently|a few|a while|some (?:readings|data|assets|issues|errors|problems)|soon|shortly|a problem|an issue)\b", flags=re.I)
rule("AQ-CNT-03", "warning", "Vague button label. Use a verb and an object.",
     r"<button[^>]*>\s*(?:OK|Ok|Okay|Submit|Yes|No|Continue|Go)\s*</button>")

# AQ-PLT — platform
BS4_IN_BS5 = (r"(?<![\w-])(?:text-(?:left|right)|[mp][lr]-(?:[0-5]|auto)\b|form-group|form-row|custom-(?:select|control|checkbox|radio|switch|file|range)|"
              r"sr-only|badge-pill|badge-(?:primary|secondary|success|danger|warning|info|light|dark)|text-monospace|float-(?:left|right)|"
              r"font-weight-(?:bold|normal|light)|no-gutters|card-deck|jumbotron|media-body)\b")
rule("AQ-PLT-01", "error", "Bootstrap 4 class in a Bootstrap 5 file.", r"class(?:Name)?\s*=\s*[\"'][^\"']*" + BS4_IN_BS5, when="bs5")
rule("AQ-PLT-01", "error", "Bootstrap 4 data attribute in a Bootstrap 5 file. Use data-bs-*.",
     r"\bdata-(?:toggle|target|dismiss|parent|ride|slide)=", when="bs5")
rule("AQ-PLT-02", "error", "Bootstrap 5 class in a Bootstrap 4.6 file.",
     r"class(?:Name)?\s*=\s*[\"'][^\"']*(?<![\w-])(?:text-(?:start|end)|[mp][se]-[0-5]|btn-close|visually-hidden|form-select|font-monospace|rounded-pill|text-bg-\w+)\b",
     when="bs4")

# AQ-A11Y — accessibility (structural; the page-level checks run in the browser)
rule("AQ-A11Y-03", "error", "Icon-only button with no aria-label.",
     r"<button(?![^>]*aria-label)[^>]*>\s*<span[^>]*(?:aq-icon|material-symbols)[^>]*>[^<]*</span>\s*</button>")
rule("AQ-A11Y-04", "warning", "Material Symbol with no aria-hidden. Decorative icons must be hidden from screen readers.",
     r"<span(?![^>]*aria-hidden)(?![^>]*role=\"img\")[^>]*class=\"[^\"]*(?:aq-icon|material-symbols-sharp|material-symbols-outlined)[^\"]*\"[^>]*>")
rule("AQ-A11Y-05", "error", "Placeholder used as the only label.",
     r"<input(?![^>]*\bid=)(?![^>]*aria-label)(?![^>]*type=\"(?:hidden|checkbox|radio|submit|button)\")[^>]*placeholder=")


def label_check(text):
    """AQ-A11Y-01: each input, select and textarea with an id needs <label for=id> or aria-label."""
    out = []
    labels = set(re.findall(r"<label[^>]*\bfor=\"([^\"]+)\"", text)) | set(re.findall(r"htmlFor=\"([^\"]+)\"", text))
    for m in re.finditer(r"<(input|select|textarea)\b([^>]*)>", text):
        attrs = m.group(2)
        if re.search(r"type=\"(?:hidden|submit|button|reset)\"", attrs):
            continue
        if re.search(r"aria-label(?:ledby)?=", attrs):
            continue
        idm = re.search(r"\bid=\"([^\"]+)\"", attrs)
        # an input wrapped in a <label> is labelled
        before = text[max(0, m.start() - 300):m.start()]
        wrapped = before.rfind("<label") > before.rfind("</label>")
        if wrapped or (idm and idm.group(1) in labels):
            continue
        out.append((text.count("\n", 0, m.start()) + 1, "AQ-A11Y-01", "error",
                    f"<{m.group(1)}> has no label. Add <label for> or aria-label."))
    return out


# ---------- AQ-GOV-03: no new CSS, no unknown classes ----------
HERE_DIR = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.dirname(HERE_DIR)
_KNOWN = None

def known_classes():
    """Every class that the approved CSS defines: the AquaDNA Bootstrap build,
    the theme file, and the brand file. Any other class is new, and needs approval."""
    global _KNOWN
    if _KNOWN is None:
        _KNOWN = set()
        for rel in ("vendor/aquadna-bootstrap.min.css", "assets/aquadna-bs5.css", "assets/brand.css"):
            p = os.path.join(SKILL_ROOT, rel)
            if os.path.exists(p):
                css = re.sub(r"/\*.*?\*/", "", open(p).read(), flags=re.S)
                css = re.sub(r"url\([^)]*\)", "", css)
                _KNOWN |= set(re.findall(r"\.(-?[_a-zA-Z][\w-]*)", css))
        # state classes that Bootstrap JavaScript adds or reads
        _KNOWN |= {"show", "showing", "hiding", "collapsing", "fade", "active", "disabled", "was-validated", "is-invalid", "is-valid",
                   "material-symbols-sharp"}
    return _KNOWN

STATIC_CLASS = re.compile(r"""\bclass(?:Name)?\s*=\s*(?:"([^"{}$]*)"|'([^'{}$]*)')""")

def gov_check(path, text, lines, specimen):
    out = []
    is_css = path.endswith((".css", ".scss"))
    if is_css:
        # A CSS file outside assets/ that defines selectors is new CSS.
        for i, line in enumerate(lines, 1):
            if re.match(r"\s*[.#\[a-zA-Z*:][^{;]*\{\s*$", line) and not line.strip().startswith(("@", ":root", "html", "body")) and "aq-lint-ignore AQ-GOV-03" not in line:
                out.append((i, "AQ-GOV-03", "error", "New CSS rule. Use Bootstrap utilities and library classes. A new rule needs the design-system owner's approval: stop and ask."))
        return out
    known = known_classes()
    for i, line in enumerate(lines, 1):
        if "aq-lint-ignore AQ-GOV-03" in line:
            continue
        if not specimen and re.search(r"<style[\s>]", line):
            out.append((i, "AQ-GOV-03", "error", "<style> block in a screen. Use Bootstrap utilities and library classes; if none fits, stop and ask."))
        if not specimen and re.search(r"""\sstyle\s*=\s*["'](?!\s*--)[^"']*:""", line):
            out.append((i, "AQ-CSS-01", "error", "Inline style with a constant value. Use a Bootstrap utility or a library class; if none fits, stop and ask (AQ-GOV-03)."))
        for m in STATIC_CLASS.finditer(line):
            value = m.group(1) or m.group(2) or ""
            if path.endswith((".razor", ".cshtml")):
                # Razor expressions are computed classes; the component tests check them (blazor/tests).
                value = re.sub(r"@\([^)]*\)?|@[\w.]+(?:\([^)]*\))?", " ", value)
                value = " ".join(t for t in value.split() if not re.search(r"[@()?:,]", t))
            for c in value.split():
                if c in known or c.startswith("js-") or (specimen and c.startswith("lib-")):
                    continue
                if c.startswith("aq-local-"):
                    out.append((i, "AQ-GOV-03", "warning", f"Local class .{c}. A local part needs the owner's approval before it ships."))
                else:
                    out.append((i, "AQ-GOV-03", "error", f"Unknown class .{c}: not a Bootstrap class, not a utility, not a library class. Do not invent classes; stop and ask."))
    return out

def lint_file(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    bs5 = is_bs5(text)
    # A brand page, or the component library (a specimen of every surface)
    brand = 'data-aq-surface="brand"' in text or 'data-aq-surface="specimen"' in text
    is_css = path.endswith((".css", ".scss"))
    findings = []
    lines = text.split("\n")
    for rid, level, desc, rx, when in RULES:
        if when == "bs5" and not bs5: continue
        if when == "bs4" and bs5: continue
        if when == "jsx" and not path.endswith((".jsx", ".tsx")): continue
        if when == "not-brand" and brand: continue
        if is_css and rid in ("AQ-PLT-01", "AQ-PLT-02", "AQ-ABS-01", "AQ-A11Y-03", "AQ-A11Y-04", "AQ-A11Y-05"):
            continue
        if when == "count>1":
            hits = list(rx.finditer(text))
            if len(hits) > 1:
                ln = text.count("\n", 0, hits[1].start()) + 1
                if f"aq-lint-ignore {rid}" not in lines[ln - 1]:
                    findings.append((ln, rid, level, desc))
            continue
        for i, line in enumerate(lines, 1):
            if f"aq-lint-ignore {rid}" in line:
                continue
            if rx.search(line):
                findings.append((i, rid, level, desc))
    if not is_css:
        findings += [f for f in label_check(text) if f"aq-lint-ignore {f[1]}" not in lines[f[0] - 1]]
    specimen = 'data-aq-surface="specimen"' in text
    findings += gov_check(path, text, lines, specimen)
    return sorted(set(findings))


def walk(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for f in files:
                if os.path.splitext(f)[1] in EXT and f not in SKIP_FILES:
                    yield os.path.join(root, f)


FONT_EXT = (".ttf", ".otf", ".woff", ".woff2")

def font_check(paths):
    """AQ-BRD-02: a Jacobs Chronos font file must be git-ignored. The repo is public."""
    import subprocess
    out = []
    for p in paths:
        for root, dirs, files in (os.walk(p) if os.path.isdir(p) else [(os.path.dirname(p) or ".", [], [os.path.basename(p)])]):
            dirs[:] = [d for d in dirs if d not in {".git", "node_modules"}]
            for f in files:
                if f.lower().endswith(FONT_EXT) and "chronos" in f.lower():
                    fp = os.path.join(root, f)
                    r = subprocess.run(["git", "check-ignore", "-q", fp], cwd=os.path.dirname(os.path.abspath(fp)), capture_output=True)
                    if r.returncode != 0:
                        out.append(fp)
    return out

def main(argv):
    if "--list" in argv:
        seen = set()
        for rid, level, desc, _, _ in RULES:
            if (rid, desc) not in seen:
                print(f"{rid:11} {level:8} {desc}"); seen.add((rid, desc))
        print("AQ-A11Y-01  error    Form control with no label.")
        return 0
    # Ratchet for an existing codebase: --write-baseline FILE records today's
    # counts per file and rule; --baseline FILE fails only when a count goes up.
    baseline_out = baseline_in = None
    if "--write-baseline" in argv:
        k = argv.index("--write-baseline"); baseline_out = argv[k + 1]; del argv[k:k + 2]
    if "--baseline" in argv:
        k = argv.index("--baseline"); baseline_in = argv[k + 1]; del argv[k:k + 2]
    if not argv:
        print(__doc__); return 2
    errors = warnings = files = 0
    counts = {}
    report = []
    for path in walk(argv):
        if os.path.basename(path) in SKIP_FILES:
            continue
        files += 1
        for line, rid, level, desc in lint_file(path):
            report.append(f"{path}:{line}: {level}: {rid} {desc}")
            key = f"{os.path.relpath(path)}|{rid}"
            counts[key] = counts.get(key, 0) + 1
            if level == "error": errors += 1
            else: warnings += 1
    for fp in font_check(argv):
        report.append(f"{fp}:1: error: AQ-BRD-02 Proprietary font file is not git-ignored. It must never be committed (public repository, Dalton Maag EULA).")
        counts[f"{os.path.relpath(fp)}|AQ-BRD-02"] = 1
        errors += 1
    if baseline_out:
        import json
        json.dump(dict(sorted(counts.items())), open(baseline_out, "w"), indent=1)
        print(f"Baseline written: {baseline_out} ({sum(counts.values())} findings in {len(counts)} file-rule pairs).")
        return 0
    if baseline_in:
        import json
        base = json.load(open(baseline_in))
        worse = {k: (base.get(k, 0), v) for k, v in counts.items() if v > base.get(k, 0)}
        better = sum(base.values()) - sum(min(v, base.get(k, 0)) for k, v in counts.items())
        for k, (was, now) in sorted(worse.items()):
            f, rid = k.split("|")
            print(f"{f}: {rid} went from {was} to {now}.")
        print(f"\nAquaDNA lint (baseline): {len(worse)} file-rule pair(s) got worse; {better} old finding(s) fixed.")
        return 1 if worse else 0
    print("\n".join(report))
    print(f"\nAquaDNA lint: {files} file(s), {errors} error(s), {warnings} warning(s).")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
