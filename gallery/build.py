#!/usr/bin/env python3
"""C22 gallery generator — the Live-Container / SPOT, als Mehrseiten-Galerie.

Seiten (shadcn-artig):
  index.html      Startseite — was C22 ist, Einstiege, GitHub + Impressum (gallery/landing.py)
  components.html Components — jede Basis-Component in ihren Varianten
  blocks.html     Blocks — größere Kompositionen, gruppiert nach Themen
  charts.html     Charts — Diagramm-Muster auf --chart-1…5-Tokens
  typeset.html    Typeset — Typografie im Zusammenhang (Basis für den späteren Generator)
  legal.html      Impressum & Datenschutz der veröffentlichten Seite (gallery/legal.py)

Zweisprachig (Deutsch · Englisch): jede Seite trägt beide Sprachen, das Sprach-CSS zeigt eine —
siehe `gallery/i18n.py`. Die Beispieltexte IN den Components bleiben deutsch (Demo-Inhalt).

Engine-neutral: kanonisches HTML liegt in `c22/components/`, `c22/blocks/<kategorie>/`,
`c22/charts/` und `c22/typeset/`; dieses Skript stitcht nur. Blocks/Charts/Typeset werden
per Verzeichnis-Scan entdeckt (kein zentrales Register) — Titel aus der ersten Zeile
`<!-- c22-title: … -->`, sonst aus dem Dateinamen.

    python3 gallery/build.py
    scripts/build-gallery.sh          # inkl. Pack-CSS
    webshot <url>/gallery/components.html out.png --net host
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import generator  # noqa: E402  — die Generator-Seite
import i18n  # noqa: E402  — Sprachsystem + die zwei Pillen
import landing  # noqa: E402  — Inhalt der Startseite
import legal  # noqa: E402  — Texte der Rechtsseite, eine Quelle
from i18n import t, zwei  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
COMPONENTS_DIR = ROOT / "c22" / "components"
BLOCKS_DIR = ROOT / "c22" / "blocks"
CHARTS_DIR = ROOT / "c22" / "charts"
TYPESET_DIR = ROOT / "c22" / "typeset"
GALLERY = ROOT / "gallery"
GAP = "7rem"  # space before each section container

# Wohin geschrieben wird und wie die Seiten ihre Assets (CSS/JS/Logo) adressieren.
# Lokal liegen die Seiten in `gallery/`, die Assets eine Ebene höher — also `../`.
# Für die veröffentlichte Website (scripts/build-site.py) liegen die Seiten im
# Wurzelverzeichnis der Site, das Präfix ist dann leer. Ein Präfix statt zweier
# HTML-Varianten: dieselbe Seite, nur andere Adressen.
ZIEL = GALLERY
ASSETS = "../"

SHADCN = "https://ui.shadcn.com/docs/components/base/{slug}"
BASECOAT = "https://basecoatui.com/components/{slug}"
REPO = "https://github.com/Ollornog/C22"

# Startseite = `index.html` (Landing). Die Reiter führen in das Werk selbst; die Landing hat
# keinen Reiter, sie hängt am Logo links — wie überall im Web.
LANDING = "index.html"

# Seiten der Galerie: (Dateiname, Reiter-Beschriftung). Die Beschriftungen sind Eigennamen und
# bleiben in beiden Sprachen gleich.
PAGES = [
    ("components.html", "Components"),
    ("blocks.html", "Blocks"),
    ("charts.html", "Charts"),
    ("typeset.html", "Typeset"),
    ("generator.html", "Generator"),
]

# Block-Kategorien in Anzeige-Reihenfolge: (Verzeichnis, Schlüssel in i18n.TEXTE)
BLOCK_KATEGORIEN = [
    ("navigation", "cat_navigation"),
    ("full-page", "cat_full_page"),
    ("login-signup", "cat_login_signup"),
    ("tables", "cat_tables"),
    ("data-entry", "cat_data_entry"),
]

# (title, basecoat, shadcn, custom) — alphabetisch sortiert (Neusortierung 2026-07-19;
# Chart/Typography/Data Table/Editable Table sind auf die eigenen Seiten umgezogen).
COMPONENTS: list[tuple[str, bool, bool, bool]] = [
    ("Accordion", True, True, False),
    ("Alert", True, True, False),
    ("Alert Dialog", True, True, False),
    ("Aspect Ratio", False, True, True),
    ("Attachment", False, True, True),
    ("Avatar", True, True, False),
    ("Badge", True, True, False),
    ("Brand", False, False, True),
    ("Breadcrumb", True, True, False),
    ("Bubble", False, True, True),
    ("Button", True, True, False),
    ("Button Group", True, True, False),
    ("Calendar", False, True, True),
    ("Card", True, True, False),
    ("Carousel", False, True, True),
    ("Checkbox", True, True, False),
    ("Close Button", False, False, True),
    ("Code Block", False, False, True),
    ("Collapsible", True, True, False),
    ("Color Roles", False, False, True),
    ("Combobox", True, True, False),
    ("Command", True, True, False),
    ("Context Menu", False, True, True),
    ("Date Picker", False, True, True),
    ("Dialog", True, True, False),
    ("Direction", False, True, True),
    ("Drawer", True, True, False),
    ("Dropdown Menu", True, True, False),
    ("Empty", True, True, False),
    ("Field", True, True, False),
    ("Filter Bar", False, False, True),
    ("Flow", False, False, True),
    ("Hover Card", False, True, True),
    ("Icon", False, False, True),
    ("Input", True, True, False),
    ("Input Group", True, True, False),
    ("Input OTP", False, True, True),
    ("Item", True, True, False),
    ("Kbd", True, True, False),
    ("Label", True, True, False),
    ("Marker", False, True, True),
    ("Menubar", False, True, True),
    ("Message", False, True, True),
    ("Message Scroller", False, True, True),
    ("Native Select", True, True, False),
    ("Navigation Menu", False, True, True),
    ("Pagination", True, True, True),
    ("Popover", True, True, False),
    ("Print Block", False, False, True),
    ("Progress", True, True, False),
    ("Radio Group", True, True, False),
    ("Resizable", False, True, True),
    ("Scroll Area", True, True, False),
    ("Scrollbar", True, False, True),
    ("Select", True, True, False),
    ("Separator", False, True, True),
    ("Sidebar", True, True, False),
    ("Skeleton", True, True, False),
    ("Slider", True, True, False),
    ("Spinner", True, True, True),
    ("Switch", True, True, False),
    ("Table", True, True, False),
    ("Tab Bar", False, False, True),
    ("Tabs", True, True, False),
    ("Text Clamp", False, False, True),
    ("Textarea", True, True, False),
    ("Theme Switcher", True, False, False),
    ("Timeline", False, False, True),
    ("Toast", True, True, False),
    ("Toc", False, False, True),
    ("Toggle", False, True, True),
    ("Toggle Group", False, True, True),
    ("Tooltip", True, True, False),
]

# Demo width per component (natural width like the source pages). Default below.
DEFAULT_WIDTH = "max-w-2xl"
WIDTHS = {
    "table": "max-w-3xl", "sidebar": "max-w-full", "filter-bar": "max-w-4xl",
    "calendar": "max-w-md",
    "navigation-menu": "max-w-3xl", "menubar": "max-w-3xl", "resizable": "max-w-3xl",
    "card": "max-w-4xl",
}



# Abhängigkeits-Signaturen: eindeutige Markup-Marker je Component. Taucht ein Marker im
# Partial einer ANDEREN Component auf, gilt „nutzt diese Component" (Gegenrichtung =
# „genutzt von"). Bewusst kuratiert — nur Marker, die zuverlässig Verbau bedeuten;
# Icon fehlt absichtlich (data-icon-lu steckt in praktisch jedem Partial und wäre
# nur Rauschen), ebenso reine Utility-Muster (Aspect Ratio, Typography).
SIGNATURES: dict[str, list[str]] = {
    "accordion": [r'class="accordion'],
    "alert": [r'class="alert[" ]'],
    "alert-dialog": [r'class="alert-dialog'],
    "avatar": [r'class="avatar'],
    "badge": [r'class="badge'],
    "breadcrumb": [r'class="breadcrumb'],
    "bubble": [r'class="bubble[" ]', r'bubble-group'],
    "button": [r'class="btn[" ]'],
    "button-group": [r'class="button-group'],
    "calendar": [r'data-calendar'],
    "card": [r'class="card[" ]'],
    "carousel": [r'data-carousel\b'],
    "checkbox": [r'type="checkbox"(?![^>]*role="switch")'],
    "close-button": [r'btn-close'],
    "code-block": [r'class="code-block'],
    "collapsible": [r'class="collapsible'],
    "combobox": [r'class="combobox', r'combobox-trigger'],
    "command": [r'class="command[" ]'],
    "context-menu": [r'class="context-menu'],
    "date-picker": [r'data-date-input', r'data-clock', r'data-time-stepper'],
    "dialog": [r'class="dialog[" ]'],
    "drawer": [r'class="drawer[" ]'],
    "dropdown-menu": [r'class="dropdown-menu'],
    "field": [r'class="field[" ]', r'class="fieldset'],
    "hover-card": [r'hover-card'],
    "input": [r'<input class="input[^"]*"(?![^>]*type="(?:checkbox|radio|range|hidden)")'],
    "input-group": [r'class="input-group'],
    "input-otp": [r'input-otp'],
    "item": [r'class="item[" ]', r'item-group', r'item-media'],
    "kbd": [r'class="kbd'],
    "label": [r'class="label[" ]'],
    "marker": [r'class="marker[" ]'],
    "menubar": [r'class="menubar'],
    "message": [r'class="message[" ]'],
    "message-scroller": [r'message-scroller'],
    "native-select": [r'<select[^>]*class="select'],
    "navigation-menu": [r'navigation-menu'],
    "pagination": [r'data-pagination'],
    "popover": [r'data-popover'],
    "progress": [r'class="progress[" ]', r'progress-ring', r'progress-surface'],
    "radio-group": [r'type="radio"'],
    "resizable": [r'data-resize-handle'],
    "scrollbar": [r'class="scrollbar', r'data-scroll-fade', r'data-scrollbar-inset'],
    "select": [r'<div class="select', r'aria-haspopup="listbox"'],
    "separator": [r'class="separator', r'role="separator"', r'field-separator'],
    "sidebar": [r'class="sidebar'],
    "skeleton": [r'class="skeleton'],
    "slider": [r'type="range"'],
    "spinner": [r'data-icon-lu="loader-circle"'],
    "switch": [r'role="switch"'],
    "table": [r'class="table[" ]', r'table-container'],
    "tabs": [r'role="tablist"'],
    "textarea": [r'<textarea'],
    "toast": [r'class="toaster', r'c22Toast\('],
    "toggle": [r'class="toggle[" ]'],
    "toggle-group": [r'toggle-group'],
    "tooltip": [r'data-tooltip'],
}


def dependency_maps(bodies: dict[str, str | None]) -> tuple[dict, dict]:
    """nutzt/genutzt-von je Component aus den Signaturen im Partial-Markup ableiten."""
    deps: dict[str, list[str]] = {}
    used_by: dict[str, list[str]] = {}
    for slug, body in bodies.items():
        if not body:
            continue
        gefunden = []
        for anderer, muster in SIGNATURES.items():
            if anderer == slug or anderer not in bodies:
                continue
            if any(re.search(m, body) for m in muster):
                gefunden.append(anderer)
        if gefunden:
            deps[slug] = gefunden
            for anderer in gefunden:
                used_by.setdefault(anderer, []).append(slug)
    return deps, used_by


def slug_of(title: str) -> str:
    return title.lower().replace(" ", "-")


def partial(title: str) -> str | None:
    p = COMPONENTS_DIR / f"{slug_of(title)}.html"
    if p.exists() and p.read_text(encoding="utf-8").strip():
        return p.read_text(encoding="utf-8")
    return None


def letter_labels(body: str) -> str:
    """Prefix each variant label (c22-example-label) with a, b, c … in order."""
    counter = {"i": 0}

    def repl(m: re.Match) -> str:
        letter = chr(ord("a") + counter["i"])
        counter["i"] += 1
        return m.group(0) + f'<span class="c22-example-letter">{letter})</span> '

    return re.sub(r'<span class="c22-example-label">', repl, body)


def tags(bc: bool, sh: bool, custom: bool) -> str:
    names = {"B": "Basecoat", "S": "shadcn", "C": "custom"}
    out = []
    for key, on in (("B", bc), ("S", sh), ("C", custom)):
        cls = "bg-foreground text-background" if on else "bg-muted text-muted-foreground/40"
        out.append(f'<span class="c22-tag {cls}" title="{names[key]}">{key}</span>')
    return f'<span class="ml-auto flex shrink-0 gap-0.5">{"".join(out)}</span>'


def doclinks(slug: str, bc: bool, sh: bool) -> str:
    link = ('<a class="text-muted-foreground hover:text-foreground text-xs font-medium" '
            'target="_blank" rel="noreferrer" '
            'href="{href}">{label}</a>')
    lnks = []
    if bc:
        lnks.append(link.format(href=BASECOAT.format(slug=slug), label="Basecoat ↗"))
    if sh:
        lnks.append(link.format(href=SHADCN.format(slug=slug), label="shadcn ↗"))
    if not lnks:
        return ""
    return f'<div class="flex shrink-0 items-center gap-4">{"".join(lnks)}</div>'


_CAT_GROUPS = {
    "Aktion": "button button-group toggle toggle-group close-button",
    "Formular": "input textarea label field checkbox radio-group switch select native-select combobox input-group input-otp slider",
    "Overlay": "dialog alert-dialog drawer popover hover-card tooltip dropdown-menu context-menu menubar command",
    "Navigation": "breadcrumb pagination tabs navigation-menu sidebar filter-bar",
    "Anzeige": "table card avatar accordion collapsible item empty separator aspect-ratio carousel calendar date-picker badge brand kbd icon progress skeleton spinner scroll-area scrollbar marker resizable color-roles code-block",
    "Feedback": "alert toast",
    "Chat": "bubble message message-scroller attachment",
    "Sonstiges": "direction theme-switcher",
}
CATEGORY = {s: cat for cat, lst in _CAT_GROUPS.items() for s in lst.split()}
INTERACTIVE = set(
    "accordion alert-dialog carousel collapsible combobox command context-menu date-picker "
    "dialog drawer dropdown-menu filter-bar hover-card menubar navigation-menu popover resizable select "
    "sidebar slider tabs theme-switcher toast toggle toggle-group tooltip".split())


def descriptors(slug: str) -> str:
    badges = []
    cat = CATEGORY.get(slug)
    if cat:
        badges.append(cat)
    badges.append("interaktiv" if slug in INTERACTIVE else "statisch")
    return "".join(
        f'<span class="c22-merkmal">{b}</span>'
        for b in badges)


# ── Generische Bausteine für alle Seiten ──────────────────────────────────────

def toc_link(anchor: str, label: str, num: int | None = None) -> str:
    """Ein Eintrag der Inhaltsspalte. Optik und Markierung kommen aus der Toc-Component
    (`.toc` + `data-marker`), nicht aus einer Utility-Kette hier — die Galerie war der Anlass
    für diese Component, also benutzt sie sie auch."""
    nummer = (f'<span class="tabular-nums text-muted-foreground/50 w-6 shrink-0 text-right">{num}</span>'
              if num is not None else "")
    return (f'<a href="#{anchor}" class="flex items-baseline gap-2 truncate">'
            f'{nummer}<span class="truncate">{html.escape(label)}</span></a>')


def normalisiere_assets(markup: str) -> str:
    """Adressen im Partial auf das Asset-Präfix der Seite umstellen.

    Ein Partial adressiert Beilagen aus SEINER Sicht (`../docs/logo.png`) — das stimmt, solange
    die Seite in `gallery/` liegt. Auf der Website liegt sie im Wurzelverzeichnis; dieselbe
    Adresse zeigte dort aus der Site heraus und liefe ins Leere. Der Generator zieht sie deshalb
    mit, statt sie in jedem Partial doppelt zu pflegen.
    """
    return markup.replace('"../docs/', f'"{ASSETS}docs/').replace('"../c22/', f'"{ASSETS}c22/')


def section(slug: str, num: int, title: str, body: str | None, *, first: bool,
            width: str, code_extra: str = "", pre_html: str = "") -> str:
    """Eine Galerie-Sektion: Kopf, optionale Zusatzzeile, Demo-Rahmen, Code-Klappe."""
    done = body is not None
    demo = (normalisiere_assets(letter_labels(strip_title_comment(body))) if done
            else f'<p class="text-muted-foreground text-sm italic">{t("not_built")}</p>')
    code_block = (
        # The doc links sit beside the <summary>, not in it: a link inside a summary is a nested
        # interactive element (T: C22 gallery code-fold).
        f'<div class="relative">'
        f'<details>'
        f'<summary class="flex cursor-pointer select-none list-none items-center justify-between gap-4 px-4 py-2 [&::-webkit-details-marker]:hidden">'
        f'<span class="text-muted-foreground hover:text-foreground text-xs font-medium">{t("code")}</span>'
        f'</summary>'
        f'<pre class="bg-muted/40 overflow-x-auto rounded-b-xl p-4 text-xs leading-relaxed"><code>{html.escape(body.strip())}</code></pre>'
        f'</details>'
        f'<div class="absolute right-4 top-2">{code_extra}</div>'
        f'</div>'
    ) if done else ""
    mt = "2rem" if first else GAP
    num_badge = f'<span class="tabular-nums text-muted-foreground">{num}.</span>'
    return (
        f'<section id="{slug}" class="scroll-mt-6" style="margin-top:{mt}">'
        f'<div class="mx-auto flex {width} max-w-full items-center gap-6 pb-3">'
        f'<h2 class="flex items-center gap-3 text-xl font-semibold tracking-tight">{num_badge}{html.escape(title)}</h2>'
        f'</div>'
        f'{pre_html}'
        f'<div class="mx-auto {width} max-w-full rounded-xl border">'
        f'<div class="flex min-h-64 flex-col items-center justify-center p-10">{demo}</div>'
        f'{code_block}'
        f'</div>'
        f'</section>'
    )


TITLE_RE = re.compile(r'^\s*<!--\s*c22-title:\s*(.+?)\s*-->\s*', re.S)
# Reiter-Zuordnung eines Partials (nur Charts): `<!-- c22-tab: <rang> | <deutsch> | <englisch> -->`.
# Steht beim Inhalt statt in einem zentralen Register — so bleibt es beim Verzeichnis-Scan
# (Datei hineinlegen genügt), und Reihenfolge wie Beschriftung pflegt man dort, wo das Chart lebt.
TAB_RE = re.compile(r'\s*<!--\s*c22-tab:\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*-->\s*')


def strip_title_comment(body: str) -> str:
    """Führende Steuer-Kommentare (c22-title, c22-tab) aus dem ANGEZEIGTEN Markup nehmen."""
    return TAB_RE.sub("", TITLE_RE.sub("", body, count=1), count=1)


def tab_of(body: str) -> tuple[int, str, str] | None:
    m = TAB_RE.search(body)
    return (int(m.group(1)), m.group(2), m.group(3)) if m else None


def file_title(path: Path, body: str) -> str:
    m = TITLE_RE.match(body)
    if m:
        return m.group(1)
    return path.stem.replace("-", " ").title()


def _reihenfolge(p: Path) -> list[str]:
    """Sortierschlüssel der Verzeichnis-Abtastung: das GRUNDMUSTER vor seinen Ausführungen.

    Der Dateiname ist die einzige Ordnungsangabe (es gibt bewusst kein Register für
    Blocks/Charts/Typeset). Rein alphabetisch sortiert stellt der Bindestrich die Ausführung VOR
    ihr Grundmuster — `-` (0x2D) liegt vor `.` (0x2E), also kam „Anmeldung — Vollbild"
    (`login-vollbild.html`) vor „Anmeldung" (`login.html`). Gelesen wird aber vom Einfachen zum
    Zusammengesetzten: erst die Karte, dann das Seitengerüst darum.

    Der Schlüssel zerlegt den Namen an den Bindestrichen; ein kürzerer Anfang gewinnt, damit
    `login` vor `login-vollbild` steht — und `signup` erst nach beiden. Umbenennen wäre der
    Alternativweg gewesen, hätte aber entweder die öffentlichen Sprungmarken der bestehenden
    Einträge geändert (`blocks.html#login-signup-login`) oder die Paare auseinandergerissen.
    Auf alle anderen Verzeichnisse wirkt der Schlüssel nicht (dort ist er identisch zur
    alphabetischen Reihenfolge).
    """
    return p.stem.split("-")


def discover(directory: Path) -> list[tuple[str, str, str]]:
    """(slug, titel, body) je HTML-Datei eines Seiten-Verzeichnisses."""
    eintraege = []
    if directory.exists():
        for p in sorted(directory.glob("*.html"), key=_reihenfolge):
            body = p.read_text(encoding="utf-8")
            if not body.strip():
                continue
            eintraege.append((p.stem, file_title(p, body), body))
    return eintraege


# ── Seiten-Hülle (Header mit Seiten-Nav + Pack-Umschalter) ────────────────────

# (Schlüssel, Anzeigename, Merkmale je Sprache) — die Merkmale beschreiben den Charakter des Packs.
PACKS = [
    ("vega", "Vega", {"de": ["neutral", "Standard"], "en": ["neutral", "default"]}),
    ("spica", "Spica", {"de": ["Marke", "blau"], "en": ["brand", "blue"]}),
    ("ankaa", "Ankaa", {"de": ["Marke", "ruhig", "orange"], "en": ["brand", "calm", "orange"]}),
    ("nova", "Nova", {"de": ["rund", "weich"], "en": ["round", "soft"]}),
    ("maia", "Maia", {"de": ["sehr rund", "freundlich"], "en": ["very round", "friendly"]}),
    ("lyra", "Lyra", {"de": ["eckig", "brutalist"], "en": ["square", "brutalist"]}),
    ("mira", "Mira", {"de": ["kompakt", "dezent"], "en": ["compact", "subtle"]}),
    ("luma", "Luma", {"de": ["luftig", "sehr rund"], "en": ["airy", "very round"]}),
    ("sera", "Sera", {"de": ["Großbuchstaben", "eckig"], "en": ["uppercase", "square"]}),
    ("rhea", "Rhea", {"de": ["abgerundet", "ruhig"], "en": ["rounded", "calm"]}),
    # Layout pack (ADR-2): also changes the form of building blocks, here the workspace as in UnderDoc's mockup.
    ("underdoc", "UnderDoc", {"de": ["Layout", "Arbeitsbereich"], "en": ["layout", "workspace"]}),
]


# Colour sets (T-26, phase B): the colour half of the brand packs, wearable over any pack's form. "" = the pack's own
# colours. scripts/build-gallery.sh builds c22-color-<key>.css for exactly these (COLORS there; tests/test_axes.py
# keeps the two lists equal).
COLORS = [("spica", "Spica"), ("ankaa", "Ankaa")]


def v(rel: str) -> int:
    """Cache-Buster: mtime als ?v= macht jede geänderte Datei zu einer neuen URL.
    Fehlt die Datei noch (erster Lauf: Seiten entstehen VOR den Pack-CSS), zählt 0 —
    der nächste Build stempelt dann die echte mtime."""
    p = ROOT / "c22" / "static" / rel
    return int(p.stat().st_mtime) if p.exists() else 0


def _pack_badges(attrs_je_sprache: dict[str, list[str]]) -> str:
    """Merkmale des Packs als Plaketten — zweisprachig, das CSS zeigt eine Sprache."""
    return "".join(
        '<span class="c22-merkmal">'
        + zwei(html.escape(de), html.escape(en)) + '</span>'
        for de, en in zip(attrs_je_sprache["de"], attrs_je_sprache["en"]))


def page_shell(active: str, titel_schluessel: str, toc_html: str, main_html: str, *,
               sidebar: bool = True) -> str:
    """Der gemeinsame Rumpf aller Seiten: Kopfleiste, optionale Inhaltsspalte, Inhalt.

    Die Kopfleiste nennt **keinen Seitentitel** — welche Seite offen ist, sagt der markierte
    Reiter. Rechts stehen die drei Umschalter (Pack · Sprache · Erscheinungsbild) und sonst
    nichts: GitHub und Impressum gehören auf die Startseite, nicht in jede Leiste.
    """
    pack_links = "".join(
        f'<link rel="stylesheet" data-pack="{k}" href="{ASSETS}c22/static/css/c22-{k}.css?v={v(f"css/c22-{k}.css")}"'
        f'{"" if i == 0 else " disabled"}>'
        for i, (k, _, _) in enumerate(PACKS))
    pack_options = "".join(f'<option value="{k}">{lbl}</option>' for k, lbl, _ in PACKS)
    # After the pack links: a colour layer is plain :root/.dark tokens and wins over the pack by coming later.
    color_links = "".join(
        f'<link rel="stylesheet" data-color="{k}" href="{ASSETS}c22/static/css/c22-color-{k}.css?v={v(f"css/c22-color-{k}.css")}" disabled>'
        for k, _ in COLORS)
    color_options = '<option value="">Pack</option>' + "".join(f'<option value="{k}">{lbl}</option>' for k, lbl in COLORS)
    pack_attrs_js = json.dumps({k: attrs for k, _, attrs in PACKS}, ensure_ascii=False)
    seiten_nav = "".join(
        (f'<a href="{datei}" aria-current="page" class="rounded-md bg-accent px-3 py-1.5 text-sm font-medium text-accent-foreground">{label}</a>'
         if datei == active else
         f'<a href="{datei}" class="rounded-md px-3 py-1.5 text-sm font-medium text-muted-foreground hover:bg-muted hover:text-foreground">{label}</a>')
        for datei, label in PAGES)
    titel_de, titel_en = i18n.TEXTE[titel_schluessel]
    # `data-toc="main"`: beobachtet wird der scrollende Inhaltsbereich, nicht das Fenster —
    # in dieser Hülle scrollt `main`. `data-marker="bar"` = Balken an der Innenkante.
    aside = (f'<aside class="hidden w-64 shrink-0 overflow-y-auto border-r px-3 py-4 lg:block">'
             f'<nav class="toc" data-marker="bar" data-toc="main" '
             f'aria-label="{html.escape(i18n.klartext("nav_content"))}">{toc_html}</nav></aside>'
             ) if sidebar else ""
    return f"""<!doctype html>
<html lang="de" data-lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titel_de)}</title>
<link rel="icon" type="image/png" href="{ASSETS}docs/logo.png">
{pack_links}
{color_links}
<style>{i18n.LANG_CSS}</style>
<script src="{ASSETS}c22/static/js/basecoat.all.min.js?v={v("js/basecoat.all.min.js")}" defer></script>
<script src="{ASSETS}c22/static/js/icons.js?v={v("js/icons.js")}" defer></script>
<script src="{ASSETS}c22/static/js/app-workspace-drag.js?v={v("js/app-workspace-drag.js")}" defer></script>
<script src="{ASSETS}c22/static/js/c22.js?v={v("js/c22.js")}" defer></script>
<script src="{ASSETS}c22/static/js/workspace-boot.js?v={v("js/workspace-boot.js")}"></script>
{i18n.kopf_skript({"de": titel_de, "en": titel_en})}
</head>
<body class="bg-background text-foreground flex h-screen flex-col overflow-hidden">
<header class="flex shrink-0 flex-wrap items-center gap-x-6 gap-y-3 border-b px-6 py-3">
  <a href="{LANDING}" class="flex items-center gap-3" aria-label="{html.escape(i18n.klartext("to_start"))}">
    <img src="{ASSETS}docs/logo.png" alt="C22" class="size-8">
    <span class="text-lg font-bold tracking-tight">C22</span>
  </a>
  <nav class="flex items-center gap-1" aria-label="{html.escape(i18n.klartext("nav_pages"))}">{seiten_nav}</nav>
  <div class="ms-auto flex flex-wrap items-center gap-x-4 gap-y-2 text-sm">
    <label class="flex items-center gap-2"><span class="text-muted-foreground">{t("pack")}</span>
      <select class="select w-32" onchange="c22SetPack(this.value)">{pack_options}</select></label>
    <span id="c22-pack-attrs" class="flex flex-wrap items-center gap-1">{_pack_badges(PACKS[0][2])}</span>
    <label class="flex items-center gap-2"><span class="text-muted-foreground">{t("colors")}</span>
      <select class="select w-32" onchange="c22SetColor(this.value)">{color_options}</select></label>
    {i18n.pille_sprache()}
    {i18n.pille_theme()}
  </div>
</header>
<div class="flex min-h-0 flex-1">
  {aside}
  <main class="relative min-w-0 flex-1 overflow-y-auto px-6 py-8">
    {main_html}
  </main>
</div>
<script>
var C22_PACK_ATTRS = {pack_attrs_js};
function c22RenderPackAttrs(name) {{
  var el = document.getElementById('c22-pack-attrs');
  if (!el) return;
  var merkmale = C22_PACK_ATTRS[name];
  if (!merkmale) return;
  el.innerHTML = '';
  merkmale.de.forEach(function (de, i) {{
    // Beide Sprachen ins DOM, das Sprach-CSS zeigt eine — wie im statisch gebauten Markup.
    var s = document.createElement('span');
    s.className = 'c22-merkmal';
    ['de', 'en'].forEach(function (l) {{
      var inner = document.createElement('span');
      inner.className = 'l-' + l;
      inner.textContent = merkmale[l][i];
      s.appendChild(inner);
    }});
    el.appendChild(s);
  }});
}}
function c22SetPack(name) {{
  document.querySelectorAll('link[data-pack]').forEach(function (l) {{
    l.disabled = (l.dataset.pack !== name);
  }});
  c22RenderPackAttrs(name);
  try {{ localStorage.setItem('c22-pack', name); }} catch (e) {{}}
}}
// Colour set over the pack's form (T-26): "" = the pack's own colours.
function c22SetColor(name) {{
  document.querySelectorAll('link[data-color]').forEach(function (l) {{
    l.disabled = (l.dataset.color !== name);
  }});
  try {{ localStorage.setItem('c22-color', name); }} catch (e) {{}}
}}
(function () {{
  // A link that names the pack names the whole state: without ?color= it means the pack's own colours. The remembered
  // choice only fills in when the address says nothing (else a deep link would look different per visitor).
  var q = new URLSearchParams(location.search), c = q.get('color');
  try {{ if (c === null && !q.has('pack')) c = localStorage.getItem('c22-color'); }} catch (e) {{}}
  c = c || '';
  c22SetColor(c);
  var s = document.querySelector('select[onchange^="c22SetColor"]');
  if (s) s.value = c;
}})();
(function () {{
  var p = new URLSearchParams(location.search).get('pack');
  try {{ p = p || localStorage.getItem('c22-pack'); }} catch (e) {{}}
  p = p || 'vega';
  c22SetPack(p);
  var s = document.querySelector('select[onchange^="c22SetPack"]');
  if (s) s.value = p;
}})();
</script>
</body>
</html>
"""


# ── Seiten-Renderer ───────────────────────────────────────────────────────────

def render_components() -> tuple[str, int]:
    toc, sections, built = [], [], 0
    titles_by_slug = {slug_of(t): t for t, *_ in COMPONENTS}
    bodies = {slug_of(t): partial(t) for t, *_ in COMPONENTS}
    deps, used_by = dependency_maps(bodies)

    def dep_chips(slugs: list[str]) -> str:
        return " · ".join(
            f'<a href="#{s}" class="hover:text-foreground underline-offset-2 hover:underline">'
            f'{html.escape(titles_by_slug[s])}</a>'
            for s in sorted(slugs, key=lambda s: titles_by_slug[s]))

    for idx, (title, bc, sh, custom) in enumerate(COMPONENTS):
        slug = slug_of(title)
        num = idx + 1
        body = bodies[slug]
        built += body is not None
        toc.append(toc_link(slug, title, num))
        dep_teile = []
        if body and deps.get(slug):
            dep_teile.append(f'<span><span class="text-foreground/70 font-medium">{t("uses")}</span> {dep_chips(deps[slug])}</span>')
        if body and used_by.get(slug):
            dep_teile.append(f'<span><span class="text-foreground/70 font-medium">{t("used_by")}</span> {dep_chips(used_by[slug])}</span>')
        pre_html = (
            f'<div class="text-muted-foreground mx-auto flex w-[820px] max-w-full flex-wrap gap-x-6 gap-y-1 pb-3 text-xs">'
            + "".join(dep_teile) + '</div>'
        ) if dep_teile else ""
        sections.append(section(
            slug, num, title, body, first=idx == 0, width="w-[820px]",
            code_extra=doclinks(slug, bc, sh), pre_html=pre_html))
    page = page_shell("components.html", "title_components", "".join(toc), "".join(sections))
    (ZIEL / "components.html").write_text(page, encoding="utf-8")
    return "components.html", built


def render_blocks() -> tuple[str, int]:
    toc, sections, num, first = [], [], 0, True
    for verzeichnis, kat_schluessel in BLOCK_KATEGORIEN:
        eintraege = discover(BLOCKS_DIR / verzeichnis)
        anker = f"kategorie-{verzeichnis}"
        kategorie = t(kat_schluessel)
        toc.append(f'<div class="mt-4 px-2 pb-1 text-xs font-semibold uppercase tracking-wide text-muted-foreground first:mt-0">{kategorie}</div>')
        sections.append(
            f'<div id="{anker}" class="mx-auto w-[1240px] max-w-full scroll-mt-6" style="margin-top:{"0" if first else GAP}">'
            f'<h2 class="border-b pb-2 text-2xl font-bold tracking-tight">{kategorie}</h2></div>')
        if not eintraege:
            sections.append(
                f'<p class="text-muted-foreground mx-auto mt-6 w-[1240px] max-w-full text-sm italic">{t("empty_cat")}</p>')
        for i, (slug, titel, body) in enumerate(eintraege):
            num += 1
            anchor = f"{verzeichnis}-{slug}"
            toc.append(toc_link(anchor, titel, num))
            # erster Block einer Kategorie rückt an die Überschrift heran
            sections.append(section(anchor, num, titel, body, first=i == 0, width="w-[1240px]"))
        first = False
    page = page_shell("blocks.html", "title_blocks", "".join(toc), "".join(sections))
    (ZIEL / "blocks.html").write_text(page, encoding="utf-8")
    return "blocks.html", num


def render_flat(datei: str, titel_schluessel: str, directory: Path, width: str) -> tuple[str, int]:
    toc, sections = [], []
    eintraege = discover(directory)
    for idx, (slug, titel, body) in enumerate(eintraege):
        toc.append(toc_link(slug, titel, idx + 1))
        sections.append(section(slug, idx + 1, titel, body, first=idx == 0, width=width))
    if not eintraege:
        sections.append(f'<p class="text-muted-foreground text-sm italic">{t("empty")}</p>')
    page = page_shell(datei, titel_schluessel, "".join(toc), "".join(sections))
    (ZIEL / datei).write_text(page, encoding="utf-8")
    return datei, len(eintraege)


def render_charts() -> tuple[str, int]:
    """Charts — die Diagrammtypen als REITER (Vorbild: die Reiter über ui.shadcn.com/charts).

    Eigener Renderer statt einer Erweiterung von `render_flat`: nur diese Seite braucht Reiter,
    und Typeset soll davon nichts merken. Gebaut wird die kanonische Tabs-Component
    (`.tabs > nav[role=tablist] + [role=tabpanel]`) — kein eigener Reiter-Look, das Verhalten
    kommt aus Basecoats Tabs-JS.

    Welcher Reiter ein Partial aufnimmt, sagt das Partial selbst (`<!-- c22-tab: … -->`, siehe
    TAB_RE) — der Verzeichnis-Scan bleibt damit die Quelle: eine Datei hineinlegen genügt.
    Mehrere Partials dürfen sich einen Reiter teilen (Torte und Donut sind ein Thema). Ohne
    Angabe landet ein Partial im letzten Reiter „Weitere" — es verschwindet nie stillschweigend.

    Ohne Inhaltsspalte: die Reiter SIND die Navigation dieser Seite (wie beim Generator). Damit
    Anker trotzdem tragen, hängt `data-tab-hash` am Container — c22.js öffnet den Reiter, in dem
    das Anker-Ziel liegt (charts.html#radial-chart), sonst wäre ein Link in ein verborgenes Panel
    wirkungslos.
    """
    # Nach BESCHRIFTUNG gruppieren, nicht nach Rang: mehrere Partials teilen sich einen Reiter
    # (Torte und Donut sind ein Thema) und stehen darin in Rang-Reihenfolge. Der Reiter selbst
    # sitzt am kleinsten Rang seiner Partials — so bestimmt eine Zahl je Datei beides.
    gruppen: dict[tuple[str, str], list[tuple[int, str, str, str]]] = {}
    for slug, titel, body in discover(CHARTS_DIR):
        rang, de, en = tab_of(body) or (999, "Weitere", "More")
        gruppen.setdefault((de, en), []).append((rang, slug, titel, body))
    ordnung = sorted(gruppen, key=lambda k: min(e[0] for e in gruppen[k]))

    nav, panels, nummer = [], [], 0
    for idx, schluessel in enumerate(ordnung):
        de, en = schluessel
        tab_id, panel_id = f"reiter-{slug_of(en)}", f"panel-{slug_of(en)}"
        aktiv = idx == 0
        nav.append(
            f'<button type="button" role="tab" id="{tab_id}" aria-controls="{panel_id}" '
            f'aria-selected="{"true" if aktiv else "false"}" tabindex="{"0" if aktiv else "-1"}">'
            f'{zwei(html.escape(de), html.escape(en))}</button>')
        abschnitte = []
        for i, (_, slug, titel, body) in enumerate(sorted(gruppen[schluessel])):
            nummer += 1
            abschnitte.append(section(slug, nummer, titel, body, first=i == 0, width="w-[900px]"))
        panels.append(
            f'<div role="tabpanel" id="{panel_id}" aria-labelledby="{tab_id}" tabindex="-1"'
            f'{"" if aktiv else " hidden"}>{"".join(abschnitte)}</div>')

    main_html = (f'<div class="tabs" id="charts" data-tab-hash>'
                 f'<nav role="tablist" data-variant="line" aria-label="{html.escape(i18n.klartext("nav_chart_types"))}">'
                 f'{"".join(nav)}</nav>{"".join(panels)}</div>')
    page = page_shell("charts.html", "title_charts", "", main_html, sidebar=False)
    (ZIEL / "charts.html").write_text(page, encoding="utf-8")
    return "charts.html", nummer


def render_generator() -> tuple[str, int]:
    """Generator — Regler links, echte Seite als Vorschau, fertige Achsenschicht als Ausgabe.

    Ohne Inhaltsspalte: die Achsen-Leiste IST die Navigation dieser Seite.
    """
    # `normalisiere_assets` wie in `section()`: der Generator bettet Partials direkt ein
    # (generator.py liest u.a. c22/typeset/prose.html), und die adressieren ihre Beilagen aus
    # IHRER Sicht (`../c22/…`). Auf der Website liegt die Seite im Wurzelverzeichnis, dort
    # zeigte das aus der Site heraus.
    #
    # Der Fehler war latent, bis 2026-09-23 die Beispielbilder von einem fremden Server auf
    # den eigenen umzogen: eine absolute `https://`-Adresse stimmt aus jedem Verzeichnis, ein
    # relativer Pfad nicht. Der Website-Wächter in scripts/build-site.py hat ihn beim ersten
    # lokalen Pfad gemeldet — er tat genau, wofür er gebaut ist.
    page = page_shell("generator.html", "title_generator", "",
                      normalisiere_assets(generator.inhalt()), sidebar=False)
    (ZIEL / "generator.html").write_text(page, encoding="utf-8")
    return "generator.html", len(generator.DESIGN_ACHSEN) + len(generator.TYPESET_ACHSEN)


def render_legal() -> tuple[str, int]:
    """Impressum + Datenschutz — Pflichtangaben der veröffentlichten Seite (§ 18 MStV).

    Kein Reiter in der Seiten-Navigation: die Seite gehört zur Website, nicht zum Werk.
    Erreichbar über den Verweis auf der Startseite.
    """
    toc, main_html = legal.inhalt(ASSETS)
    page = page_shell("legal.html", "title_legal", toc, main_html)
    (ZIEL / "legal.html").write_text(page, encoding="utf-8")
    return "legal.html", len(legal.ABSCHNITTE)


def render_landing(anzahl: dict[str, int]) -> tuple[str, int]:
    """Startseite — ohne Inhaltsspalte, ohne markierten Reiter (sie ist keine Galerie-Seite).

    Läuft NACH den Galerie-Seiten: die Plaketten auf den Karten nennen die Zahlen, die die
    Renderer wirklich gebaut haben, nicht gepflegte.
    """
    page = page_shell(LANDING, "title_start", "", landing.inhalt(anzahl, ASSETS), sidebar=False)
    (ZIEL / LANDING).write_text(page, encoding="utf-8")
    return LANDING, len(landing.EINSTIEGE)


def main(ziel: Path = GALLERY, assets: str = "../") -> None:
    global ZIEL, ASSETS
    ZIEL, ASSETS = Path(ziel), assets
    ZIEL.mkdir(parents=True, exist_ok=True)
    ergebnisse = [
        render_components(),
        render_blocks(),
        render_charts(),
        render_flat("typeset.html", "title_typeset", TYPESET_DIR, "w-[820px]"),
        render_generator(),
        render_legal(),
    ]
    ergebnisse.insert(0, render_landing(dict(ergebnisse)))
    wo = ZIEL.relative_to(ROOT) if ZIEL.is_relative_to(ROOT) else ZIEL
    for datei, anzahl in ergebnisse:
        print(f"Galerie-Seite geschrieben -> {wo}/{datei}  ({anzahl} Einträge)")


if __name__ == "__main__":
    # python3 gallery/build.py [zielverzeichnis] [asset-praefix]
    argumente = sys.argv[1:]
    main(Path(argumente[0]) if argumente else GALLERY,
         argumente[1] if len(argumente) > 1 else "../")
