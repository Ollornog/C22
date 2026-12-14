# Theming — the axes C22 is built to expose

> Status: design concept. Some of this is **already true today** (radius scale, sidebar tokens,
> status tokens); some is a **target** the components must be refactored toward. The "Current state"
> table below marks which is which. This document builds on the SPOT/token rules in
> [`CLAUDE.md`](../CLAUDE.md) and must not contradict them.

## Goal

C22 is meant to be driven by a **self-built generator** modelled on
[`ui.shadcn.com/create`](https://ui.shadcn.com/create): a small set of **independent axes** that a user
mixes, where **every axis acts through tokens only** — never through per-component markup. Choosing a
different accent colour, a different radius, or a bigger type scale must be "swap the token values and
recompile", not "touch the components".

From that follows the **one hard rule of this document**, an extension of the token rule in `CLAUDE.md`:

> **No component may hard-code a value that an axis controls** — no literal colour, font-size, font
> family, or radius in component markup. If an axis owns it, the component reads it through a token or a
> token-backed utility (`bg-primary`, `text-sm`, `rounded-md`, `font-sans`).

The generator is a later chapter (Phase C). The job **now** is to make sure the token seams exist so that
generator can plug in without rewriting components.

## The 15 axes

| # | Axis | Controls (tokens) | shadcn parallel |
|---|------|-------------------|-----------------|
| 1 | **style** | the whole look bundle — today the 8 packs | `style` preset (vega…sera) |
| 2 | **base color** | neutral scale → `--background` `--foreground` `--muted` `--border` `--card` `--popover` | `baseColor` (neutral/stone/zinc/…) |
| 3 | **theme / accent** | `--primary` `--primary-foreground` `--ring` (+ derived charts) | `theme` (named accent) |
| 4 | **chart colors** | `--chart-1…5` | preview only? — see open points |
| 5 | **heading font** | `--font-heading` | *not a shadcn core token* — C22 extension |
| 6 | **base font** | `--font-sans` | `font` / `registry:font` |
| 7 | **typography scale** | `--text-*` sizes + line-heights (+ heading sizes derived) · `--tracking-*` · `--font-weight-heading` | *none* — deliberate C22 extension |
| 8 | **icon library** | which icon set the markup ships — C22 vendors **two** (lucide inline + Phosphor subset) | `iconLibrary` (lucide/radix/…) |
| 9 | **radius** | `--radius` → derived `--radius-sm/md/lg/xl` | `radius` |
| 10 | **menu** | sidebar colour scheme: `--sidebar*` (default / inverted) | `menuColor` |
| 11 | **menu accent** | `--sidebar-accent` intensity (subtle / bold) | `menuAccent` |
| 12 | **density** | `--spacing` (Tailwind-v4 spacing base) | *none* — C22 extension |
| 13 | **elevation / shadows** | `--shadow-*` | *none* — C22 extension |
| 14 | **motion** | `--tw-duration` / `--default-transition-duration` + easing vars | *none* — C22 extension |
| 15 | **icon weight / stroke** | `--icon-stroke` (lucide) · Phosphor weight variants | *none* — C22 extension |

**1 · style** — today the eight packs (`vega` `nova` `maia` `lyra` `mira` `luma` `sera` `rhea`) bundle
*everything*: base colour, accent, radius feel and component variants all ride inside one compiled pack
CSS. Seven of the names match shadcn's current style presets; `rhea` is C22-only. The **target** is to
decouple style from the other axes so that "style" governs spacing/shape/variant character while colour,
font and scale come from their own axes.

**2 · base color** — the neutral greyscale palette. It feeds the surface tokens (background, foreground,
muted, border, card, popover). shadcn's current values are `neutral/stone/zinc/mauve/olive/mist/taupe`
(the classic `gray`/`slate` were dropped).

**3 · theme / accent** — the single named accent that sets `--primary`/`--ring` and, downstream, the chart
palette. In shadcn this is the continuation of the old `ui.shadcn.com/themes` concept; the exact `/create`
field name is only **moderately** confirmed (see open points).

**4 · chart colors** — `--chart-1…5`, oklch, generator-settable. Per the research, shadcn most likely does
**not** expose charts as an independent axis — the chart swatches there are a *preview* of the palette
derived from the accent. C22 treats chart colours as tokens either way; whether they become a *user-facing
axis* or a *derived preview* is left open (Phase A only migrates them off hex).

**5 · heading font** — `--font-heading`, separate from the body font. shadcn does **not** carry this as a
core token (only `--font-sans`/`--font-mono` are documented; `--font-heading` appears in community
registries). C22 adopts it as a **deliberate extension** so headings can be themed independently.

**6 · base font** — `--font-sans`, the body/UI font.

**7 · typography scale** — a **deliberate C22 extension beyond shadcn** (explicit user requirement). The
size/line-height steps are exposed as overridable Tailwind-v4 `--text-*` tokens (with heading sizes
**derived** from them), so the generator can drive the whole scale. Components keep using `text-sm` /
`text-xl` utilities — those utilities sit **on** the tokens. See "Typography scale" below.
Two companions ride on this same axis: **letter-spacing** through the already var-based `--tracking-*`
tokens, and a dedicated **`--font-weight-heading`** so headings can be weighted independently of the body.

**8 · icon library** — lucide inline SVG is the default, but C22 already carries **two** libraries: it
vendors, alongside inline lucide, the **Phosphor** subset (MIT) brought over from the old C22
([`c22/static/js/icons.js`](../c22/static/js/icons.js): 6 weights, `viewBox="0 0 256 256"`,
`fill="currentColor"`). Like shadcn's `iconLibrary`, the *library switch* is an
**install-/generation-time** decision (which set the emitted markup imports), **not** a runtime switch,
and that switch stays a **later chapter** (Phase C) — only the vendoring happens now.
The **foundation for that switch exists today**: every inline lucide icon carries its machine-readable
name as `data-icon-lu="<lucide-name>"` (written/verified by
[`tools/annotate-icons.py`](../tools/annotate-icons.py) against a pinned `lucide-static`; enforced by
rule 11 of the hygiene suite), Phosphor is named via `data-icon-ph`. A generation-time tool swaps icon
markup **by name** — anonymous paths would make the axis unbuildable. The cross-library name mapping
lives in [`icons.md`](icons.md). (`data-icon` itself stays what Basecoat defines:
`inline-start`/`inline-end` icon padding — a functional selector, not a name.)

**9 · radius** — `--radius` with a derived scale. **Already present** (see below).

**10 · menu** — the **sidebar** colour scheme via the `--sidebar*` token set (`default` / `inverted`).
**This is NOT the dropdown `--accent`.** The menu axis lets the sidebar be coloured independently of the
rest of the app (e.g. dark sidebar + light content). Do not confuse it with hover/active states in
menus/lists, which use `bg-accent`/`text-accent-foreground` per `CLAUDE.md`.

**11 · menu accent** — the **intensity** of `--sidebar-accent` (hover/active inside the sidebar):
`subtle` (default) / `bold`. Again a *sidebar* token, not the general `--accent`.

**12 · density** — Tailwind v4 computes every spacing utility as `calc(var(--spacing) * N)`. A single
`--spacing` token is therefore the **entire density axis** (compact / normal / roomy): override it and
every gap, padding and control height scales together. Already var-based — the axis is just the
documented override point, not a new mechanism.

**13 · elevation / shadows** — shadows as `--shadow-*` **runtime** tokens (mapped through `@theme inline`),
so each style can carry its own shadow character (hard vs. soft). Components use `shadow-*` utilities that
sit **on** the tokens, never literal shadow values in markup.

**14 · motion** — transition duration and easing through the Tailwind vars
(`var(--tw-duration, var(--default-transition-duration))` and the easing vars). Gives a **calm / snappy**
axis and, more importantly, the single seam at which `prefers-reduced-motion` is honoured.

**15 · icon weight / stroke** — *(decided 2026-07-17, lifting the 2026-07-15 exclusion)*. Icon weight is
now an axis, expressed per library: for **stroke** icons (lucide) it rides on **`--icon-stroke`** as a CSS
variable; for **fill** icons (Phosphor) it rides on the weight variants
`thin` / `light` / `regular` / `bold` / `fill` / `duotone`.

> **Not an axis — hygiene only:** a small **z-index ladder** (a handful of named layering steps for
> popovers, overlays and toasts) is kept as a **convention**, not a user-facing axis. It exists so stacking
> stays consistent across components, not to be themed.

## The variant contract

Variants and parts work **the same way across every component**. This is lived convention, now normative:
a component's look and behaviour are selected by **attributes on its semantic class**, never by bolting on
utility classes. The vocabulary is fixed so a variant means the same thing everywhere.

| Concern | Mechanism | Examples |
|---------|-----------|----------|
| Visual variant | `data-variant` on the semantic class; values **lowercase-kebab** | `outline` `ghost` `destructive` `secondary` `muted` `warning` |
| Size | `data-size` | `sm` `xs` `lg` `icon` `icon-sm` |
| Position / direction | `data-side` / `data-align` / `data-orientation` | `top` `start` `horizontal` |
| State | `aria-*` + `data-state` / `data-invalid` / `data-disabled` / `data-selected` | `aria-expanded`, `data-state="open"` |
| Behaviour | component-specific `data-*` | `data-close` `data-auto-highlight` `data-filter` `data-mode` |
| Parts of a component | semantic slots `header` / `section` / `footer` / `figure` / `aside` + `role=` — **not** extra classes | `<header>`/`<footer>` inside a card, `role="group"` |

**Justified exceptions** (named so they stay exceptions, not drift):

- `avatar[data-shape]` — shape is **not** a visual variant, so it gets its own attribute.
- structural own-classes that carry their **own anatomy** rather than an optical variant:
  `badge-split`, `item-media`, `bubble-group`.

The contract is checked **mechanically** by the hygiene test suite
([`tests/test_conventions.py`](../tests/test_conventions.py)) — it is enforced, not just documented.

## Target token set

Full set defined in `:root` + `.dark`, colours in **oklch**, exposed to utilities through `@theme inline`
(Tailwind v4, shadcn convention) — producing `--color-*` utilities like `bg-background`,
`text-primary-foreground`, `bg-sidebar`.

**Naming follows shadcn v4** (`--sidebar`, *not* `--sidebar-background`; foreground suffix dropped on
surface pairs: `--primary` ⇄ `--primary-foreground`).

| Group | Tokens |
|-------|--------|
| Surfaces | `--background` `--foreground` `--card(-foreground)` `--popover(-foreground)` |
| Accent/semantic | `--primary(-foreground)` `--secondary(-foreground)` `--muted(-foreground)` `--accent(-foreground)` `--destructive` |
| Lines | `--border` `--input` `--ring` |
| Charts | `--chart-1…5` |
| Sidebar (menu) | `--sidebar` `--sidebar-foreground` `--sidebar-primary(-foreground)` `--sidebar-accent(-foreground)` `--sidebar-border` `--sidebar-ring` |
| Radius | `--radius` (+ derived `--radius-sm/md/lg/xl`) |
| Fonts | `--font-sans` `--font-heading` `--font-mono` |
| Type scale | `--text-xs … --text-4xl` (each with line-height) |
| **C22 additions** | `--success(-foreground)` `--warning(-foreground)` `--info(-foreground)` `--overlay-control` `--overlay-shadow-*` |

The C22 additions live in [`tokens.css`](../c22/static/css/tokens.css) — vega/Basecoat ships only
`--destructive`, so C22 adds the full traffic-light set plus the theme-independent overlay-control tokens
(the one sanctioned "fixed colour" case from `CLAUDE.md`, expressed as tokens).

<a id="colour-sets"></a>
### Colour sets: any colours on any form (phase B)

No vendored style pack and no form pack sets a colour token; colour comes from `base.css` + `tokens.css` and from the
brand packs (`spica`, `ankaa`). So colour and form are separate already, and the build makes them freely combinable:

- `c22/axes.py` names the colour axes (`FARB_ACHSEN`: base-color, accent, status, chart, menu, menu-accent) and the
  colour tokens outside the registry (`FARB_ZUSATZ`: selection, tab marker, table levels). Everything else is form.
- `scripts/build-gallery.sh` writes for every brand pack a **colour layer** `c22-color-<pack>.css`
  (`scripts/token_file.py --colors packs/<pack>.css`): only its colour tokens, light on `:root`, dark on `.dark`. A token
  the pack sets that no axis and no colour list knows stops the build — classify it first.
- Loaded **after** any compiled pack, the layer wins by order and that pack wears these colours on its own form: lyra's
  square corners in ankaa's warm grey and orange. Derived tokens (`--selection`, the table levels …) follow by `var()`.
- The gallery has a second switch "Farben/Colours" (`?color=spica`, remembered like the pack); "Pack" means the pack's
  own colours. Which packs are colour sets is the list `COLORS` in the build script and in `gallery/build.py`;
  `tests/test_axes.py` keeps both equal to the packs that bring their own surfaces or accent.

An app takes a combination by loading two files: `c22-<form>.css`, then `c22-color-<colours>.css`.

<a id="token-file-per-pack"></a>
### Token file per pack (for pages C22 does not own)

A compiled pack `c22-<pack>.css` (about 450 KB) carries global rules — `.card`, `.tabs`, the reset — that collide on a
page C22 does not own: an auth gateway's login page, a third-party tool that only wants to look like the app beside it.
So `scripts/build-gallery.sh` writes next to every pack a **pure token file** `c22-tokens-<pack>.css`
(`scripts/token_file.py`, about 12 KB):

- every custom property the pack sets on a root selector (`:root`, `:host`, `html`) and on `.dark` / `html.dark` — the
  set above, the axis tokens, the `@theme` variables (`--color-*`, `--text-*`, `--radius-*`), the sidebar and
  scrollbar tokens; Tailwind's own `--tw-*` helpers stay out;
- the `@font-face` of the embedded Inter (`--font-sans` names it); its url is relative, so the file sits in the same
  folder as the pack and `../fonts/` resolves the same way;
- the wrappers those rules sit in (`@layer theme`, `@supports`, `@media (prefers-reduced-motion)`), so the cascade
  between layered and unlayered values is exactly the pack's.

Nothing else: no class, no element rule, no `@keyframes`, no `color-scheme`. Light/dark switches as in the full pack,
with the class `dark` on `<html>`. A page reads the values with `var(--primary)` and its own markup. The browser
suite measures it per pack: every token computes in light and dark exactly as with the full pack, a `.card`/`.tabs`
of the page stays unstyled, and the font loads.

### Radius scale (already present)

Derived from a single `--radius`, per shadcn:

```css
--radius: 0.625rem;
--radius-sm: calc(var(--radius) * 0.6);
--radius-md: calc(var(--radius) * 0.8);
--radius-lg: var(--radius);
--radius-xl: calc(var(--radius) * 1.4);
```

### Typography scale (target — Phase A)

Today typography is hard-coded as utility chains directly in the markup
([`typography.html`](../c22/typeset/typography.html): `text-4xl`, `leading-7`, `text-xl`…). The **target**
is to expose the scale as overridable tokens so the generator can move the whole ramp at once, while
components keep the familiar utilities:

```css
@theme {
  --text-xs: 0.75rem;   --text-xs--line-height: 1rem;
  --text-sm: 0.875rem;  --text-sm--line-height: 1.25rem;
  --text-base: 1rem;    --text-base--line-height: 1.5rem;
  /* … up to --text-4xl; heading sizes reference these steps */
}
```

Rule: components **MUST** use the utility (`text-sm`), never a literal (`text-[13px]`) — the only
sanctioned literal stays `<code class="text-[11px]">` inside example labels, as in `CLAUDE.md`.

## Layout packs: a pack that changes the form of building blocks

Decision: [ADR-2](../backlog/ADR-2-layout-packs.md). An app that does not want the standard look of a layout takes
its **own pack**, named after its repository — never block CSS with classes of its own (the hygiene suite's rule 14
fails on any `app-*.css` and any `.c22-app-*` root class; the last such file, `app-workspace.css`, went to `archive/`
with T-20). Such a pack is an ordinary
pack file (`c22/static/css/packs/<name>.css`, `@c22-form`, every axis named) that names the blocks it shapes in its
head, `@c22-layout: workspace`, and may then:

1. **set the block's form tokens** on the block root (`.workspace { --workspace-section-head-bg: … }`). The block
   declares each of them in `components.css` with a default that is the look of every other pack, and reads it;
2. **carry block-scoped rules** in `@layer components` for the fine fit of foundation components inside the block
   (the search field in the top row, a badge as a square chip in the window head). Every selector starts at a
   block named under `@c22-layout`, uses only C22 classes, and takes its values from tokens.

`tests/test_axes.py` (part D) checks those limits; the axis rules (no literal radius, size, shadow, duration) apply
to a layout pack like to `components.css`. An app picks the pack the usual way, by linking `c22-<name>.css`; the
gallery shows it with `?pack=<name>`, and `tests/test_visual.py` pins the reshaped blocks in both the pack and vega
(`PACK_ABSCHNITTE`). First layout pack: `underdoc` (`@c22-layout: workspace, editor` — UnderDoc's approved
workspace mockup on `.workspace` and the `.editor-*` parts; blocks `document-workspace.html`, `workspace-editing.html`,
`workspace-more.html`, `workspace-views.html` in `blocks/navigation/`).

What `underdoc` sets as form tokens of the workspace, beside sizes of text and the head of a collection: the bar of an
open entry against one kept open (`--workspace-open-bar` 1px, `--workspace-pinned-bar` 3px; other packs draw both at
3px), the width of nav1 on the phone (`--workspace-phone-nav1`, 70px; otherwise `--workspace-step-1`) and where the drawer of
a window starts (`--workspace-drawer-top`: under a head of one line with the read/edit toggle, 74px; otherwise 0, the
drawer covers the head). Its rows that are controls (`button.item`, `label.item`) hover with the accent ground instead of
the veil.

**Where an app hangs what a layout pack shapes.** A pack rule starts at a block root, so a part takes the pack's form
only *inside* that block. For the workspace this means: the app's menus (`.command`, `.dropdown-menu`, popovers) hang
inside `.workspace` — beside their trigger, or as a child of `.workspace` the app positions itself — not at the end of
`<body>`. A context menu (`.context-menu > [data-cm-panel]`) counts as such a menu: its panel is fixed to the viewport,
but it takes the pack's form as long as it sits in the workspace's tree. A menu outside keeps the plain pack look (the menus of `workspace-more.html` are such examples).

**Parts that sit inside an editor's own DOM** (CodeMirror's lines, widgets, marks: `.editor [data-used]`,
`[data-block][data-active]`, `[data-part][data-framed]`, `.dropgap.held`) take C22's rules from `@layer components`,
while the editor's own CSS is unlayered and outranks any layer. So these parts never rely on padding, margin or a
cursor the editor also sets: the frame over a run of lines is a `::before` beside the line (no line gets higher), and the
grabbing cursor while a block is held is the one `!important` there. In the pack `underdoc` the comment bubble stands
30px out, inside the window's 30px room at the end.

**The live preview of a Markdown editor** follows the same rule. CodeMirror's decorations carry attributes, not classes:
`data-md` (a list of words) on a line, a mark or a widget, `data-md-edge` on the edges of a code block; `.editor
[data-md~=…]` gives them the typeset canon's look (heading sizes through the form tokens `--editor-h1`…`-h4`, which the
pack `underdoc` sets to the sizes of its read pages). CodeMirror pads every line in its unlayered base theme, so no rule
there sets a padding on a line: a quote stands in by a margin with its bar drawn by `::after` in it, a code block by
transparent borders over its muted ground. An app's own unlayered rule on the same property would still win; the app
drops its own look of these parts and keeps only the editor's structure (its font, the scroller, the cursor, the
selection). The browser suite measures the indents again under CodeMirror's line padding and under an app's reset.
The room round a heading is the typeset canon's too (1.8 × `--flow` above it, half a `--flow` below h2 to h4): a
transparent `border-top` on the heading's line (drawn in whole pixels, so within a pixel of the reading view), the blank
line before it (also with an empty `[data-block]` wrapper between) without height, the one after it half as high. A drawn
table may stand in the box it has when read: `data-md="table"` on its `.table-container`, with the reading view's frame.

**Menus and lists in a section that scrolls** take `data-popover-fixed` (on a `.dropdown-menu` or a `.combobox`): the
panel is fixed and placed by c22.js, inside a dialog relative to the dialog's box (its containing block, since Basecoat
centres it with translate and scale), upwards when there is no room below, following its trigger while the section
scrolls. A grouped combobox shows a line between groups only while groups with hits stand on both sides of it (CSS on
Basecoat's `aria-hidden`; its script stays as it is).

## Current state

Per axis: ✅ present · ⚠️ partial · ❌ missing.

| # | Axis | State | Today |
|---|------|-------|-------|
| 1 | style | ⚠️ | 8 packs, but **monolithic** — colour/accent/radius all bundled per pack |
| 2 | base color | ⚠️ | neutral greyscale in oklch, but fixed inside each pack, not its own axis |
| 3 | theme / accent | ⚠️ | `--primary`/`--ring` present; baked into the pack, not selectable |
| 4 | chart colors | ❌ | `--chart-1…5` shipped as **hex** (`#93c5fd`…), not oklch, not generator-set |
| 5 | heading font | ❌ | no `--font-heading`; headings inherit `--font-sans` |
| 6 | base font | ✅ | `--font-sans` = Inter, embedded web font in `tokens.css` |
| 7 | typography scale | ❌ | sizes/line-heights **hard-coded as utilities**; `--tracking-*` var-based, no `--font-weight-heading` yet |
| 8 | icon library | ⚠️ | lucide inline; Phosphor subset vendored (`icons.js`), but library-switch not parameterised |
| 9 | radius | ✅ | `--radius` + derived `--radius-sm/md/lg/xl` |
| 10 | menu | ✅ | full `--sidebar*` set in oklch (`:root` + `.dark`) |
| 11 | menu accent | ⚠️ | `--sidebar-accent` exists; no `subtle`/`bold` switch yet |
| 12 | density | ⚠️ | `--spacing` is Tailwind's default; not yet exposed as a labelled override |
| 13 | elevation / shadows | ❌ | raw `shadow-*` utilities; no `--shadow-*` runtime tokens |
| 14 | motion | ❌ | durations inline per component; no motion tokens / reduced-motion seam |
| 15 | icon weight / stroke | ⚠️ | lucide stroke fixed at `2`; Phosphor weights available but not tokenised |

## Generator / preset sketch (later)

shadcn's own output is **not** a CSS copy-paste block but a **preset**: the whole design-system config
(style, base, accent, fonts, iconLibrary, radius, menuColor/menuAccent) packed into a version-prefixed
**base62 code** (e.g. `a2r6bw`), applied via CLI:

- `init --preset <named|code|url>` — new project
- `apply <code>` — overwrite an existing project
- `apply <code> --only theme` / `--only font` — partial

A C22 equivalent is conceivable along the same lines: axis values → a generated `tokens-<name>.css` that
the build picks up, optionally addressable by a short code. **Details are deliberately left open** until
Phase C — the point of Phases A/B is only to make the token seams exist.

## Roadmap

| Phase | When | Scope |
|-------|------|-------|
| **A** | now (this branch) | add `--font-heading` + `--font-weight-heading`; expose the typography scale as `--text-*` tokens; migrate `--chart-1…5` to oklch; wire the `--spacing` **density** override, `--shadow-*` **elevation** tokens, **motion** vars + reduced-motion seam, `--icon-stroke` and **vendor the Phosphor weight subset**; add the z-index ladder |
| **B** | done 2026-12-14 (T-26) | colour and form combine freely: see [Colour sets](#colour-sets) |
| **C** | a later chapter | build the generator itself + the **icon-library** *switch* axis |

## Open points (from the research, kept honest)

- **Chart axis** — not confirmed as an independent axis in shadcn; likely a preview of the accent-derived
  palette. C22 keeps chart tokens either way; axis-vs-derived is undecided. *(confidence: low)*
- **`--font-heading`** — a **community convention**, not a documented shadcn core token. C22 adopts it as a
  deliberate extension, aware it diverges. *(confidence: medium)*
- **"theme" field name** — the accent axis's exact `/create` field name is only moderately evidenced;
  the *concept* (named accent → `--primary`/`--ring`) is solid. *(confidence: medium)*
- **Radius multipliers** — **decided 2026-07-30 in favour of multiplication**, on an argument the
  sources do not give: an *additive* derivation cannot close the axis. With `--radius: 0`,
  `calc(var(--radius) + 4px)` still yields 4px, so every card kept a residual rounding in a square
  pack — the axis silently refused its own end value. C22 derives `sm/md/lg/xl` as
  `× 0.6 / × 0.8 / × 1 / × 1.4`, which reproduces the previous pixel values at the default
  `0.625rem` (6 / 8 / 10 / 14 px) and reaches a true 0.

Full primary-source research (dated 2026-07-17, adversarially checked) is kept on the maintainer's
notes — this document is the repo-facing summary.
