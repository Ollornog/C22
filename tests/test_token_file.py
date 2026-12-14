"""scripts/token_file.py: the pure token file per pack (T-21) keeps the values and nothing that could collide.

Offline against hand-written CSS shaped like Tailwind's minified output, so it needs no build. Whether the token file
gives a page exactly the values of the full pack (light and dark, every pack) is measured in Chrome by the browser
suite (tests/test_visual.py, `token_dateien`).
"""
from __future__ import annotations

import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from _kit.report import Report  # noqa: E402

spec = importlib.util.spec_from_file_location("token_file", ROOT / "scripts" / "token_file.py")
tf = importlib.util.module_from_spec(spec)
sys.modules["token_file"] = tf   # dataclasses look the module up by name
spec.loader.exec_module(tf)

r = Report("Token-Datei je Pack — scripts/token_file.py")

PACK = (
    '/*! tailwindcss v4 | MIT */@layer properties{@supports (-webkit-hyphens:none){*{--tw-x:0}}}'
    '@layer theme{:root,:host{--font-sans:"Geist", sans-serif;--spacing:.25rem}}'
    '@layer base{*,:after{box-sizing:border-box;border:0 solid}html,:host{line-height:1.5;--tw-y:1}'
    'body{margin:0}}'
    '@layer vendor{.card{padding:1rem;color:var(--card-foreground)}.dark .card{--card-shadow:none}}'
    ':root{--radius:.625rem;--background:oklch(100% 0 0);color-scheme:light}'
    '.dark{--background:oklch(14.5% 0 0);color-scheme:dark}'
    '@font-face{font-family:Inter;src:url(../fonts/inter.woff2)format("woff2")}'
    ':root{--chevron:url("data:image/svg+xml;utf8,<svg a=\\"{x;y}\\"/>")}'
    '@supports (color:color-mix(in lab, red, red)){:root{--mix:color-mix(in oklab,red 50%,blue)}.btn{--mix:0}}'
    '@media (prefers-reduced-motion:reduce){:root{--motion:0s}}'
    '@media (width>=40rem){.sm\\:grid{display:grid}}'
    '@layer components{.tabs{gap:1rem}:root:has(.x){--odd:1}}'
    '@keyframes spin{to{transform:rotate(360deg)}}'
    '@property --tw-x{syntax:"*";inherits:false}'
    'html.dark{--sidebar:oklch(20% 0 0)}'
)
out = tf.token_css(PACK, "probe")
kept = tf.keep(tf.parse(tf.strip_comments(PACK)))

r.check("custom properties of :root/:host, .dark and html.dark stay",
        all(x in out for x in ('--font-sans:"Geist", sans-serif', "--radius:.625rem", "--background:oklch(14.5% 0 0)",
                               "--sidebar:oklch(20% 0 0)", "--spacing:.25rem")), out)
r.check("no class rule, no element rule, no reset", not any(x in out for x in (".card", ".tabs", ".btn", "body",
                                                                            "box-sizing", "sm\\:grid")), out)
r.check("only custom properties in a root rule: color-scheme and line-height of the reset are dropped",
        "color-scheme" not in out and "line-height" not in out, out)
r.check("the web font stays, its url untouched (relative to the css folder, the file sits next to the pack)",
        "@font-face" in out and "url(../fonts/inter.woff2)" in out, out)
r.check("a value with ; and { } inside a string survives whole", '<svg a=\\"{x;y}\\"/>' in out, out)
r.check("@supports / @media around a root rule stay, their class rules go",
        "@supports (color:color-mix(in lab, red, red))" in out and "--mix:color-mix(in oklab,red 50%,blue)" in out
        and "--mix:0" not in out and "@media (prefers-reduced-motion:reduce)" in out and "(width>=40rem)" not in out, out)
r.check("a layer keeps its name, so the cascade between layered and unlayered values is the pack's",
        "@layer theme {" in out and "@layer vendor" not in out and "@layer components" not in out, out)
r.check("@keyframes, @property and Tailwind's own --tw-* helpers do not come along",
        "@keyframes" not in out and "@property" not in out and "--tw-" not in out, out)
r.check("a root selector with a condition (:root:has(…)) is no plain root: dropped", "--odd" not in out, out)
r.check("the selectors of the kept rules are all root selectors",
        all(tf.is_root_rule(n.prelude) for n in kept if n.body is not None and not n.prelude.startswith("@")))
r.check("the file says it is generated and from which pack", out.startswith("/* C22 token file of the pack \"probe\""))

ziel, pack = tf.target_for(Path("c22/static/css/c22-spica.css"))
r.check("c22-spica.css -> c22-tokens-spica.css", ziel.name == "c22-tokens-spica.css" and pack == "spica")
try:
    tf.target_for(Path("c22/static/css/c22-tokens-spica.css"))
    r.check("a token file is no pack (no c22-tokens-tokens-…)", False)
except ValueError:
    r.check("a token file is no pack (no c22-tokens-tokens-…)", True)

# The real packs, when they are built (scripts/build-gallery.sh): every token file is small and has no class.
for datei in sorted((ROOT / "c22" / "static" / "css").glob("c22-tokens-*.css")):
    text = datei.read_text(encoding="utf-8")
    r.check(f"{datei.name}: under 40 KB, root selectors and @font-face only",
            len(text) < 40_000 and "{" in text and ".card" not in text and ".btn" not in text, f"{len(text)} bytes")

# The colour layer of a brand pack (T-26): only the colour axes, light and dark; form tokens stay out.
QUELLE = (":root {\n  --radius: 0.25rem; /* form */\n  --primary: oklch(0.5 0.1 40);\n  --sidebar: oklch(1 0 0);\n"
          "  --selection: oklch(0.8 0.05 50);\n  --shadow-sm: none;\n  --icon-stroke: 1.75;\n}\n"
          ".dark {\n  --primary: oklch(0.7 0.1 40);\n  --background: oklch(0.2 0 0);\n}\n")
farbe = tf.color_layer_css(QUELLE, "probe")
r.check("Farbschicht: Farb-Achsen und FARB_ZUSATZ bleiben, hell und dunkel",
        all(x in farbe for x in ("--primary: oklch(0.5 0.1 40)", "--sidebar: oklch(1 0 0)", "--selection:",
                                 "--primary: oklch(0.7 0.1 40)", ".dark {", ":root {")), farbe)
r.check("Farbschicht: Form-Tokens (Radius, Schatten, Strich) bleiben draußen",
        not any(x in farbe for x in ("--radius", "--shadow-sm", "--icon-stroke")), farbe)
for quelle, was in ((":root { --primary: red; --neu-ding: 1px; }", "ein Token, das keine Achse kennt"),
                    (":root { --radius: 0; }", "ein Pack ohne Farben")):
    try:
        tf.color_layer_css(quelle, "probe")
        r.check(f"Farbschicht: {was} hält den Bau an", False)
    except ValueError:
        r.check(f"Farbschicht: {was} hält den Bau an", True)

sys.exit(r.done())
