# Changelog

All notable changes to this project are documented here.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Rest of UnderDoc T-16: (1) page choice in a block's handle menu — a `.command` (search field + list with the path as a
  second line, a back button) inside the `.editor-handle` popover instead of a `select` in a row; (2) `dl[data-kinds]` in
  the facts panel: a small muted kind word (block, part, section, value) in its own column before each embedding, no
  badge, no second colour; (3) the demo group: `section[data-demo]` (nav3) and `.workspace-item[data-demo]` (nav2) with
  a dashed frame and the word "Demo" as an `outline` badge in the head, content not dimmed. Examples in the blocks
  "Arbeitsbereich: Bearbeiten" and "Arbeitsbereich: Ziehen, Neu, …"; browser check `nachtrag_t16`.

- Phone form: a message (`.toaster`) inside the workspace stands above the bottom bar instead of on it, so a tap on the
  bar is never caught by it (T-30, from UnderDoc T-105).
- Phone form of the workspace (T-30, from UnderDoc T-105): `data-form="phone"` on `.workspace` turns it, below md only,
  into screens (`data-screen="nav2|nav3|window"`, each the full width) with `.workspace-top` as the head of the screen,
  `nav.tab-bar` as the bottom row of the grid, a round `.btn[data-fab]` above it and the `.context-menu` as a sheet from
  the bottom. Rows, entries of the bar and of the sheet are at least 48px high. Opt-in: without the attribute, and from
  md on, nothing changes. Block "Arbeitsbereich am Handy", browser check `handy_form`; mutations red.

- Sign-in and sign-up blocks for an auth gateway (T-23, modelled on TinySesam): all ways (password, passkey, a provider,
  one-time code, approval on another device), the states error / loading / locked / success in words and with an icon,
  sign-up closed and by invitation, forgot password (request, sent, new password). Labels, `autocomplete`,
  `inputmode`, hints before the field via `aria-describedby`, errors via `aria-invalid`. The show-password button ships
  `hidden` and c22.js shows it (no dead button without JavaScript). The error of the existing sign-in card got its
  icon, its passkey button too. Browser check `anmeldung` over every sign-in/sign-up block; two mutations red.

- Colour and form combine freely (T-26, theming phase B): every brand pack also builds a colour layer
  `c22-color-<pack>.css` (only the colour axes, light and dark; `scripts/token_file.py --colors`), wearable over any
  pack's form. The gallery has a "Colours" switch (`?color=`). `c22/axes.py` names the colour axes and the colour
  tokens outside the registry; an unclassified token stops the build. Browser check (lyra with ankaa's colours: the
  colours are ankaa's, light and dark, the form stays lyra's), reference images of two combinations, mutations red.

- Danger zone with typed confirmation (T-16, from UnderDoc): `form.card[data-variant="destructive"]` with a field
  `input[data-confirm-value]`; c22.js keeps the submit button disabled until the value matches exactly, `pattern` +
  `required` hold it without JavaScript. Browser check (empty, wrong, lower case, too long, exact); mutation red.
- Blocks from DashMyBoard's widget contract: a figure tile (T-29: label, value, hint, optional `progress.progress`, no
  inline style) and a widget card with its state (T-28: `data-state` loading/live/stale/error, the state as a badge in
  words with an icon in a `role="status"` head, `aria-busy` with skeleton lines, an alert with a retry button). Browser
  check against inline style, for words and icons per state and for the busy/error parts; mutations red.
- Sidebar tree (T-25): a group that is a page itself, `li[data-tree]` with the link and a `details` whose `summary` holds
  only the arrow (named by `aria-label`). Two controls side by side as in the WAI-ARIA disclosure navigation pattern,
  never a link inside `summary`; the arrow stands at the link's height in every pack (`display: contents` on
  `details`), the opened list below. Following the link also opens the group (`c22.js`). Gallery example in the
  sidebar; browser checks for layout, accessible name and state, keyboard order and the open-on-follow; two mutations
  red.
- Charts (T-24): bars that run to the right, `"orientation": "horizontal"` on `bar`/`bars`/`stacked` (categories down
  the left, long names get up to a third of the width, the box grows with the number of categories); stacked areas,
  `"area": "stacked"` on `line`/`smooth` (one band per series, tooltip top series first); `"area": true` now fills
  every series, not only a single one. The full pie was already there (`type: "pie"`, `inner: 0`); the donut header
  said otherwise and is corrected. Browser checks for geometry and tooltip, three mutations red.
- Pure token file per pack, `c22-tokens-<pack>.css` (T-21): the build writes it next to every compiled pack. Only the
  custom properties on the root and on `html.dark` plus the embedded Inter, about 12 KB instead of about 450 KB, and no
  classes, so a page C22 does not own (an auth gateway's login page) can take the values without its `.card` or
  `.tabs` colliding. `scripts/token_file.py`; offline suite `tests/test_token_file.py`, browser check per pack (every
  token light and dark as with the full pack, foreign classes unstyled, font loads). Two mutations red.

### Fixed

- Browser suite: a capture could come out with a box missing (the counters example of the sidebar, a box with its own
  layer: frame, sidebar and text blank) on a busy machine, because the compositor drew a layer whose tiles were not
  rasterised yet. The test Chrome now starts with `--run-all-compositor-stages-before-draw`. No reference image changes.
  The page-choice check `nachtrag_t16` also reports the state of the list items and the field when it fails.

### Changed

- Contact address is now mail@ollornog.de.

### Security

- Comments, tests and notes no longer name private infrastructure (a host or a private tool); wording is neutral. No behaviour change.
- Explorer tables: a `data-href` on a row or a merged cell opens only a target on the page's own origin (relative paths
  included). A `javascript:` or `data:` URL, another site or a protocol-relative `//host` opens nothing; before, a
  double click ran a `javascript:` target as script (CodeQL `js/xss-through-dom`, also in every app that embeds
  `c22.js`). `window.C22.safeHref(href)` gives the checked URL or `null`. Browser check and 5 mutations red.

### Added

- `data-popover-fixed` on a `.combobox` (from UnderDoc's rights dialog): its list leaves a section that scrolls, also
  inside a `dialog.dialog` (c22.js places it relative to the dialog's box, Basecoat's translate and scale make that its
  containing block); as wide as the field; upwards when there is no room below the field; it follows the field while the
  section or the page scrolls. The same for `.dropdown-menu[data-popover-fixed]`. Shown in `rights.html`.
- Live preview: a drawn table may stand in its reading box, `data-md="table"` on the `.table-container` (with the
  reading view's frame, so it looks the same in both); a table whose rows stand straight in it draws no line under the
  last row.

### Fixed

- The "Demo" badge of an entry in nav2 (`.workspace-item > .badge`) no longer takes the row: the rules for the entry's name
  (`> span:not(.avatar)`: ellipsis, `width: 100%`, `display: block` below md) matched the badge too and stretched it; they
  now leave `.badge` out and the badge keeps its own width (`flex: none`), so the name gets the rest, with an ellipsis.
  Browser check `demo_kapsel` (390 and 1280 px); example "Operations" in the workspace block.
- Gallery: the Basecoat / shadcn links of a code fold no longer sit inside the `<summary>` (a link there is a nested
  interactive element); they stand beside it.
- ci: Dependabot pip jobs work again. The `registries:` block (PyPI as the only Python index) is removed: any
  configured registry switches on `reject-external-code`, and dependabot-core's pip file parser then aborts every
  job with `unexpected_external_code`, so no pip update PR was opened. Guard against dependabot-core#12260 dropped.
- Live preview: a heading in `.editor` has the room it has in `.typeset` (1.8 × `--flow` above it, half a `--flow`
  below h2 to h4): a transparent border above its line (CodeMirror's unlayered line padding would outrank a padding), the
  blank line before it without height, also with an empty `[data-block]` wrapper between. UnderDoc's bridge goes.
- A grouped combobox while one types: Basecoat hides a group without a hit but not the line after it, so two lines stood
  under the hit, or one at the top or bottom. A line now shows only between two visible groups (CSS, Basecoat unchanged).
- `data-popover-fixed`: a panel aligned to the end, or one that opens upwards, no longer keeps Basecoat's other inset
  (`inset-inline-start: 0`, `top: 100%`), and the gap to the trigger is 4px as when absolute (it was 8px).

- A log in a column of the workspace (`ol.timeline` in nav3): the heads of its entries no longer take the column
  heading's look (capitals, wide letters, the time pushed onto a line of its own).
- Phone: nav2 and nav3 open over the window (`.workspace[data-nav-open]`) cover what sticks in a sheet in the window; its
  corner cell (z-30) stood above them. The window, its tabs and windows are their own stacking context while they are open.
- Browser suite: a page counts as loaded once no CSS transition runs any more. The gallery picks the pack of `?pack=`
  after the page was first styled with the default pack, so every `.btn` ran 150 ms from vega's value to the chosen
  pack's; the probe "Pack underdoc: … Bearbeiten gefüllt" read in between and failed about every second run (red on
  `main`). Waits on the state, not on a time.

### Added

- **Gaps from UnderDoc's last switch (T-19, fifth round)**:
  - The live preview of a Markdown editor (CodeMirror with decorations): lines, marks and widgets say what they are by
    `data-md` (`h1`…`h6`, `quote`, `codeblock` + `data-md-edge="first|last"`, `table-source`, `blank`; `strong`, `em`,
    `del`, `code`, `link`, `wiki`, `url`, `done`, `info`, `directive`, `mark`; `bullet`, `task`, `image`, `image-alt`,
    `rule`, `table`), `.editor [data-md~=…]` gives them the typeset canon's look; heading sizes are the form tokens
    `--editor-h1`…`-h4` (pack `underdoc`: the sizes of its pages when read). The rules set nothing CodeMirror's unlayered
    base theme sets on lines (no padding: a quote stands in by a margin, a code block by transparent borders), so they
    apply from `@layer components` without `!important`. New example in `workspace-editing.html`.
  - The current row of a sheet: `tr[aria-current]` or `th[scope=row][aria-current]` in `.table[data-sticky="sheet"]` —
    the number filled with the primary role and bold, the row between two lines; a selected number stays tint and bar.
  - A column aligned in Markdown, `th`/`td[align]` in a `.table`, aligns in the head too (the vendor's start alignment
    of head cells outranked the attribute).
  - Recipe: a grouped `.combobox` without Basecoat's global behaviour — an app with menus of its own loads Basecoat's core
    and `combobox.min.js` (`c22/vendor/basecoat/dist/js/`) instead of `basecoat.all.min.js`; proven by a probe page in
    the browser suite (a combobox rendered after load filters across its groups and picks, an app's `.dropdown-menu`
    stays untouched).
  - New example in `workspace-views.html`: a log in nav3 and a sheet in the window with the row of a hit.
- **Menus and views from UnderDoc's switch (T-19, fourth round)**, shown in `workspace-views.html`:
  - A context menu inside `.workspace` takes the pack's menu size (pack `underdoc`: 13px rows, 11.5px description); a
    description (`[role=menuitem] > div > span + small`) is a muted second line in a context menu as in the other menus.
  - The icon in the head of a drawer is 16px by the block (no `size-4` needed); the name follows it, the close button keeps
    to the end.
  - The current hit of a search on the page, `mark[aria-current]` in `.typeset` and `.workspace-main`: framed and bold, not
    only another colour; a `mark` in `.typeset` takes the found word's tint (before: the browser's yellow).
  - `.comment-anchor[data-comment-focus]`: the element whose comments are open, on the accent ground with a frame.
  - Form token `--workspace-drawer-top` (default 0: the drawer covers the head; a `.workspace-main` outside `.workspace`
    keeps 0); the pack `underdoc` lets the drawer start under the head of the window, as in the mockup.
  - Rows that are controls: `label.item` hovers like a link or button row; `button.item[aria-pressed]` is a switch — off
    dashed and muted, on with the word in its aside bold. In the pack `underdoc` such rows hover with the accent ground.
  - New example "Module als Schalter"; the comments example also shows a search on the page and the element in focus.

### Changed

- T-19 replacement list: `.clockbtn` is `.btn[data-variant=outline]` with `aria-pressed`, not `[data-clock]` (that is the
  clock face of the date picker); lines for `.cfocus`, `mark.cur`, `.modrow`, `.fhead` with an icon and `.ctxpop`.
- The name in the head of a drawer with an icon no longer stands centred between icon and close button.
- Docs fast lane: a classifier job runs `scripts/_nur_text.sh`; on a text-only PR audit and the Pages build skip (a
  skipped job is a green check; the `if:` is the fail-safe form checked by the kit). Push, schedule and manual runs
  behave as before.

### Added

- **Editor parts from UnderDoc's editor (T-19, third round)**, shown in two new examples of `workspace-editing.html`:
  - `[data-block][data-active]`: the handle of the active block (in an editor: the block with the cursor) shows without
    hover or focus — an editor whose lines are not inside the wrapper cannot reach it otherwise.
  - `.editor [data-used="first|middle|last|only"]`: a block used elsewhere is one frame over its sibling lines (an editor
    draws each line as an element); the frame is drawn by `::before`, so no line gets higher and the text stays put.
  - A task list in `.typeset` (`li > input[type=checkbox]`, as Markdown renders `- [ ]`): the box takes the place of the
    bullet, a wrapped line starts under the text, a done task is muted and struck through.
  - `[data-part][data-framed="continued"]`: a further piece of a part over several lines, framed without its name.
  - `.dropgap.held` in `.typeset` and `.editor`: the gap of a block held by its handle, cut to its first lines, the
    paragraph gap around it; nothing in the page is selectable while it is there. A handle that drags
    (`.editor-handle [data-drag]`) shows the open hand and takes a finger without scrolling the page.
  - On a touch device (`(hover: none) and (pointer: coarse)`) a block's handle and the comment bubble stay half visible,
    so a finger finds them.
- **Block "Arbeitsbereich: Post, Aufgaben, Kalender, Tafel, Assistent, Kommentare, Suche"** (T-19 step 4,
  `blocks/navigation/workspace-views.html`): the other views of UnderDoc's workspace from C22 parts — `.item` lists in
  nav3 and the window (an item's `header` as a muted line over its title, `data-state="unread"` bold, `aria-current`
  tinted with a bar, a checked checkbox strikes the title through, `aside > time`, `mark` in an excerpt), the facts of a
  message as `dl` first in the document column, `table.month-sheet` with entries (`td > small`), the assistant and the
  comments in the window's drawer (`[role=log]` of bubbles; `ol.timeline` with nested replies and `li[data-state=done]`),
  the saved search as `.filter-bar`. Reference images in vega and `underdoc`; the pack gives them the mockup's look.
- **Board** (`.board`): columns of cards side by side, each a `.card[data-size=sm]` with a count in its heading;
  scrolls sideways.
- **Dragging a tab, drop zones of a window**: `.workspace-tab[data-drop="before|after|slot"]` (line, stand-in) and
  `.workspace-main > [data-drop-zone="start|end|here"]` (`data-size="sm"`: a strip at the edge) with the word as
  content, so it is translated with the page.
- **A space and a line between entries** (`hr[data-variant="space"]`, `hr`): in nav1/nav2 and in a list of nav3; one the
  user places and drags like an entry is a row holding only the hr (`div` in nav2, `li > div` in a list), as tall as the
  line or the space (14px), not as an entry. New variant value `space` in the closed vocabulary.
- **Open against kept open** (`.workspace-item[aria-current]` vs. `…[data-pinned]`): form tokens `--workspace-open-bar`
  and `--workspace-pinned-bar` (both 3px by default); the pack `underdoc` draws a thin line for open, a thick one for kept
  open, as in the mockup (a shape, not only a colour).
- **Phone width of nav1** as a form token `--workspace-phone-nav1` (default `--workspace-step-1`, 84px); nav2 and nav3
  open beside it. The pack `underdoc` sets 70px with 10px words.
- **`data-behaviour="app"` on `.workspace`**: c22.js leaves that workspace to the app (no pointer, keys, clicks, double
  click, context-menu heading, restore or grip labels there); its other parts keep working inside.

- **Block editor building blocks** (T-19 step 2, block "Arbeitsbereich: Bearbeiten"): `.editor-bar` (a toolbar of
  groups that wraps into a second line; as a row of the window or floating above a block), `.editor-block` (add button
  + text area), `.editor` with `[data-used]` (a block used elsewhere, framed, says where), a block's handle
  (`[data-block]` > `.dropdown-menu.editor-handle`, shown on hover, focus and while open), `figure.editor-embed`
  (`data-state="missing"`), `[data-part]` (`data-framed` shows its name), the read/edit toggle `.btn[data-mode]` in the
  window head. Menu entries may carry a description line (`div > span + small`).
- **Workspace: several windows and contents as a column** (T-19 step 3): `.workspace-windows` > `.workspace-window`,
  the active one `data-focus` (frame; the others fade); on a phone only the active one. `nav.toc` first in the window's
  section stands beside the document (`--workspace-toc`).
- **Dragging on the building block**: the drag module's states (`.dropgap`, `.idle`, `.copy`, `.drop-into`) for
  `.workspace-tree`, plus `aria-selected`, `data-ref` (italic) and renaming in the row; the gallery demo of
  `app-workspace-drag.js` runs on both lists.
- **Block "Arbeitsbereich: Ziehen, Neu, Ansicht, Datei, Tabelle"**: drag states and New, New from a template, the gear
  as the window's drawer with segments, a file with its panel, the spreadsheet — the rest of UnderDoc's examples from
  C22 parts. Pack `underdoc` fills chosen states (editing, segments, alignment) with the primary role and makes the
  editor bar compact. Reference images of both new blocks in vega and `underdoc`; the replacement list in backlog T-19
  now covers every class of `app-workspace.css`.


- **Layout pack `underdoc`** (ADR-2): a pack that changes the *form* of building blocks, not only their colours. It
  sets the workspace's form tokens and carries a few block-scoped rules in `@layer components`; no class or markup
  of its own. With it the workspace looks like UnderDoc's approved mockup (band behind the heading of an open
  collection, smaller capitals, tags as square chips, compact path, 15px document, accent-tinted rows); without it
  the same block looks like the rest of the chosen pack. Link `c22-underdoc.css`; in the gallery's pack picker as
  "UnderDoc" (`?pack=underdoc`). Also turns the radius axis a notch tighter (`--radius: 0.5rem`) and the typeset
  axis to the mockup's prose (leading 1.5, shorter paragraph gap) for everything in that pack.
- **Block "Arbeitsbereich mit Dokument"** (`blocks/navigation/document-workspace.html`): UnderDoc's workspace built
  from `.workspace` only, light and dark; reference images in vega and in `underdoc`.
- **Workspace: document column and status line.** `main > section > article.typeset` is centred with a width from
  `data-width` (`slim` default, `wide`, `full`); `main > footer` is a status line under the window (`[data-fill]`
  pushes the rest to the end). `[data-fill]` before the tools of the window head takes the free room of the first
  line.
- **Workspace form tokens** on `.workspace`: `--workspace-item-text`, `--workspace-caps-text`,
  `--workspace-section-head-text/-bg/-radius/-padding`, `--workspace-doc-text`, `--workspace-doc-heading`,
  `--workspace-doc-slim/-wide`. Their defaults are today's look, so no other pack changes.
- **Tests:** `tests/test_axes.py` part D holds layout packs to their limits (only tokens outside a layer; rules in
  `@layer components`, starting at a block named in `@c22-layout`, C22 classes only; every block token a pack sets
  has a default, every default has a reader); the axis rules apply to layout packs. `tests/test_visual.py` compares
  sections a layout pack reshapes in that pack as well (`PACK_ABSCHNITTE`, references `…@underdoc.png`)
  and reads the decisive values (band, capitals, entries, document size, radius) in `underdoc` and in vega, because
  the image comparison does not see a faint tint or half a pixel of text.

### Changed

- **`.editor [data-used]` without a value** is framed by `::before` instead of a border with padding: the frame
  stands 6px beside the text and on the edges of the line, so the element keeps its height (as its line form does).
- **Pack `underdoc`: menus of the workspace at the mockup's size** (13px rows, 11.5px descriptions) — for `.command`
  and popover menus inside `.workspace`; a menu outside keeps the plain look (where to hang them: `docs/theming.md`).
- The column headings' rules of `.workspace-nav` no longer reach the header of an `.item` inside a column.
- **Pack `underdoc`: the avatar of an entry** (`.workspace-item > .avatar[data-size=sm]`) at the mockup's 20px with 9px
  initials.

### Fixed

- **Typeset flow through a wrapper with several elements**: `[data-block]` may hold several elements (a block that
  renders a heading and paragraphs) with its handle first and a comment bubble (`[data-comment]`) last; every element
  stands where it stands bare. **The same flow inside an embedding** (`figure.editor-embed`, content straight in the
  figure): paragraphs, headings, lists and tables of the embedded part stand as in a page (found by UnderDoc).
- **Pack `underdoc`: the comment bubble** stands 30px out, inside the window's 30px room at the end, so a document at
  full width no longer scrolls sideways.
- **The handle's menu** wraps as a menu, also where the handle stands in an editor's pre-wrap text.
- **Read/edit toggle in the head of a window** (`.btn[data-mode]`): it has a size of its own (`--workspace-mode-size`,
  56px; the pack `underdoc` 60px) and stands beside path and title, aligned to the top. Before, it spanned three rows
  and took their height as its width, so a tool row that wrapped ran over the title (found by UnderDoc).
- **Typeset flow through block wrappers**: a document whose blocks each sit in `[data-block]` (an editor's wrapper with
  the handle) now reads exactly like the same blocks bare — paragraph gap, more room before a heading, less after it.
  The wrapper takes no gap itself; the element in it does, in its own size. Headings in a wrapper get the document's
  heading font in the workspace too (found by UnderDoc, which kept its old class `doc` for that).
- **Handles of blocks were cut off** where the document fills the window (narrow, and always on the phone): a window
  whose document has blocks with a handle at their start keeps 36px room there (16px on the phone before).
- **An icon in the head of a column or an open collection** (`.workspace-nav header > a > svg`, a lock on a private
  collection) had no size and showed at 24px; now 13px like a label's.
- **A window without a tab row** takes that row as well (`.workspace` or `.workspace-window` without
  `.workspace-tabs`), instead of leaving an empty band above it.

- **Workspace:** the tools of the window head wrap in a narrow window instead of running out of it (they were cut
  off at the edge on a phone).

### Deprecated

- **`app-workspace.css` and the block "App-Arbeitsbereich"** (`.c22-app-workspace`): an own look in own classes. Its
  successor is `.workspace` with the pack `underdoc`; the replacement list for UnderDoc is in backlog T-19. It stays
  unchanged until UnderDoc has switched, then T-20 archives it.

### Removed

- **Breaking: `app-workspace.css` and the block "App-Arbeitsbereich"** (`.c22-app-workspace`, T-20): no pack loads
  them any more; an app that still emits the old classes (`.brandrow`, `.strip`, `.nav2`, `.nav3`, `.dtab`, `.tools`,
  `.doc` …) loses its look. Move to `.workspace` with the pack `underdoc` (replacement list in backlog T-19). Both
  files are kept in `archive/`. `app-workspace-drag.js` stays under its name and drags the entries of
  `.workspace-tree`; its gallery demo runs on that list only.
- **Rule 14** no longer checks that an app building block keeps its selectors under its root class; it now fails on
  any `app-*.css` in `c22/static/css` and on any `c22-app-…` in the sources (ADR-2: an own look is a pack). The
  browser checks of the old block are gone; the spreadsheet and number-cell checks run on the example in
  `workspace-more.html`.

## [0.3.0] - 2026-11-21

### Changed — Highlights of this release

- Large expansion of the component library, pattern book and gallery since 0.2.0.
- Theming axes are driven through tokens only (see `docs/theming.md`).
- Spreadsheet grid and the app workspace shell; the sticky today row and column in sheets.
- Hardened CI: shared test kit via `repokit`, Pages deployment checked after merge, auto-merging dependency updates.
- The release below keeps the full change log as it was collected under Unreleased.

### Added

- **Spreadsheet (Tabellenraster):** `.table[data-variant="grid"][data-sticky="sheet"]` extends the sticky sheet: the head row
  holds column letters, `th[scope="row"]` the row numbers (small, muted, centred, both sticky). Selection by attribute,
  never by colour alone: `td[aria-selected="true"]` is tinted and framed, the active cell `td[data-active]` framed thicker,
  the letter and number of a selected column or row (`th[aria-selected="true"]`) bold with a bar. A `.table-container`
  holding a sticky table now scrolls both ways inside a bounded height (`--table-max-height`, 24rem; a `max-h-*` utility
  overrides). Shown in `table.html` and, with the sheets as `.tabs`, in the app workspace block (UnderDoc ADR-31).
- **Today as a column:** `th[aria-current="date"]` in the head and `td[aria-current="date"]` down the column tint the
  column like the row, the head bold with a bar below it. Shown in the "Stundenblatt" block's week grid.
- **Docs:** README and CLAUDE.md name the trap of `[data-confirm]`: `c22.js` takes every such element over by itself, so an
  app that vendors it and has its own handler on one asks twice or never runs it; texts, variant and
  `window.C22.confirm` are listed. No off switch (the attribute is the switch).

### Fixed

- **App workspace:** C22 components and utilities used inside `.c22-app-workspace` were overridden by the root's unlayered
  element defaults: `td{text-align:left}` beat `.text-right`/`.text-center`/`td[data-type="number"]`, and the button reset
  took the padding and frame of `.tabs` (`[role=tab]`), `.btn` and the active row of a `.command`. The element defaults
  (button, input, select, focus ring, table cells) now sit in `@layer base`; the app's own class rules stay unlayered.
  The unused mockup rule `.c22-app-workspace .tabs` that collided with C22's `.tabs` is gone. Visible change for the app:
  `.command` menus inside the root now show C22's row padding and the highlighted active row.
- **Sheet that scrolls:** today's row (`tr[aria-current="date"]`) is tinted in its sticky first cell too; the cell's own
  opaque background was the more specific rule and left it white beside the bar. The tint is opaque, so nothing shines
  through when it scrolls. The running week (`aria-current="true"` on a group row) is checked in the same test.
- **Browser suite:** `test_visual.py` no longer raises a `SyntaxWarning` for `\p` (the page script is a raw string).
- `scripts/build-gallery.sh` no longer reports "10 Pack-CSS gebaut" when the build failed: it stops first with a clear
  message when `tools/tailwindcss` is missing or not executable, and Tailwind's exit code decides (the word "Error" in
  its output stays a second net, read without a pipe that `pipefail` could break). Before, only that word counted, so a
  missing binary, whose shell message lacks it, passed as success. New suite `tests/test_build_gallery.py` (offline, fake
  binary).
- `scripts/fetch-tailwind.sh` checks the binary against a pinned SHA256 and keeps one copy per version in a cache
  (`TAILWIND_CACHE`, else `$XDG_CACHE_HOME/c22-tailwind`); the CI caches it with `actions/cache`. A 504 from GitHub
  releases no longer turns a push or a pull request red once the binary has been fetched once.
- **App workspace:** at phone width nothing is cut off and everything can be reached, before the app has a phone layout
  of its own. nav2 and nav3 over the window take their width from the whole workspace (`.side` no longer positions
  them; nav3 had no width), a page with handles, pluses or speech bubbles beside its blocks keeps room for them at both
  sides, a label of nav2 at the stage icon with text below ends in dots, and a touch screen (`hover: none`) shows the
  handle, the plus and the speech bubble faintly instead of only on hover.
- **Docs:** CLAUDE.md no longer names `text-[11px]` in example labels as allowed; the axes suite fails on it.
- **App workspace:** the ghost of a drag takes the tokens of the workspace; it hangs on `<body>`, outside the root, so
  its padding fell back to nothing.
- **Panel:** a button group directly in a panel section stays a row; the vendor stacked every group of a section.
- **Package:** the wheel now carries `static/fonts/`, so Inter no longer goes missing behind `url(../fonts/inter.woff2)`.
- **Licence:** `c22/static/fonts/OFL.txt` ships next to Inter, as the SIL Open Font License demands for every copy.
- **Browser suite:** Chrome's profile directory no longer stays behind in the temp folder under load; Chrome's helper
  processes were still writing to it while it was being removed.
- **Website:** the imprint names Inter's licence and links `OFL.txt`, which also brings the file onto the site.
- **Printable block:** a block that is itself a `<details>` opens on paper as well.
- **Typeset:** `.typeset` now spaces the block after an `h1` and treats `.table-container` like a table.
- **Levels table:** a shift click selects the row range instead of selecting text.

### Changed

- **Archive:** the lines on the edge of an entry where a dragged one landed, the floating picture of a dragged entry and
  the box trial of children in nav2, taken out earlier today, now lie in `archive/` instead of being gone.

- **App workspace:** while dragging, entries do not answer the pointer, so nothing lights up under it. Each open collection
  in nav3 begins with a band of its own (`.cheadrow` on `--muted`, more space above), set apart from the one before.
- **App workspace:** the command menu of New keeps a scrollbar, which the vendor's command menu hides.
- **App workspace:** a dragged entry moves through the list as it looks when held: `.dropgap` holds it, framed by a dashed
  line, faint while it waits (`.dropgap.idle`), with a plus when it is copied (`.dropgap.copy`); the floating picture of a
  list entry (`.ghost.lift` and its count) is gone, tabs keep their label. A collection in nav2 can be framed as the place
  of a drop (`.collrow.drop-into`). The line of a collection kept open in nav2 is 3px; the name of an open collection in
  nav3 reads as a heading; the filter of New is a plain line without a box; the tab menu carries icons.
- **App workspace:** in nav2 an entry open for now draws a thin line on the left, one kept open a thick one (4px).
- **App workspace:** in nav2 only an entry kept open (`data-pinned`) draws the line on the left; one open for now keeps
  just its background. This replaces the pin, and the favorite star is gone, as everything in nav2 is sorted by
  dragging. At the step Text the head of nav2 shows only the plus of New, so it is no longer cut off.
- **App workspace:** dragging in nav2 and nav3 opens a gap where the entry would land (`.dropgap`, dashed, so it reads
  without colour) instead of a line on one edge or the other of each entry; the ghost (`.ghost.lift`) carries the look
  and the width of the entry. The lines and frames of the old marks (`.drop-before`, `.drop-after`, `.drop-into` on
  entries of nav2 and nav3, on `#clist` and `.nav2`) are gone; tabs keep theirs.

- **Levels table:** the top line of the first level no longer doubles its width; colour alone marks it.

### Removed

- **Dev extras:** `websockets` and `httpx` are gone, nothing used them. The audit workflow now allows an empty resolution when
  `pyproject.toml` declares no dependencies, and still fails when declared dependencies resolve to nothing.

### Added

- **Form in steps:** `form[data-steps]` shows one `fieldset[data-step]` at a time; "next" checks the open step first,
  Enter goes on instead of sending, `ol.steps` follows (`aria-current="step"`, `data-state="done"`). Without JavaScript
  every step shows with only the submit button. Block "In Schritten anlegen".
- Blocks for UnderDoc's rights (backlog T-18): "Rechte eines Objekts" (owner, inheritance, roles here and from above as
  `.badge-split` origin | role, sharing through a combobox grouped into everyone, groups and people), "Verwaltung in
  einem Panel" (what `setrow`/`chip`/`modrow`/`hint`/`lab` are outside the app workspace, a number with its unit, the
  log as a timeline) and "Öffentliche Seite hinter einem Link".
- **App workspace:** `.cm-ud-plain`, a wavy line under a value the editor asks about (UnderDoc #109).
- **Sheet that scrolls:** `.table[data-sticky]` keeps the head on top and the first cell of every row at the start
  side; a group row (`tr[data-group-row]`, e.g. a week) sticks right below the head, its offset `--table-head-height`
  kept by `c22.js` while the head changes (CSSOM, allowed by a strict CSP). Today's row is `tr[aria-current="date"]`.
- **Field that is the cell:** `td[data-field] > .input` without a frame of its own, the focus a ring inside the cell;
  a line below it in `small` (what is open, who sees it); `data-type="number"` puts both at the end.
- **Chip line:** `.chip-input` shows a field's value as chips (`[data-chips]`) until it is typed into.
- **Popover without JavaScript:** `details.popover` with `summary.btn`; `c22.js` closes it by a click outside or Escape
  and gives the focus back.
- **Mark per entity:** `.badge[data-mark="1"…"5"]`, a dot in a chart colour before the text.
- Block "Stundenblatt" (data entry): table, journal and grid of a sheet of hours, built from the above. It also brings
  `md:hidden`, `md:flex`, `z-20`, `top-10`, `border-l`, `grid-cols-7`, `table-fixed` and
  `group-focus-within:opacity-0` into the packs. Backlog T-17 (EightPerDay M-6).

- **App workspace, UnderDoc's collected wishes (2026-11-19, part 2 of T-15):** the rules UnderDoc kept "until C22 has
  them" — the dialog for deleting what is used elsewhere (`.wayspop`, `.wayitem`, `.wayrow`, `.waysame`), a part in
  running text (`[data-embed-part]`), its boundary while reading (`.partedge`, `.partlabel`) and in the editor
  (`.cm-ud-part`, `.cm-ud-partlabel`), the note where something embedded was removed (`.embed.broken[data-removed]` and
  the inline badge, with chips) and the name field in the bar's group for marked text (`.btool .bgroup input`). Also: a
  module row only to show (`div.modrow` does not light up), a chip as a link (`a.chip`), a small form in a panel
  (`.spanel form`), a date field in a panel, a file's preview in a frame (`figure.preview`), actions in the last cell of
  a table (`.tw td > .l`), and an upload bar (`progress.progress`) in a folder's list. Three new gallery examples.

- **Collected wishes of EightPerDay and UnderDoc (2026-11-19):**
  - **Timeline** (`ol.timeline`, new component): a log of who did what and when, a dot and a line per entry, the state
    as a badge in words with an icon; `data-size="sm"` denser.
  - **Month sheet** (`table.month-sheet`, block *Data entry*): seven columns, each day its number and a short code or a
    value; a cell can hold a checkbox to pick the day (the cell is its label; picked days tinted and framed);
    `data-weekend`, `data-outside`, `aria-current="date"`. Months as cards in `sm:grid-cols-2 lg:grid-cols-3`.
  - **Year grid** (`table.year-grid`, block): 12 × 31 short-code cells, days a month lacks hatched.
  - **Weekly report** (block): a page as `.print-sheet` with `print:hidden` buttons; on paper the sheet takes the full
    width, rows do not break across pages and the table head repeats.
  - **Rejecting with a reason** (block): `details > summary.btn` opens the reason field; the summary loses its marker
    and the accordion chevron.
  - **Compact field:** `.input` with `data-size="sm"`, as low as the small native select, for a value typed into a table row.
  - **Native progress bar:** `progress.progress` takes its value from `value`/`max` (no inline style, strict CSP), status
    colours via `data-variant`. Shown as usage "used / limit".
  - **Drop zone:** `[data-dropzone]` lights up while files are dragged over it (c22.js sets `data-over`).
  - **Tab bar** makes its own room: the element that holds it gets padding below wherever the bar shows; a page no
    longer needs its own `pb-20`.
  - Examples: states in words (badge), a column hidden on phones (`hidden sm:table-cell`), a file list, versions with
    actions, a sign-in log with a status column (table), a one-time link with copy button and hint (input group), the
    sign-in card of a tenant (login block). Collapsible notes that every `details` animates its content.

- **Tab Bar** (`nav.tab-bar`): a phone's navigation along the bottom edge, fixed above the home indicator (safe area),
  entries sharing the width, icon above label, the open one filled, bold and lined on top; gone from md (48rem) on,
  `data-always` keeps it. **QR code** (`img.qr-code`, square, unsmoothed, on a light ground in both themes, token
  `--qr-code-background`) and **a key to type off** (`code.secret-key`, wraps anywhere, wide tracking), shown as setting
  up an authenticator app in Input OTP. **Code block** `data-wrap` breaks long lines instead of scrolling sideways.
  **Collapsible card** `details.card`, its summary the head with a turning chevron. New block category **Data entry**:
  a day row (weekday, date, chips, value, balance with sign), a row of three figures and a duration field (`7:30`,
  `7,5`, `7h30m`). Asked for by EightPerDay (`.epd-tabbar` → `.tab-bar`, `.epd-qr` → `.qr-code`, `.epd-secret` →
  `.secret-key`, `.epd-licenses` → `.code-block[data-wrap]`).
- **App workspace:** the rest of UnderDoc's editor milestone, so the app takes it from C22 again: a block used elsewhere
  framed while the cursor is in it, with where it is used at the end of its first line (`.cm-ud-used`, `-first`, `-last`,
  `.cm-ud-usedlabel`); aligning a block as a row of three icon buttons in the menu of its handle (`.bmenu .seg`, the menu
  stays left-aligned in a centred block); quick notes with the handle and its menu inside the card at the top right
  (`.keep .kard`); a group of tools in the bar that comes and goes, such as the table tools (`.btool .bgroup`, hidden
  with `hidden`), and the page editor's bar breaking into a second row when it is narrow instead of scrolling sideways;
  templates in New with their description, as a second line in the command menu (`[role=menuitem] > span > small`) and
  as cards in the menu New (`.newtypes.tplcards`); a `.seg` button that may not be used set back (`:disabled`). Gallery
  examples for all of it, and the windows of the editor examples marked `focus`, so a phone shows them.
- **App workspace:** the look of UnderDoc's page editor (CodeMirror): the bar as a row of the window between head and
  content (`.win > .btool.edbar`; the sticky bar inside the editor is archived), a block dragged by its handle
  (`.bhandle[data-drag]`, `body.ud-bdrag`), the menu of a handle as compact as the right-click menus (`.bmenu`), a held long block
  showing only its first lines in its gap (`.doc .dropgap.held`), the handle on the marker line of a block, the question in place before a used block goes
  (`.cm-ud-ask`), the box of an embedding (`.cm-ud-embed`) and the slash menu in the editor's tooltip.
- **App workspace:** editing as Docmost shows it (the idea only): `.btool`, a bar floating above the block being written
  (kind as `select.btype`, formatting, block actions, `.bsep`), `.bplus` at the left of a block, `.bslash` the list of kinds
  below an empty block, and `.dstatus`, a square icon button for reading or editing at the left of the head, as tall as path and title (`.tools > .dstatus`); `data-bar="open"` shows the bar
  without focus. The bar below each block (`.bbar`) is archived. In reading, `.bhandle` at the left of each block (`.doc [data-b]`) opens `.bmenu`
  (copy address, edit, comment, `.bused`). Comments: `.cmtrow.reply` indented, `.cmtrow.done` set back, `.addtag.reply`.
- **App workspace:** a block embedded from another page in a document (`.doc .embed` with `.embedbody` and a
  `figcaption` link back; `.embed.broken` says why something cannot be shown).
- **App workspace:** `c22/static/js/app-workspace-drag.js`, dragging entries of nav2 and nav3 as approved in UnderDoc: the
  entry is carried through the list as it looks when held, up and down between entries, onto one after waiting a moment
  on its middle, deeper at once to the right; the lists are measured once without it, so nothing slides away from under
  the pointer; Escape gives up. The app decides what may go where and what a drop does (`C22AppWorkspaceDrag.attach`).
  The gallery has an example to try it, and the browser suite drags it.
- **App workspace:** a collection that lies inside another can be shown in nav2 as well; the entry only points at it
  (`.collrow[data-alias]`, its name slanted). This replaces the trial of children in a box (`.collgroup`, `.collkids`,
  `.collrow.nest`), which is gone. A right click menu (`.ctxpop`) scrolls when it is longer than the window.
- **App workspace:** selected entries in nav2 and nav3 (`[aria-selected="true"]` on `.row`, `.collrow`, `.navitem`), tinted
  and framed; an entry a drag lands onto (`.drop-into` on `.row` and `.cheadrow`), with the ghost faint (`.ghost.lift.over`)
  and the gap keeping its place unseen (`.dropgap.idle`); a count on the ghost of several entries (`.ghost.lift .count`);
  and `.win.zone-open`, a window entries open in when dropped on it.
- **App workspace:** New as the command menu of C22 inside a menu of the workspace (`.cmdpop` with `.command`), so typing
  filters it; a name written in place in nav2 or nav3 (`.collrow.ren`, `.renin`).
- **App workspace:** lines and spaces between entries of nav2 and nav3 (`.deco` with `data-deco="line"` or `"space"`),
  dragged like an entry; and a line between the entries of nav2 that shows where a dragged one lands.
- **App workspace:** editing a page block by block, `.bedit` (a plain Markdown field) with `.bbar` below it (add a
  block after it, delete it, its ID); the mockup left editing for later. Shown as a third example in the gallery.
- **App workspace:** new building block `.c22-app-workspace` (`c22/static/css/app-workspace.css`, gallery
  `blocks/navigation/app-workspace.html`): the workspace of an approved clickable mockup, taken over whole for the app that
  renders that markup (UnderDoc). Every rule sits under the one root class, inside it the class names are the ones the app's
  script emits, so its markup runs unchanged and nothing matches on a page without the root. Every length reads an axis
  through `--app-workspace-space`, `-text` and `-radius` (1px at the default density, type scale and radius), so at vega it
  is the mockup to the pixel; starting column widths `--app-workspace-nav1` … `-nav3`, fixed colours and shadows are tokens
  on the root. Light and dark from the C22 roles, print shows the active document only. Loaded with every pack.
- **Conventions, rule 14:** every selector in `c22/static/css/app-*.css` names its root class `.c22-app-<name>`; the axis
  suite scans those files like `components.css`.
- **App frame:** `data-head="bar"` makes the head one row over rail and content, its groups lined up from the start with space
  between them; the axis grid rules of the head apply only without it. Third example in `blocks/navigation/app-frame.html`.
- **Filter menus:** `.filter-menus`, one row of filter buttons (sign or icon, count, text): links switch a filter, a
  `.dropdown-menu` lists a group as menu (`data-an` = on, `data-teil` = partly on, dashed, so state is not colour alone),
  `span[role=separator]` splits button groups. The split button `.filter-split` lets the link take the whole group while
  the arrow opens its menu at the start of the whole button; instead of the arrow a plain button may sit beside (e.g. clear).
  Examples in `components/filter-bar.html`.
- **Levels table:** a link with `data-follow` opens on a click (explorer tables otherwise select on a click); the content of a
  merged cell (`td[data-merged] > div`) sticks under the table head while its rows scroll by (`--levels-sticky-top`). Example
  in `blocks/tables/merge-table.html`.
- **Archive:** `archive/` keeps removed built work (head rows, head over the rail, centred head bar, breadcrumb menu step,
  panel tools, bold open target) with a header each; never built or shipped. Rule in `CLAUDE.md`.
- **Workspace:** new block `.workspace` (`blocks/navigation/workspace.html`), one grid with a top row (`.workspace-top`:
  brand, search, New) over three columns and a tab row (`.workspace-tabs`) beside it. Columns are `.workspace-nav` with
  `data-level` 1-3; nav1 and nav2 snap to `data-step` 0-3 (icon, icon with text below, text, icon with text beside), nav3
  is free, the right edge `[data-grip]` drags with the pointer and the arrow keys. Sizes are custom properties on
  `.workspace` (`--workspace-row`, `--workspace-step-0` … `-3`, `--workspace-nav3`, `-min`, `-max`), so each app sets its own
  in its stylesheet and no other app changes. Also: `.workspace-item` (current = `aria-current`, built later =
  `aria-disabled="true"`, kept open = `data-pinned` with a `[data-pin]` icon), column headings with a New button, the list
  `.workspace-tree` (arrow or double click toggles, the name opens), tabs `.workspace-tab` with the general tab
  `data-general` and its stack `data-stack`, the head of the window (`main > header`: breadcrumb, tags, `[role=toolbar]`,
  title and description), the drawer `aside[data-drawer]` with `[data-drawer-toggle]`, `.comment-anchor` with a
  `[data-comment]` bubble and `data-count`. Below md nav2 and nav3 open over the window (`data-nav-open`); a second click on
  the current view hides them (`data-nav-hidden`). No `onclick`, no style attribute: `c22.js` delegates, and
  `workspace-boot.js` (in `<head>`, without defer) puts the widths stored under `data-workspace-store` back before the first
  paint. `c22:workspace-columns` reports each change, `window.C22.workspace` has `init`, `state` and `restore`.
- **Application frame:** `data-head` puts a head (`.app-frame-head`) over rail and panel: brand and the title of what the
  panel shows, a search below, both as wide as the two columns. The panel is not collapsible there. Below md the head is the
  top bar, `[data-frame-menu]` opens rail and panel side by side as a drawer, and there is no bottom tab bar. The frame
  without a head is unchanged.
- **Table:** `data-wrap` on `.table` or on single cells lets text wrap instead of scrolling sideways.
- **Flow diagram:** new component `ol.flow`, a chain of cards with arrows, branches side by side that meet again, states
  (`data-state`), nodes reachable by keyboard (`[data-flow-open]`), horizontal variant.
- **Text preview:** new component `.text-clamp`, cuts a block to n lines and fades it out; the button only appears when
  something is hidden. Without JS nothing is cut off, in print everything shows.
- **Printable block:** new component `[data-printable]` with `[data-print]` prints one block, black on white, from dark
  mode as well; `.print-sheet` shows the same paper look in the page.
- **Bar and line charts:** `height` (px) or `aspect` draw one unit per CSS pixel: the text keeps its size at any width, labels
  thin out instead of colliding. `selectable: true` makes categories buttons and sends `c22:chart-select`.
- **Sidebar:** `data-sidebar-width` (`sm`, `md`, `lg`) replaces the inline `--sidebar-width`, and `data-panel-toggle="#id"`
  replaces `onclick` in the examples. Both work under a strict CSP.
- **Browser suite:** `tests/test_visual.py` compares every gallery section per view to a reference image (threshold, not
  equality; `--renew` is the deliberate step), checks every request against the own origin, reads the favicon from
  the raw response, and uses what a still picture cannot show: table of contents, carousel, calendar, chart, printing.

### Added — pack `ankaa` and the building blocks of a calm work tool

- **Pack `ankaa`:** a pure token override over the vega form. Warm grey surfaces, fine lines, one orange accent, small
  radius, flat elevation; light and dark measured against WCAG AA.
- **Levels in a panel list:** `ul[data-variant="levels"]` with `li[data-level="0..3"]`: inset, weight and a leading line per level.
- **Rail as tabs:** `nav[data-tabs="fill"]` lets the tabs share the width below `md`.
- **Filter bar:** a link in the group title selects the group and stays a title.
- **Application frame:** `.app-frame` with `.sidebar[data-variant="rail"]` (60 px, text under the icon, active bar, account
  menu opening to the right) and `.sidebar[data-variant="panel"]` (260 px, collapsible, optional memory through
  `data-panel-persist`). Below `md` the rail becomes a bottom tab bar and the panel a sheet. Toggle: `[data-panel-toggle]`.
- **Filter bar:** new component `.filter-bar`, groups of filters with sign, count and text below, pressed state, single
  choice per group with `data-single`, link variant for server filters, event `c22:filter`.
- **Table with levels:** `.table[data-variant="levels"]` with merged cells (`td[data-merged]`), separator lines by level in
  four strengths (`tr[data-level]`, tokens `--table-level-1…4`), row selection by click with strong background plus bar
  (`data-selectable`, tokens `--selection`, `--selection-foreground`), fixed columns, ellipsis, event `c22:selection`.
- **Path as title:** `.breadcrumb[data-variant="title"]`, the last step is the `<h1>`.
- **Alerts:** variants `info` and `success`, closable through a direct `.btn-close` child, `[data-countdown]` for a
  countdown, `.alert-stack` (with `data-variant="line"` for the page head).
- **Confirmation as behaviour:** `[data-confirm]` and `form[data-confirm]` open a `<dialog class="alert-dialog">` instead of
  `confirm()`, with title, text, labels and a destructive variant.
- **Floating button:** `.btn[data-fab]` with a counter badge.
- `C22.confirm(message, onConfirm, options)` opens the same dialog from code, for example for htmx's `hx-confirm`.
- Token `--tab-marker` for the active tab in `tabs` `data-variant="line"`; `ankaa` puts its accent there.

### Fixed — details found while adopting pack `ankaa`

- Rail and panel: the vendor's group padding made the rail items 40 px wide and cut off longer labels.
- `.alert[data-variant="destructive"]` is tinted like the other status variants, so a stack reads as one.
- Rail: a popover opening to the right no longer overlaps the rail.
- Panel below `md`: the sheet no longer flashes open before Basecoat has initialised it.

### Changed — Python 3.13–3.15 (Testkit 0.37.0)

- Die Matrix fährt 3.13/3.14/3.15, `requires-python` ist `>=3.13` (die letzten drei stable Python-Reihen; 3.15.0 erschien am 2026-10-09).

### Changed — Testkit 0.36.3: Text-Schnellweg, Textprüfung, Pins der Auto-Merge-Vorlage

- Ändert ein Stand nur Text von der Erlaubnisliste des Kits (`*.md` in der Wurzel, `docs/`, `backlog/`,
  `changelog.d/`), fährt `scripts/check.sh` nur `tests/test_repo.py` (Hygiene, Links, Anker, Frontmatter) statt der
  vollen Suite; die Pflicht-Checks laufen weiter und melden grün. Entscheidung: `scripts/_nur_text.sh`, im Zweifel
  volle Suite.
- Neue Prüfung auf tote Links und Anker sowie kaputtes Frontmatter in Markdown.
- Dependabot hebt `actions/create-github-app-token` hier nicht mehr (`ignore`): Den Pin besitzt die Vorlage, er
  kommt mit `repokit sync`. Vorher wurde jeder solche PR nie grün.
- Audit-Werkzeuge: certifi 2026.10.19 und uv 0.13.4 (PYSEC-2026-4320/-4321). Die Dependabot-PRs hoben je nur eines
  der beiden, der Pflicht-Check `audit` blieb auf jedem rot.

### Changed — Auto-Merge mit GitHub App (Kit 0.33.0)

- Veraltete Dependabot-Zweige (Branch-Schutz „aktuell“) zieht der Auto-Merge per App-Token und Rebase nach;
  gemergt wird mit dem App-Token, der Push startet die Workflows des Standardzweigs selbst. Ohne App unverändert.

### Changed — Pages-Actions mergen selbst, Abnahme nach dem Merge (Kit 0.32.0)

- `actions/configure-pages`, `upload-pages-artifact` und `deploy-pages` laufen nur auf main; für
  `deploy-pages` gibt es keine öffentliche Probe. Ihre Updates mergen jetzt selbst (`NACH_MERGE_ABGENOMMEN`),
  der Nachlauf von `pages.yml` nimmt sie ab. Scheitert er, bleibt die alte Seite online, und der rote Lauf
  wird gemeldet.

### Changed — Dependabot-Auto-Merge aus der repokit-Vorlage (Kit 0.30.1)

- Updates mergen selbst, sobald die Pflicht-Checks grün sind — **auch Majors** (PO 2026-10-11).
  Von Hand bleiben nur fremde Commits, ein Ökosystem ohne Abnahme, eine Action, die auf dem PR
  nicht läuft, und ein roter Pflicht-Workflow; dann steht ein Kommentar am PR.
- Gemergt wird erst, wenn jeder Pflicht-Workflow für genau diesen Kopf gelaufen und grün ist.
- Der Workflow kommt aus einer Vorlage; `tests/_kit/manifest.py` prüft ihn mit.
- `tests/test_repo.py` ruft jetzt auch die Favicon-Prüfung aus Kit 0.28.

### Changed — Auto-Merge wartet auch auf `audit`

- `dependabot-auto-merge.yml`: ausgelöst nach `CI` **und** `audit`. `audit` ist Pflicht-Check;
  endete es nach der CI, prallte der einzige Merge-Anlauf am fehlenden Check ab, und ein
  Werkzeug-Update unter `/.github/audit` blieb liegen. Jetzt mergt der Lauf, der zuletzt endet;
  nur der CI-Lauf kommentiert. Schreibrechte nur am Job (oben `permissions: {}`), Nachlauf mit
  `audit.yml`, begründete zizmor-Ausnahme `dangerous-triggers`. Gleiche Fassung wie DashMyBoard,
  paperlaiss und FlyingCerts.

### Added — Schwachstellen-Tor (`audit.yml`)

Bis jetzt prüfte kein Lauf, ob eine Abhängigkeit eine bekannte Lücke hat: Dependabot meldet
repo-weit, aber eine Meldung ist kein Tor. Der neue Workflow `audit` löst die Abhängigkeiten
(`dev`-Extra) einmal in der neuesten und einmal in der niedrigsten erlaubten Fassung auf und
prüft beides mit `pip-audit --strict`; nächtlich zusätzlich, weil Advisories ohne Codeänderung
erscheinen. Das Prüfwerkzeug selbst liegt gepinnt samt Hashes unter `.github/audit/`
(`pip-audit`, `uv`) und wird von Dependabot mitgepflegt. Ein Lauf, der nichts auflöst, ist rot.
Vorlage: das Tor von TinySesam, hier auf ein Repo ohne Laufzeit-Abhängigkeiten zugeschnitten.

### Changed — Tests

- Geteilte Testbasis auf repokit 0.27.1. `tests/test_repo.py` ruft die neue Prüfung
  `pruefe_parallel_worker`: Die Worker-Zahl paralleler Testläufe kommt aus `CI_KERNE`, nie aus
  einer Erkennung der Kerne (`nproc`, `cpu_count`, `-n auto`).

### Security — `persist-credentials: false` an jedem `actions/checkout`

Ohne den Schalter legt `checkout` das Token so ab, dass **jeder spätere Schritt desselben
Jobs** es lesen kann. Das zählt dort, wo nach dem Checkout fremder Code läuft: `pip install -e`
in der CI, der Tailwind-Download im Website-Bau. Seit `checkout@v6` liegt das Token in
`$RUNNER_TEMP` statt in `.git/config` — kleiner als die oft zitierte `.git/config`-Begründung,
aber nicht weg.

Die Ebene gehört dazu: das ist **eigene Härtung, kein belegter Standard** — GitHub empfiehlt es
nirgends ausdrücklich. Ausnahmen bräuchte nur ein Job, der selbst pusht; keiner in diesem Repo
tut das (`release.yml` legt das Release über `gh` mit `GH_TOKEN` an, `pages.yml` veröffentlicht
per OIDC). Eine neue Prüfung hält das fest, statt es der Aufmerksamkeit zu überlassen.

### Added — drei Hygiene-Prüfungen aus der geteilten Testbasis (Kit 0.14.0)

- **Ist die Dateiliste überhaupt vollständig?** Eine leere oder lückenhafte Liste macht jede
  folgende Prüfung grün, ohne dass sie etwas gesehen hätte. Der gemessene Fall war nicht „leer":
  über `git archive` fehlte das ganze `.github/` (per `export-ignore`) — also genau die Workflows,
  die weiter unten geprüft werden. Die Prüfung zählt jetzt gegen `git ls-tree` und nennt die
  fehlenden Pfade.
- **Fremde Hostnamen ohne `https://` davor.** Die bestehende Adress-Prüfung sucht nur URLs **mit**
  Schema, das Muster für private Infrastruktur verlangt **drei** Namensteile — eine blanke
  Second-Level-Domain fällt durch beide. In einem anderen öffentlichen Repo fiel so ein realer
  Firmenname durch. Der Grundstock der bereits vorhandenen Adressen wurde **von Hand
  durchgesehen**; ab jetzt wird jede neue blanke Adresse rot.
- **`persist-credentials`** — siehe oben.

### Fixed — ungültige Escape-Sequenz in `gallery/generator.py`

Zeile 440 schrieb das JavaScript-Muster `/\s+/g` als `\s` statt `\\s`, Zeile 387 dieselbe
Konstruktion korrekt. Python fängt ein unbekanntes Escape heute noch ab, das erzeugte JavaScript
war also identisch — aber es warnt bei jedem Import (`SyntaxWarning: invalid escape sequence`)
und soll laut PEP eines Tages ein `SyntaxError` werden. Aufgefallen ist es erst, als die neue
Adress-Prüfung anfing, die Python-Dateien des Repos zu parsen.

### Changed — Python 3.12 is the new floor (matrix 3.12 / 3.13 / 3.14)

`requires-python` moves from `>=3.10` to `>=3.12`, and CI runs **3.12, 3.13, 3.14** instead
of 3.10 / 3.12 / 3.13.

The rule behind it is not a number but a window: **the last three stable minors**. Python 3.10
reaches end of life on 2026-10-31, and a version nobody tests any more is a promise without
cover. The upper bound stays at 3.14 on purpose — 3.15 arrives on 2026-10-01 but only enters
the gate once it has actually been run, not on the day it ships.

The matrix is now kept in **one** place (`repokit`, `tests/_kit/python_matrix.json`); the CI
image `ci-python-web` carries the same three interpreters.

### Fixed — Charts: Nachlese aus der Abnahme

- **Beschriftung im Segment war unlesbar.** Der erste Entwurf färbte sie mit
  `fill="var(--background)"` mitten auf der Serienfarbe — gemessen **1,80:1** (hell auf
  `--chart-1`) und **2,27:1** (dunkel auf `--chart-5`), also unter jeder Schwelle, selbst der für
  Großtext. Eine feste Füllfarbe kann dort nicht funktionieren: `--chart-1…5` laufen über die halbe
  Helligkeitsskala. Statt zu raten, welche Farbe „meistens" trägt, nimmt der Text jetzt die normale
  Textfarbe und bekommt eine **Kontur in der Grundfläche** (`paint-order: stroke`) — dieselbe
  Technik, mit der Karten ihre Ortsnamen über beliebigen Untergrund setzen. Nachgemessen im DOM:
  `fill oklch(0.985)` / `stroke oklch(0.145)` im Dunkelmodus.
- **`barLabels` wurde bei `sweep < 360` abgeschnitten.** Der Kasten rechnete nur über
  `[start, start+sweep]`, die Namen sitzen aber **vor** dem Balkenanfang — bei
  `start:-90, sweep:180` lagen alle Label-Kästen außerhalb der viewBox. `chRundBox` kennt jetzt
  einen **Vorlauf**, den die Beschriftung selbst meldet.
- **`barLabels` + `stack` tat still nichts** — im Stapel liegen alle Werte auf einem Band, ein Name
  hätte keinen eigenen Bogen davor. Das ist jetzt als **Grenze benannt** (Optionsliste und
  Kopfkommentar), nicht mehr eine Option, die schweigend nichts tut.

### Added — Anmeldung/Registrierung als VOLLBILD-Blocks (`login-vollbild`, `signup-vollbild`)

Vorbild `ui.shadcn.com/blocks/login` und `…/signup` (je fünf Ausführungen). Bisher zeigte die
Kategorie „Login & Signup" nur die Karte im Ausschnitt — das Seitengerüst drumherum fehlte, also
genau das, was eine App tatsächlich baut. Die bestehenden Einträge bleiben unberührt; zwei neue
Dateien ergänzen die Vollbild-Muster (9 Ausführungen):

- **Geteilter Bildschirm** — Formular mit Marken-Zeichen oben, Bildspalte über die ganze Höhe
  (`grid lg:grid-cols-2`, Bild `absolute inset-0 object-cover`, im Dark gedimmt und entfärbt).
- **Geteilter Bildschirm mit Marken-Fläche statt Bild** — Zitat auf `bg-primary`, Spalten
  getauscht: die „Farbfläche"-Ausführung kommt ohne Foto aus und bleibt reine Token-Arbeit.
- **Zentrierte Karte auf ganzer Höhe** — gedämpfter Grund, Marke über der Karte, Rechtstext
  darunter; Sozial-Wege oben, Trenner, dann E-Mail/Passwort.
- **Karte mit Bildhälfte** — Formular und Bild in EINER Karte (`overflow-hidden p-0` +
  `grid md:grid-cols-2`), Sozial-Wege als Icon-Reihe (`grid-cols-3`, Beschriftung `sr-only`).
- **Schmale Spalte ohne Karte** — Marken-Glyph, nur E-Mail, zwei Anmeldewege nebeneinander.
- Registrierungs-Seite dazu mit ihren Eigenheiten: `autocomplete="name|email|new-password"`,
  Hilfetext am Feld, **Passwort + Bestätigung als zwei Spalten in EINEM `.field`** (der Hinweis
  gilt für beide) und die AGB-Zustimmung als Checkbox-Feld.
- **Galerie-Rahmen statt `min-h-svh`:** jedes Beispiel steckt in einem Ersatz-Viewport
  (`h-<N> overflow-hidden rounded-lg border`) — dasselbe Mittel wie bei `full-page/admin-page`.
  Der Dateikopf sagt, was im Projekt zu tauschen ist (`min-h-svh` statt `h-full`), damit die
  Rahmen-Krücke nicht mitkopiert wird.
- Die Sozial-Knöpfe des Vorbilds (Apple/Google/Meta) sind hier auf drei Wege eingekürzt: GitHub,
  Anmeldelink per E-Mail, Single-Sign-on. Der **GitHub-Mark ist ein Markenlogo** und trägt
  `data-icon-brand="github"`; Marken stehen ausserhalb der Icon-Library-Achse und werden nicht
  ersetzt (`docs/icons.md`), Anmeldelink und SSO sind Lucide-Icons. *Berichtigung:* die erste
  Fassung dieses Eintrags behauptete „Lucide-Wege ohne Fremdmarken" — das war falsch, der Pfad
  war der offizielle GitHub-Mark, ausgezeichnet als `data-icon-lu="github"`. Regel 11 der
  Konventions-Suite schlägt darauf inzwischen an.
- **Marken-Mark wird gefüllt gezeichnet:** `fill="currentColor"`, keine `stroke`-Attribute. Der
  Pfad ist eine Füllform; mit `fill="none" stroke="currentColor"` blieb davon die Outline übrig,
  die bei 16 px wie ein Headset aussieht statt wie der Octocat. Gilt jetzt auch für `badge.html`
  (Shields-Beispiel) — eine Antwort im Repo, festgehalten in `docs/icons.md`.
- **AGB-Haken:** der Satztext steckt in einem `<span>`, nicht blank im `<label>`. `.field > label`
  ist ein Flex-Container mit Abstand — ein Link direkt darin wäre ein eigenes Flex-Item, bekäme
  also den Wortabstand als Lücke („die  AGB") und der Satz könnte nicht mehr umbrechen.
- **Reihenfolge in der Galerie:** die Verzeichnis-Abtastung sortiert jetzt das Grundmuster vor
  seine Ausführungen (`_reihenfolge` in `gallery/build.py`) — rein alphabetisch stand
  „Anmeldung — Vollbild" vor „Anmeldung", weil `-` vor `.` liegt. Gelesen wird aber vom Einfachen
  zum Zusammengesetzten. Der Alternativweg (umbenennen) hätte entweder die öffentlichen
  Sprungmarken der bestehenden Einträge geändert oder die Paare auseinandergerissen; auf alle
  anderen Verzeichnisse wirkt der Schlüssel nicht.

### Fixed — Field-Separator in einer Karte trug den falschen Grund

Das „oder"-Plättchen des `.field-separator` verdeckt die Trennlinie, indem es die Fläche unter sich
nachmalt — Basecoat nimmt dafür fest `--background`. In einer Karte ist die Fläche aber `--card`;
wo die beiden Töne auseinanderliegen (Dark-Modus, Packs mit grauem Canvas und weissen Cards) stand
ein hellerer Balken quer durch die Karte. shadcn flickt das je Aufruf mit einer Utility am
Separator; C22 löst es **einmal** in `components.css` (`.card .field-separator > span`) — betrifft
neben den neuen Vollbild-Blocks auch `login.html` und `field.html` („In einer Karte").

### Added — Component `Brand`: das Marken-Zeichen als Kanon (`.brand` / `.brand-mark`)

Der Logo-Block aus Glyph-Plättchen und Wortmarke steht im Vorbild in jedem Vollbild-Login als
dieselbe Utility-Kette (`bg-primary` + Grösse + Zentrierung + Radius) — fünfmal kopiert wären fünf
Gelegenheiten, das Zeichen auseinanderlaufen zu lassen. Jetzt zwei Regeln in `components.css`;
Farbe kommt aus dem primary-Rollenpaar, der Radius aus der Radius-Achse, das Glyph trägt wie jedes
freistehende Icon seine eigene `size-*`-Klasse.

- **Senkrechte Ausführung am Kanon statt daneben:** `data-orientation="vertical"` (Glyph über der
  Wortmarke, die schmale Spalte ohne Karte). Der Varianten-Vertrag verlangt genau das — Attribut
  an der semantischen Klasse, keine zweite Utility-Kette. Die drei Stellen, die den Kanon im
  selben Zug noch umgingen (`flex items-center gap-2 font-medium` bzw. dieselbe Kette mit
  `flex-col`), benutzen ihn jetzt: ein Kanon, der im eigenen Commit dreimal umgangen wird, ist
  keiner.
- **In der Galerie sichtbar:** eigener Component-Eintrag `Brand` (`c22/components/brand.html`,
  Reiter *Components*) mit den vier Ausführungen — waagerecht mit Plättchen, senkrecht, nur Glyph
  mit `sr-only`-Namen, und ohne Plättchen auf farbiger Fläche (dort wäre es unsichtbar) — plus
  eine Zeile in der Foundation-Tabelle der `CLAUDE.md`. Eine Designfrage, die nur in
  `components.css` steht und nur in Blocks vorkommt, findet niemand wieder.

### Fixed — Generator: Pack-Wechsel im Dunkelmodus, und leere Token-Werte

Zwei Fehler mit einer gemeinsamen Wurzel — der Generator behandelte Farben wie Formwerte.

- **Farben gelten nur in EINEM Erscheinungsbild.** Der Generator setzte alle Achsen als
  Inline-Style am `<html>`; ein Inline-Style schlägt `.dark` immer. Ein Pack-Preset trägt aber die
  **hellen** Farbwerte — im Dunkelmodus kippte die Seite dadurch in eine Mischung, und der
  Rückwechsel auf `vega` half nicht mehr. Jetzt schreibt der Generator ein `<style>`-Element mit
  **zwei Blöcken** (`:root` und `.dark`): Formachsen (Radius, Dichte, Tempo …) sind
  bildunabhängig, Farbachsen landen im Block des gerade sichtbaren Bildes. Pack-Presets lesen
  beide Blöcke der Pack-Datei — dasselbe Format, in dem die Packs im Repo stehen. Dasselbe CSS
  wirkt in der Vorschau **und** ist das Ergebnis: eine Quelle statt zweier Wege.
- **Ein Auswahlfeld schrieb leere Werte zurück.** Beim Nachziehen der Regler setzte der Generator
  `select.value` auf einen Wert, der nicht in den Optionen stand (etwa den Dunkel-Akzent); der
  Browser macht daraus `''`, das gemeldete `change` schrieb den leeren Wert zurück, und aus
  `--primary` wurde `--primary: ;`. Sichtbare Folge: die Sprach-Pille war im Dunkelmodus eine
  **transparente Fläche mit dunklem Text**, `--font-heading` war leer. Jetzt melden nur Schieber
  ihre Änderung (dafür brauchen sie es — die gefüllte Spur), ein Auswahlfeld wird nur gestellt,
  wenn es den Wert kennt, und leere Werte kommen nie in die Ausgabe.
- Wechselt das Erscheinungsbild, ziehen die Regler auf den Stand des nun geltenden Blocks nach —
  sonst behauptet die Leiste einen Wert, der gerade nicht wirkt.
### Added — Charts: alle Typen, und die Typen als Reiter

Vorbild sind die Reiter über `ui.shadcn.com/charts` (Area · Bar · Line · Pie · Radar · Radial ·
Tooltip). Die eigene kleine SVG-Engine (`wireChart` in `c22.js`) kannte davon Fläche, Balken,
Linie, Donut und Radar — es fehlten Torte, Radial und ein Ort für den Tooltip. Bewusst weiter
**ohne Diagramm-Bibliothek**: jedes Element bleibt ein DOM-Knoten, gefärbt allein über
`--chart-1…5` / `--border` / `--muted`.

- **Torte und Donut sind jetzt EIN Renderer** (`chartPie`). Beide sind dieselbe Geometrie — ein
  Band als gestrichelte Kreislinie, Radius = Bandmitte, Strichbreite = Banddicke. Der Unterschied
  ist allein `inner` (Loch als Anteil des Außenradius): `0` reicht bis zum Mittelpunkt und ist die
  volle Torte. Kein zweiter Renderer, kein Ringsektor-Pfad je Segment. Dazu `gap` (Trenner, `0` =
  ohne), `start`/`sweep` (Halbkreis), Beschriftung im Segment (`sliceLabels`) oder außen
  (`nameLabels`), und **mehrere Serien als konzentrische Ringe** (gestapelte Torte).
- **`radial` — Radialbalken** (`chartRadial`): je Kategorie ein konzentrischer Bogen auf einer
  Spur, Bogenlänge = Wert am Maßstab. Ein Radialbalken IST ein Balken, deshalb zählt der Zeiger je
  **Ring**, nicht je Winkel. Mit `track`, `grid` (Polargitter), `round`, `barLabels`,
  `center` (Tacho) und `stack` (alle Werte in EINEM Band, Halbkreis mit Summe).
- **`barLabels` folgt dem Bogen** (`<textPath>` auf einem `<path>` mit ID) und steht **vor** dem
  Balkenanfang auf der Spur. Gerader Text auf gekrümmtem Band hängt halb daneben; und weil alle
  Bänder am gleichen Winkel beginnen, stapelten sich die Namen sonst zu einer senkrechten Säule.
  Entlang des Bogens läuft jeder Name auf seinem eigenen Ring und stößt nie an den Nachbarn. Die
  Laufrichtung des Pfades kippt auf der unteren Hälfte, sonst stünde der Text dort auf dem Kopf.
  Gefärbt über das **Rollen-Paar** `muted`/`muted-foreground`, das in hell und dunkel liest — auf
  dem Balken selbst wäre das unmöglich: `--chart-1…5` laufen über die halbe Helligkeitsskala, keine
  feste Textfarbe deckt beide Enden. Ist kein Platz, bleibt der Name weg (der Tooltip nennt ihn).
- **Gestapelte Radialsegmente rechnen mit eckigen Kappen.** Eine runde Kappe ragt eine halbe
  Bandbreite über jedes Segmentende hinaus — auf EINEM Band überlappen sich dadurch die Nachbarn
  und die Grenzen wandern sichtbar. Das ist keine Voreinstellung, sondern Geometrie: `round` wäre
  dort falsch gerechnet.
- **Der Zeichenkasten runder Charts wird aus `start`/`sweep` gerechnet** — die echte Bounding-Box
  des Winkelbereichs (Extrema an den Rändern und an jedem Vielfachen von 90°, Mittelpunkt immer
  dabei). Vorher war nur „`start` genau 180°" behandelt und nur die Höhe beschnitten; ein Halbkreis
  als `start:-90`/`sweep:180` hing in einem halb leeren Kasten. Die CSS-Breite wird mit dem
  Beschnitt-Faktor multipliziert, damit nur Leerraum wegfällt und der **Maßstab** gleich bleibt —
  sonst wäre ein Halbkreis größer gezeichnet als der ganze Kreis daneben.
- **Radar-Ausführungen** wie im Vorbild: `gridShape:"circle"`, `spokes:false`, `grid:false`,
  `fill:false` (nur Linien), `dots:false`, `rings:<n>`.
- **Der Tooltip ist eine eigene Achse, kein Anhängsel eines Typs:** `tipIndicator`
  (`dot`/`line`/`none`), `tipTitle`, `tipLabel:false`, `tipUnit` (gedämpfte Einheit),
  `tipTotal`/`tipTotalLabel` (Summenzeile), `icon` je Serie — und `tipPin`, das ihn ohne Zeiger
  sichtbar hält, damit die Galerie ihn überhaupt zeigen kann. Das Aussehen dazu liegt als Regel in
  `components.css` (SPOT), nicht im Markup. Gilt für jeden Typ, auch die runden.
- **`tipTotal` gilt wirklich für jeden Typ.** Die Summenzeile baut ein gemeinsamer `chTotalVon`, den
  alle Renderer füttern — das „Ganze" ist je Geometrie ein anderes: kartesisch die Kategorie über
  alle Serien, beim Kreis der Ring, auf den sich der Anteil bezieht, beim Radial das Band (Stapel)
  bzw. alle Ringe. Ohne diese eine Stelle nahmen `chartPie`/`chartRadial` das Argument gar nicht an
  und die dokumentierte Option tat dort **still nichts** — genau die Fehlerklasse, die wir überall
  ausräumen.
- **Neue Partials** `pie-chart.html`, `radial-chart.html`, `radar-chart.html`,
  `tooltip-chart.html`; `chart.html` zeigt als Übersicht jetzt auch Torte und Radial.
- **`charts.html` zeigt die Typen als Reiter** — kanonische Tabs-Component, eigener Renderer
  (`render_charts` in `gallery/build.py`), damit `render_flat` für Typeset unberührt bleibt.
  Welcher Reiter ein Partial aufnimmt, sagt das Partial selbst (`<!-- c22-tab: … -->`): der
  Verzeichnis-Scan bleibt die Quelle, eine Datei hineinlegen genügt weiter. Ohne Angabe landet ein
  Partial im Reiter „Weitere" — es verschwindet nie stillschweigend.
- **Reiter sind deep-linkbar** (`data-tab-hash` in `c22.js`): zeigt der Anker auf einen Reiter oder
  auf ein Element in einem Panel, geht dieser Reiter auf. Ohne das wäre `charts.html#radial-chart`
  wirkungslos, weil verborgene Panels `hidden` tragen.

### Fixed — Chart-Tooltip wuchs nicht mit seinem Inhalt

Basecoat gibt dem Tooltip nur eine Mindestbreite; weil seine Zeilen `width:100%` tragen, löste der
Browser die zirkuläre Breite über genau dieses Minimum auf. Jede zusätzliche Angabe (Einheit,
Summenzeile) brach dadurch um statt zu verbreitern. `.chart-tooltip { width: max-content }` macht
die Mindestbreite wieder zu einem Minimum.

### Added — Toc: `rail` und `rail-overlay` (Striche statt Text, Beschriftung bei Hover)

Zwei Ausführungen, weil sich „verschiebt es das Layout?" nicht allgemein beantworten lässt:
- **`rail`** — der Platz ist **reserviert**: die Beschriftung erscheint im vorhandenen Raum,
  nichts springt, kostet aber Breite.
- **`rail-overlay`** — die Spur bleibt schmal, ein **Panel** schiebt sich beim Hover über den
  Inhalt. Eine Fläche hinter allen Zeilen, nicht eine je Zeile: sonst schaut der Inhalt zwischen
  den Zeilen hervor.

Der Text steckt in einem `<span>` (Markup-Vertrag) — CSS kann einen nackten Textknoten nicht
verbergen, ohne die Zeile zu opfern — und ist im Ruhezustand **nicht nur unsichtbar, sondern auch
nicht anklickbar** (`pointer-events: none`); reine Deckkraft wäre ein unsichtbares Ziel für Maus
und Vorlesesoftware. Die Strichlänge zeigt die Ebene. Kein JavaScript: `:hover`/`:focus-within`.

### Fixed — Regel 11 hielt ein Markenlogo für ein Lucide-Icon

`data-icon-lu="github"` saß in `badge.html` am **offiziellen GitHub-Mark**. Lucide führt seit 2023
keine Marken (die leben in simple-icons), und ein gefüllter Marken-Pfad mit `stroke="currentColor"`
ist die Outline einer Füllform — er passt nie zu den gestrichelten Icons daneben. Die Regel prüfte
nur, **dass** ein Name dasteht, nicht ob er zu Lucide gehört.

Jetzt: Marken tragen **`data-icon-brand="<name>"`** und stehen ausdrücklich **außerhalb** der
Icon-Library-Achse (eine Marke darf nicht umgefärbt oder ersetzt werden — das ist ihr Zweck).
Regel 11 schlägt bei einem Markennamen in `data-icon-lu` an und hat dafür einen **Selbsttest**.
Die Markenliste lässt `x` bewusst weg: das ist Lucides Schließen-Kreuz, nicht Twitter — der erste
Entwurf produzierte damit sechs Fehlalarme, und ein Fehlalarm ist so schädlich wie ein Loch.
Dokumentiert in `docs/icons.md` und `CLAUDE.md`.

### Fixed — bei „Rundung 0" blieb überall eine Minimalrundung

Basecoat/shadcn leitet `--radius-sm/md/xl` **additiv** ab (`calc(var(--radius) ± Npx)`). Damit
schliesst die Achse nicht: bei `--radius: 0` ist `--radius-xl` noch `calc(0px + 4px)` = **4px** —
jede Karte, jeder Container mit `rounded-xl` behielt in einem eckigen Pack eine Restrundung.
Die Ableitung ist jetzt **multiplikativ** (`× 0.6 / × 0.8 / × 1 / × 1.4`): bei der Vorgabe
`0.625rem` ergibt das genau die bisherigen Werte (6 / 8 / 10 / 14 px), und bei 0 wird es wirklich 0.
`docs/theming.md` führte „`calc(… - 4px)` vs `× 0.6`" als offene Frage — hiermit entschieden, mit
dem Argument, das die Quellen nicht liefern: nur die Multiplikation kann die Achse zu Ende drehen.

### Fixed — Toc: Hamburger-Dropdown öffnete nicht

Das Menü lag als `nav.toc` im Popover — Basecoats Dropdown verdrahtet aber `[role="menu"]`. Ohne
diese Rolle passierte beim Klick nichts. Jetzt trägt das Verzeichnis `role="menu"`, seine Einträge
`role="menuitem"` (nachgewiesen mit programmatischem Klick: `aria-hidden` true→false,
`aria-expanded` true, Panel sichtbar). Der Auslöser ist zudem **rahmenlos** (`data-variant="ghost"`)
— die Linien sind das Bedienelement, ein Kasten drumherum wäre doppelt.

### Added — Toc-Variante `rail`: Linien links, Text bei Hover

Im Ruhezustand nur Striche; ihre **Länge zeigt die Ebene**, der aktive ist kräftiger. Beim
Überfahren (oder Tastatur-Fokus irgendwo darin) wächst die Leiste und gibt die Beschriftung frei —
ohne eine Zeile JavaScript, nur `:hover`/`:focus-within` und eine Breite, die mit der Motion-Achse
überblendet.

### Fixed — die Lesemarke stand beim Scrollen still

`scrollElter()` suchte den scrollenden Container erst beim **Elternteil** — in der Galerie
scrollt aber `main` **selbst**, in den Beispielen der Inhalts-Div selbst. Gefunden wurde also
nichts, der Listener landete auf `window`, und das scrollt dort nie: die Markierung blieb auf
dem ersten Eintrag stehen, obwohl alles andere stimmte. Jetzt beginnt die Suche beim Element
selbst; dazu ein Netz in der **Capture-Phase** am Dokument, weil Scroll-Ereignisse einzelner
Container nicht bubbeln. Damit funktionieren beliebig viele Verzeichnisse auf einer Seite,
jedes mit eigenem Inhaltsbereich — nachgewiesen mit echtem Scrollen (vier Verzeichnisse,
vier verschiedene Stände, Hamburger-Linie mitgewandert).

Ein Standbild-Test kann diese Fehlerklasse nicht sehen; der Fall ist deshalb als erster
Kandidat für die visuelle Testebene im Backlog (T-1) festgehalten.

### Added — Component `Toc`: Inhaltsverzeichnis mit Lesemarke

Entstanden aus der Galerie, die genau das brauchte — links markiert, wo man im Inhalt steht. Als
**Component**, nicht als Galerie-Sonderlocke: die Galerie-Inhaltsspalte benutzt sie jetzt selbst.

- **Zwei getrennte Achsen:** `data-variant` = die FORM (`list` · `tree` · `compact` · `hamburger`),
  `data-marker` = die ART der Markierung (`bar` · `fill` · `dot` · `underline` · `label`). Aktiv ist
  immer `aria-current="true"`; jede Markierungsart ist reines CSS darauf, eine neue braucht **keine
  Zeile JavaScript**.
- **Seitentitel-Eintrag** (`data-toc-title`): gilt, solange man noch im Kopfbereich steht — danach
  greifen erste, zweite, dritte Überschrift (`data-level` rückt ein, gerechnet mit der Dichte-Achse).
- **Hamburger, dessen Linien das Verzeichnis SIND:** zugeklappt zeigt der Knopf so viele Linien, wie
  es Einträge gibt (nicht die üblichen drei), und hebt die Linie des Abschnitts hervor, in dem man
  steht — Fortschrittsanzeige und Menü in einem. Bei langen Verzeichnissen fasst eine Linie mehrere
  Einträge zusammen (`data-max-lines`), sonst wären es fünfzig Haarlinien. Aufgeklappt zeigt das
  kanonische Dropdown die Links.
- **Gemessen wird die Lesemarke**, nicht bloße Sichtbarkeit: aktiv ist der letzte Abschnitt, dessen
  Oberkante sie passiert hat. Ein langer Abschnitt ist sonst minutenlang „sichtbar" und mehrere
  kurze gleichzeitig. Beobachtet wird der **scrollende Container** — in der Galerie scrollt `main`,
  nicht das Fenster.
- **Die Lesemarke ist Opt-in** (`data-toc`): ein Verzeichnis ohne dieses Attribut behält den
  Zustand, den das Markup zeigt. Ohne diese Grenze überschrieb der Scrollspy die absichtlich
  festen Zustände der Galerie-Beispiele.
- Die aktive Hamburger-Linie ist nicht nur farbig, sondern auch **kräftiger** — Farbe allein wäre
  bei Farbfehlsicht und im Dunkelmodus zu wenig Unterschied.
- Das Varianten-Vokabular ist um die vier Formen erweitert (bewusste Entscheidung, wie Regel 12 es
  verlangt) und in `color-roles.html` als Nicht-Farb-Varianten dokumentiert.

### Fixed — Nachlese aus der Achsen-Runde (41 Galerie-Positionen nachgeprüft)

Die Positionen wurden einzeln gemessen (gewinnende Regel + Computed-Wert, nicht geraten) und die
Restbefunde adversarisch gegengeprüft. Bestätigt und behoben:

- **Eine Pille war rechts runder als links.** `.btn[data-size=sm]` begrenzt den Radius auf
  `min(var(--radius-md), 10px)`, die Gruppen-Regel des Vendors setzt an der **letzten** Kante aber
  `var(--radius-md)` — mit `!important` und **ohne** Begrenzung. Ab `--radius` ≈ 0.75rem lief die
  Gruppe auseinander, in den runden Packs (maia/luma/rhea) also immer. Die Gruppe respektiert
  jetzt die Rundung ihrer Teile.
- **`rounded-2xl/3xl/4xl` und das nackte `rounded` sind FESTE Werte** — nur `sm/md/lg/xl` leitet
  Tailwind aus `--radius` ab. `.bubble` blieb deshalb in „lyra" rund; jetzt rechnet sie mit der
  Achse (`calc(var(--radius) * 1.6)` — bei vega dieselben 16px wie vorher). Ebenso die drei neuen
  Kanon-Klassen (`.c22-tag`, `.c22-merkmal`, `.code-inline`).
- **Der Scrollbalken-Daumen war überall eine Kapsel** (`--scrollbar-radius: 9999px` fest). Folgt
  jetzt der Achse: bei vega praktisch unverändert, in einem eckigen Pack wird er mit eckig.
- **`--radius: 0` ohne Einheit** in lyra/sera — in `calc()`/`min()` ist das ein Sonderfall, den man
  nicht braucht; jetzt `0px`.
- **Der Test prüft jetzt auch `components.css`** (dort verliert eine Component ihre Achse genauso
  leicht wie im Markup), erkennt Blockkommentare richtig — er stolperte über sein eigenes
  Beispiel — und kennt einen **benannten Ausnahme-Weg** (`achse-ausnahme:`) für begründete
  Abweichungen wie die 2px-Sprechblasenspitze. Ein Test, der lügt, wird ignoriert.

### Changed — Generator

- **Die neun Packs stehen als Voreinstellungen bereit** und stellen ihren **vollen** Achsenzustand
  her (Basis + eigene Werte) — sonst blieben beim Wechsel Reste des vorigen Packs stehen. Gelesen
  direkt aus `packs/<pack>.css`: kein zweites Register.
- **Schieber melden ihre Änderung** (`input`/`change`), auch wenn eine Voreinstellung sie setzt.
  Basecoats JS rechnet die gefüllte Spur aus `--slider-value` und hört auf `input`; wer `value`
  still zuweist, verschiebt den Griff und lässt die Füllung stehen.

### Added — der Generator (`generator.html`): jede Achse als Regler

Vorbild `ui.shadcn.com/create` (Achsen links, echte Seite als Vorschau) und
`ui.shadcn.com/typeset` (Measure · Heading · Body · Mono · Size · Leading · Flow, Musterartikel
als Vorschau). Zwei Reiter in der kanonischen Tabs-Component:

- **Design** — Rundung, Dichte, Schriftgröße, Strichstärke, Tempo, Überschrift-Fettung, Akzent
  und Grundton. Vorschau ist der **Dashboard-Block** aus der Galerie, kein Sonderbau.
- **Typografie** — Zeilenlänge, Schrift für Überschrift/Fließtext/Monospace, Größe, Zeilenhöhe,
  Absatzabstand, Laufweite, Textfarbe. Vorschau ist der **Prosa-Musterartikel**.
- **Ausgabe = eine C22-Achsenschicht** im Format `packs/<name>.css`: was herausfällt, kann man
  unverändert einchecken. Farben stehen als benannte **oklch**-Sätze zur Wahl (kein Hex-Farbfeld,
  das eine zweite Wahrheit über denselben Wert wäre). Dazu fünf Voreinstellungen und „Würfeln".
- **Neue Achse `typeset`** (`--measure` · `--leading-body` · `--flow`) samt Kanon-Klasse
  `.typeset` — sonst wären Zeilenlänge, Zeilenhöhe und Absatzfluss Regler ohne Draht. Der
  Prosa-Musterartikel nutzt sie jetzt statt eigener Utilities.
- **`tests/test_axes.py` prüft die Verdrahtung mit:** jedes `data-`Attribut, das das
  Generator-Skript anspricht, muss im Markup vorkommen — und jeder Regler muss an einer Achse
  aus dem Register drehen. Ein Knopf, der nichts tut, fällt damit im Test auf, nicht im Betrieb.

### Fixed — die Achsen greifen jetzt WIRKLICH (jedes Pack, jedes Element)

Der Befund, der das ausgelöst hat: `rounded-sm/md/lg/xl` sind bei Basecoat an `--radius`
gekoppelt — aber **kein Pack setzte `--radius` global**. `lyra` und `sera` machen „eckig"
ausschließlich, indem sie `rounded-none` in 66 bzw. 49 ihrer **eigenen** Klassen schreiben;
`maia`/`luma`/`rhea` setzen `--radius` nur *lokal* in einzelnen Klassen. Folge: alles, was C22
selbst gestaltet — 229 `rounded-*`-Stellen in 37 Dateien plus der Galerie-Rumpf — folgte dem Pack
**nicht**. Ein Container blieb in `lyra` rund und in `maia` zu kantig. Dasselbe galt für Dichte,
Typo-Skala, Schatten, Bewegung und Strichstärke: die Achsen waren dokumentiert, aber unbespielt.

- **`c22/axes.py` — das Achsen-Register als eine Quelle:** welche Achse aus welchen Tokens besteht
  (Pflicht vs. abgeleitet). `docs/theming.md` begründet, dieses Modul ist die maschinenlesbare
  Hälfte derselben Aussage; Tests, Galerie-Build und der kommende Generator lesen daraus.
- **Jedes Pack hat eine Achsenschicht** (`c22/static/css/packs/<pack>.css`) und **nennt dort jede
  Achse** — mit Werten oder ausdrücklich als `@achse …: erbt`. „Vergessen" ist damit kein
  möglicher Zustand mehr. Die Werte sind **aus dem Vendor-Pack gemessen**, nicht geraten: `lyra`
  → `--radius: 0` (66× `rounded-none`), `mira` → dichter (`h-7` statt `h-8`, `px-2`), `luma` →
  luftig (`h-9`, `px-3`, 29×), `rhea` → `200ms` (setzt der Vendor selbst 12× so).
- **Typo-Skala und Dichte als je EIN Knopf:** `--text-scale` (die `--text-*`-Stufen rechnen mit)
  und `--spacing`. Ein Pack dreht eine Zahl, die ganze UI folgt.
- **`--tracking-heading` wird auch gelesen** — ein Token, das niemand liest, ist toter Text.
- **`scripts/build-gallery.sh` verlangt die Achsenschicht** und liest die *Form* eines Farb-Packs
  aus dessen `@c22-form:`-Marker, statt sie pauschal auf `vega` zu setzen.

### Added — `tests/test_axes.py`: die Achsen werden in BEIDE Richtungen geprüft

- **Jedes Pack gibt jede Achse an** — inklusive „ist die geerbte Achse überhaupt gedeckt" und
  „kein Pack setzt ein abgeleitetes Token direkt" (zwei Wahrheiten über eine Achse).
- **Kein Markup umgeht eine Achse** — kein fester Radius, keine rohe Schriftgröße, kein fester
  Schatten, keine Dauer in Millisekunden, keine Paletten-Farbe; **auch im Galerie-Generator**, der
  Markup schreibt (bisher ungeprüft). Token-gebundene Utilities (`rounded-lg`, `text-sm`, `p-4`)
  sind ausdrücklich der richtige Weg.
- Der Test fand sofort, was er finden sollte: **256 Kopien** von `text-[11px]`, die kopierte
  Inline-Code-Kette mit `px-[0.3rem]`, die winzige Herkunftsplakette mit `text-[10px]` und einen
  toten `TAG_STYLE`-Block mit Paletten-Farben. Alle vier sind jetzt Kanon-Regeln in
  `components.css` (`.c22-example-label code`, `.code-inline`, `.c22-tag`, `.c22-merkmal`) — und
  sie **rechnen mit der Typo-/Dichte-Achse**, statt sie zu umgehen.

### Added — Startseite, zwei Sprachen, zwei Pillen

- **Startseite `index.html`** (`gallery/landing.py`): was C22 ist, vier Einstiege in Components /
  Blocks / Charts / Typeset, wie man es einbindet — und **hier** stehen GitHub, Changelog und
  Impressum. Die Components sind auf `components.html` gezogen; das Logo links führt zur
  Startseite. Die Plaketten auf den Karten nennen die Zahlen, die der Generator **wirklich
  gebaut** hat (eine gepflegte Zahl im Text veraltet still).
- **Zweisprachig (Deutsch · Englisch)** nach dem TinySesam-Muster (`gallery/i18n.py`): jede Seite
  trägt beide Sprachen, das CSS zeigt eine; `?lang=de|en` schaltet, die Wahl wird gespeichert und
  überlebt den Seitenwechsel. Übersetzt ist, was die **Website** sagt (Kopf, Startseite, Impressum,
  Beschriftungen, Pack-Merkmale) — die Beispieltexte **in** den Components bleiben deutsch
  (Demo-Inhalt, Repo-Konvention). Die Browsersprache zählt bewusst nicht.
- **Zwei Pillen-Umschalter** im kanonischen Radiogroup-Stil (`.button-group[role=radiogroup]` +
  `.btn`), kein neuer Look: **DE · EN** und **Hell · Dunkel**.
- **`?theme=light|dark` und `?pack=`** machen jeden Zustand deep-linkbar — und damit für die
  kommende visuelle Testebene festnagelbar.

### Changed

- **Startseite trägt die Marke groß:** das Logo (512er PNG) steht als Kopf über dem Titel.
- **Gewähltes Segment einer Pille trägt `primary`** statt nur der etwas helleren Accent-Fläche
  (`components.css`): in einer segmentierten Gruppe *ist* „welches Segment gilt" die ganze
  Aussage des Bauteils — anders als bei einem einzelnen Toggle, wo der Kontext mitspricht.
- **Kopfleiste nennt keinen Seitentitel mehr** (vorher „Components · 65/65"): welche Seite offen
  ist, sagt der markierte Reiter. Sie trägt jetzt Logo, Reiter und die drei Umschalter — nichts sonst.

### Fixed

- **Gewählter Zustand schlägt die Variante** (`components.css`): `.btn[data-variant="outline"]`
  setzt selbst eine Hintergrundfarbe und gewann bei gleicher Spezifität gegen den
  Pressed/Checked-Kanon — ein **gewählter** Segment-Knopf in einer Outline-Button-Group sah
  deshalb aus wie die ungewählten (betraf auch die Variante „Segmentiert" des `theme-switcher`).
- **Zustand war im Dunkelmodus unsichtbar:** das Pack setzt `html.dark .btn[data-variant="outline"]`
  (Spezifität 0,3,1) und schlug damit den Checked-Kanon (0,3,0) — hell war der gewählte Knopf
  markiert, dunkel nicht. Der Kanon trägt die Aussage jetzt in beiden Erscheinungsbildern
  (`:is(html.dark *)`, dasselbe Muster, das der Vendor dafür nutzt).
- **Hell/Dunkel bleibt jetzt erhalten:** Basecoat 1.0.2 *schreibt* `localStorage.themeMode` beim
  Umschalten, liest den Wert aber nie zurück (`getItem` kommt in seinem Bundle nicht vor) — die
  Wahl war nach jedem Seitenwechsel weg. Das Kopf-Skript setzt sie jetzt vor dem Zeichnen; ohne
  gespeicherte Wahl gilt die Systemeinstellung.

### Added — die Galerie ist jetzt eine öffentliche Website (GitHub Pages)

- **`.github/workflows/pages.yml`** baut und veröffentlicht die Galerie bei jeder Änderung an
  `main` unter `ollornog.github.io/C22`. Pull Requests **bauen** die Seite nur (Prüfung), sie
  veröffentlichen nichts.
- **`scripts/build-site.py`** staffelt die Website nach `_site/`: dieselbe Galerie, ein zweites
  Mal gebaut — mit leerem Asset-Präfix, weil die Seiten dort im Wurzelverzeichnis liegen. Danach
  prüft es **jede lokale Adresse im gebauten HTML** gegen das Zielverzeichnis und bricht ab, wenn
  eine fehlt: eine Seite ohne Stylesheet meldet keinen Fehler, sie sieht nur kaputt aus.
- **`gallery/build.py` kennt Ziel und Asset-Präfix** (`ZIEL`/`ASSETS`, als Argumente übergebbar) —
  statt Pfade in fertigem HTML zu ersetzen. Der Unterschied zwischen lokalem Stand und Website ist
  damit genau ein Präfix.
- **Neue Seite `legal.html`** (Impressum & Datenschutz, Quelle `gallery/legal.py`): Pflichtangaben
  nach § 5 DDG / § 18 Abs. 2 MStV, dazu Hosting bei GitHub, die von Unsplash nachgeladenen
  Beispielbilder und der einzige localStorage-Eintrag (`c22-pack`). Kein Reiter in der
  Seiten-Navigation — verlinkt in der Kopfleiste, die jede Seite trägt.
- **Kopfleiste** trägt jetzt rechts zwei dezente Verweise: GitHub und Impressum.

### Fixed — beim Bau der Website gefunden

- **Adressen aus Partials werden mitgezogen** (`normalisiere_assets` in `gallery/build.py`):
  `sidebar.html` adressiert das Beispiel-Logo als `../docs/logo.png` — richtig, solange die Seite
  in `gallery/` liegt, auf der Website aber ein Verweis aus der Site heraus (404). Der Generator
  stellt solche Adressen jetzt auf das Asset-Präfix der Seite um, statt sie im Partial doppelt zu
  pflegen; `build-site.py` meldet einen Verweis aus der Site heraus als benannten Fehler.
- **Die Website nimmt nur mit, worauf ihre Seiten zeigen** — kein Verzeichnis wird pauschal
  kopiert. Sonst wandert alles mit, was im Arbeitsbaum liegt: ein lokal gebautes Pack-CSS wäre
  mitveröffentlicht worden. Schriften werden zusätzlich aus den `url()`-Angaben der Stylesheets
  aufgelöst.

### Added — backlog in the repository (`backlog/`)

Milestones, tasks and **architecture decisions (ADR)** now live as Markdown with frontmatter under
`backlog/`, checked by the test suite. The switch to Tailwind + Basecoat is recorded as ADR-1 —
together with the superseded predecessor decision, rather than letting it quietly disappear.

### Added

- **Galerie als Mehrseiten-Werk (shadcn-artig):** `gallery/build.py` erzeugt jetzt vier
  Seiten mit gemeinsamer Kopfleiste und Seiten-Navigation — **Components**
  (`index.html`), **Blocks** (`blocks.html`, gruppiert nach Navigation / Komplette
  Seite / Login & Signup / Tabellen), **Charts** (`charts.html`) und **Typeset**
  (`typeset.html`). Blocks/Charts/Typeset werden per Verzeichnis-Scan entdeckt
  (`c22/blocks/<kategorie>/`, `c22/charts/`, `c22/typeset/`; Titel per
  `<!-- c22-title: … -->`), der gewählte Pack überlebt Seitenwechsel (localStorage).
- **Erste Blocks:** App-Shell + Titelleisten (Navigation), Verwaltungsseite +
  Dashboard mit Kennzahlen/Handlungsbedarf (Komplette Seite), Anmeldung +
  Registrierung (Login & Signup), Tabelle mit verschmelzenden Gruppenspalten +
  Auswahl-/Aktionsleiste (Tabellen).
- **Charts-Seite:** Linien-, Balken-, Flächen- und Donut-Diagramm als eigene
  Muster auf den `--chart-1…5`-Tokens.
- **Typeset-Seite:** Typografie-Component (umgezogen) + Musterartikel „Prose"
  (komplette Text-Hierarchie im Zusammenhang, Basis für den späteren Generator).
- **Style-Pack `spica`:** erstes EIGENES Pack als reiner Token-Override über der
  vega-Form (`c22/static/css/packs/spica.css`, Marken-Blau nach dem blauen Stern) —
  Startpunkt der Pack-Entmonolithisierung (Phase B); `build-gallery.sh` komponiert
  eigene Packs als vega + Token-Schicht.

### Changed

- **Components neu sortiert (alphabetisch)** — die alte „nur ans Ende anhängen"-Regel
  ist aufgehoben; Chart, Typography, Data Table und Editable Table sind aus der
  Components-Seite auf die passenderen Seiten umgezogen (Charts / Typeset /
  Blocks→Tabellen). Konventions-Suite prüft jetzt auch Blocks/Charts/Typeset.

### Removed

- **Sonner aus der Galerie entfernt — in Toast aufgegangen** (PO-Entscheid): „Sonner"
  ist nur shadcns Name für die Toast-Bibliothek — beide Einträge feuerten denselben
  Basecoat-Primitiv `.toaster > .toast` über dieselbe API an, vier von fünf
  Beispielreihen waren deckungsgleich. Die Sonner-Unikate („Alle schließen" via
  `closeAll`, robuster Trigger-Helfer) leben in Toast weiter (Helfer heißt jetzt
  `c22Toast(config, opts)`). Galerie 69 → 68.
- **Sheet aus der Galerie entfernt — in Drawer aufgegangen** (PO-Entscheid): Sheet war
  nur der shadcn-Name für dasselbe `.drawer`-Primitive (Basecoat hat kein Sheet-CSS),
  und beide Galerie-Einträge deklinierten dieselbe `data-side`-Achse doppelt durch.
  Die Sheet-Beispiele „Formular rechts" (mit Schließen-Knopf, als shadcn-„Sheet"-Muster
  ausgewiesen) und „Breite Variante" (`sm:max-w-lg`) leben jetzt als Drawer-Beispiele
  d/f weiter; der Kopfkommentar von `drawer.html` erklärt die Abdeckung. Galerie 70 → 69.

### Added

- **Neue Component „Editable Table" (#69)** — Tabelleninhalt inline editierbar:
  `[data-edit-table]` auf dem Container macht alle tbody-Zellen (ohne
  `[data-noedit]`) `contenteditable="plaintext-only"`; `data-editing="false"`
  schaltet den Modus ab (ein MutationObserver zieht die Zellen nach — der
  Umschalter im Beispiel setzt nur das Attribut). Fokussierte Zelle = innerer
  ring-Ring (Kanon in `components.css`). Drei Beispiele: Standard-Layout,
  Excel-Look (`data-variant="grid"`), Umschalter Bearbeiten/Schreibgeschützt.

### Changed — Feinschliff-Runde 4 (PO)

- **Table (#56): Excel-Look** — neue Variante `data-variant="grid"`: Vollgitter
  (jede Zelle mit Linien in beide Richtungen), Kopf auf muted-Grund; „grid" neu
  im Varianten-Vokabular. Runde Ecken über den Container (Rahmen + Rundung +
  overflow-hidden per `:has`-Kanon); die Tabelle versteckt ihre Außenkanten
  (`border-style: hidden` gewinnt die border-collapse-Konfliktauflösung), sonst
  doppelten sich die Linien am Rand. Der Linien-Stil zeigt seine zwei Formen
  (mit Kopf-/Fußzeile · nackt) jetzt als zwei eigene Variantenbuchstaben.

- **Editable Table (#69c): Vollausbau editierbar** — das Umschalter-Beispiel ist
  jetzt die komplette Data Table aus 21a (Suche, Bulk, Spalten-Filter/-Sortierung,
  Einstellungen, Rechtsklick); der Bearbeiten-Schalter sitzt als Stift-Toggle
  (`aria-pressed`) in der Toolbar neben Filter-Reset und Zahnrad; die
  Checkbox-Spalte ist `data-noedit`. Dazu ein Wiring-Fix: im Editier-Modus setzt
  ein Klick in eine editierbare Zelle den Cursor und togglet nicht nebenbei die
  Zeilenauswahl.

- **Sidebar (#51h): komplette g-Anatomie, aber funktional** — Titel wie a
  (Logo + Name) oben, darunter der Firmen-Button und unten die Profil-Zeile in
  der g-Optik (`data-size="lg"`, messbar wertgleich); beide öffnen echte
  Dropdowns **nach rechts** (`data-side="right"`). Der Firmenwechsel wirkt:
  Auswahl im Menü schreibt Name/Plan in den Trigger (neues
  `c22-menu-check`-Event aus `wireMenuChecks` — dessen Capture-stopPropagation
  frisst sonst jeden Inline-Handler auf den Items). Die Profil-Zeile trägt ein
  rundes Foto (`avatar` in Standardgröße). Beide Trigger zeigen ein
  `chevron-right` (passend zur Öffnungsrichtung), der Firmen-Button ein
  Gebäude-Icon (`building-2`); ein `panel-left`-Toggle im Inhaltsbereich blendet
  die Leiste ein/aus. Bauart: die Dropdown-Hülle liegt auf dem `<li>` selbst
  (`li.dropdown-menu`), damit der Trigger direktes li-Kind bleibt und die
  Vendor-Item-Optik voll greift; zwei Reste der Menü-Trigger-Optik
  (Padding/Radius) stellt `components.css` zurück.

- **Data Table (#21): Überschrift folgt der Spaltenausrichtung** — der
  Betrag-Kopf im Sortier-Beispiel war linksbündig über rechtsbündigen Zahlen
  (fehlendes `data-type="number"` am th); repo-weit per Messung geprüft, das war
  der einzige Ausreißer.

- **Sidebar (#51): neue Variante „Zweigeteilt"** — Kopf mit Seiten-Logo + Titel
  (bewusst KEINE toten Firmen-/Profil-Buttons), Navigation in zwei Bereichen:
  oben flache Links, unten hierarchische Auswahlliste (zweistufig verschachtelte
  `details`). Beide Bereiche funktional über das neue Wiring
  `wireNavSelect`/`[data-nav-select]` (`c22.js`): Klick auf einen Menüpunkt
  wandert `aria-current="page"` um — ein aktiver Punkt pro nav, ohne je Link
  einen Inline-Handler zu wiederholen.

- **Sidebar (#51): neues Beispiel „Komplett" nach der shadcn-Base-Sidebar-Demo** —
  Team-Switcher im Kopf (Logo-Kachel + zwei Zeilen + `chevrons-up-down`), Gruppe
  „Plattform" mit vier `details`/`summary`-Untermenüs (eines ausgeklappt),
  User-Zeile im Fuß und Panel-Trigger im Inhaltsbereich; Demo-Box bewusst höher
  (`h-128`). Kanon-Ergänzung in `components.css`: Items in `header`/`footer` der
  Sidebar bekommen dieselbe Flex-Zeilen-Geometrie wie section-Items (der Vendor
  verflext nur `nav > section ul …` — Kopf-/Fuß-Items blieben sonst gestapelt).

- **Tabs (#57): Marker, Spur und Browser-Reiter** — (c) der aktive Marker der
  vertikalen Line-Tabs sitzt jetzt LINKS vor dem Reiter (Vendor-Default war
  rechts, zwischen Liste und Panel); (d, neu) `data-track` zieht eine
  durchgehende graue Linie über die volle Länge, der foreground-Marker liegt
  exakt darauf (Geometrie: Marker ±4px, Listen-Padding 3px → 1px-Border landet
  unter dem 2px-Marker); (h, neu) `data-variant="browser"` zeichnet Tabs als
  Browser-Reiter im Chrome-Stil: muted-Leiste, aktiver Reiter mit oberen
  Rundungen und zwei Hohlkehlen (radial-gradient-Ecken) nahtlos zur Fläche
  darunter, Trennstriche zwischen inaktiven Nachbarn. „browser" neu im
  geschlossenen Varianten-Vokabular (Hygiene-Regel 12).

- **Textarea (#58): Zeichen-Zähler funktioniert** — neuer Wiring
  `wireCharCount` (`c22.js`): ein `<p data-char-count>` im selben `.field` zählt
  live beim Tippen („n/max" aus `maxlength`, ohne nur „n"); optional
  `data-char-count="<id>"` für ein Ziel außerhalb des eigenen field.

- **Theme Switcher (#59c) / Toggle Group (#62): Gruppen wieder nebeneinander** —
  Basecoat stellt `[role='radiogroup']` pauschal auf `display:grid` + gap
  (gedacht für Formular-Radios); das zerlegte Button-/Toggle-Gruppen mit
  korrekter Radiogroup-Semantik in eine Spalte mit Lücken (59c, 62a/c/e; 62d
  vertikal mit Abständen). Kanon-Fix: `.button-group[role='radiogroup']` bleibt
  `inline-flex` ohne gap; vertikal übernimmt wieder die Vendor-column-Regel.

- **Toast (#60i): Upload-Toast ist jetzt echt** — Spinner als Status-Icon plus je
  Datei ein echter Fortschrittsbalken (progress-Kanon) IM Toast: eine Datei = ein
  Balken, mehrere Dateien = mehrere Balken in EINEM Toast (verschiedene Tempi);
  fertige Balken werden grün, sind alle durch, wechselt das Icon auf den
  Erfolgs-Haken, der Titel auf „hochgeladen" und der Toast schließt sich. Ersetzt
  das statische „Eigenes Icon"-Beispiel (die `icon:`-Option bleibt API).

- **Tabellen-Kanon: Spaltenbeschriftungen immer fett** (PO, repo-weit) —
  `.table th` (und Sortier-Buttons darin, da Buttons keine Schriftstärke erben)
  sind jetzt per Kanon-Regel fett; die 28 `font-bold`-Utilities in
  `data-table.html` und die `font-medium`-Ausreißer der Dialog-Tabelle sind
  entfernt (SPOT). Gilt automatisch auch für die Typography-Tabelle (64d).

- **Table (#56): neue Variante „Linien-Stil"** (`data-variant="line"`,
  Booktabs-artig): keine Flächen (kein Fuß-Grau, kein Hover-/Selected-Grund),
  die Datenzone wird oben und unten von einer kräftigen 2px-Linie begrenzt
  (unter dem Kopf bzw. über der Fußzeile — border-collapse lässt sie gegen die
  feinen Zeilenlinien gewinnen); über dem Kopf und unter der Fußzeile läuft
  keine Linie. Beispiel zeigt beide Formen: mit Kopf-/Fußzeile und nackte
  Datenzeilen.

- **Mehrfachauswahl-Kanon: Haken statt Hintergrund** (PO, repo-weit): angehakte
  native Checkboxen zeigen den Haken in Vordergrundfarbe auf transparentem Grund
  (Rahmen bleibt) statt der primary-Füllung; Menü-Mehrfachauswahl
  (`menuitemcheckbox`) markiert per Häkchen rechts ohne Zeilen-Füllung (vorhandene
  `[data-indicator]` werden sichtbar, ohne einen zeichnet `::after` den Haken aus
  `var(--check-icon)`). EINZELAUSWAHL (Radios, Listbox-Optionen, Kalender-Dropdown)
  behält die fette primary-gefüllte Zeile; `data-mark="indicator"` bleibt die
  explizite Alle-Indikatoren-Variante.
- **Menü-Auswahl-Kanon: Haken auch für Radios** (PO, repo-weit): Einzelauswahl in
  Menüs (`menuitemradio`) markiert jetzt wie die Mehrfachauswahl per Haken rechts
  statt fetter primary-Füllung — eine gemeinsame Kanon-Regel für beide Rollen.
  Listbox-Optionen (Select/Combobox) und das Kalender-Dropdown behalten ihre
  eigene, abgenommene Markierung. **Data Table (#21):** das Bulk-Element sitzt
  jetzt IN der Werkzeugzeile zwischen Suche und Icons (kompakte Accent-Pille
  „N ausgewählt" + Aktions-Dropdown); das **Rechtsklick-Menü entscheidet nach
  Ziel-Zeile** — markierte Zeile → Sammel-Aktionen, nicht markierte →
  Einzel-Menü (Capture vor dem Öffnen).
- **Data Table (#21): Bulk-Leiste als Zwischenzeile** (PO): die Auswahl-Leiste
  ersetzt die Werkzeugzeile nicht mehr, sondern erscheint als eigene Zeile
  ZWISCHEN Toolbar und Tabelle — Zähler links, rechts ein **Dropdown-Pfeil mit
  den Sammel-Aktionen** (Exportieren · Löschen · Auswahl aufheben); das
  **Rechtsklick-Menü wechselt bei aktiver Auswahl auf dieselben Aktionen**
  (`data-dt-cm-row`/`data-dt-cm-bulk`). „Zeilen pro Seite" ist zurück im
  Einstellungs-Flyout, vorausgewählt **„Alle anzeigen"** (`data-dt-pagesize-opt=
  "0"`); die Seitennavigation blendet sich bei nur einer Seite komplett aus und
  erscheint erst mit 5/10/20.
- **Data Table (#21): Recherche-Nachzug** (PO, Basis
  `deep-research/2026-07-19_datentabellen-ui-design.md`): **Bulk-Toolbar nach
  Carbon/Ant-Muster** — bei Auswahl ersetzt sie die Werkzeugzeile oben („N
  ausgewählt" + Exportieren/Löschen/Auswahl-aufheben, `data-dt-bulkbar`/
  `data-dt-clearselect`); die Fußzeile zeigt nur noch die Gesamtzahl.
  **Standard zeigt alle Einträge** (NN/g-Linie statt Zeilen-pro-Seite-Dropdown)
  — Pagination inkl. „Zeilen pro Seite" bleibt die eigene Variante (dort schon
  Carbon-konform links neben der Navigation); das Flyout im Einstellungs-Menü
  entfällt. **Sortierpfeil-Schacht als Kanon**: Pfeile/Rang erscheinen absolut in
  reserviertem Platz — die Spaltenbeschriftung verschiebt sich beim Sortieren
  nicht mehr (Regel aus Pencil & Paper; Position/Breite nachgemessen stabil).
- **Data Table (#21): Filter auf Facetten-Semantik korrigiert** (PO): vorher
  Excel-Stil (alles vorangehakt, Klick = abwählen) — jetzt die
  Datentabellen-Grundregel: **kein Haken = kein Filter = alles sichtbar**; ein
  Wert anklicken filtert AUF ihn (Haken + Chip + Trichter-Accent), weitere
  Klicks erweitern, Chip-X entfernt, alle angehakt wirkt wie kein Filter;
  Zurücksetzen leert die Haken. Das Spalten-Panel behält bewusst die
  Sichtbarkeits-Semantik (Haken = Spalte sichtbar).
- **Data Table (#21): Spalten-/Filter-Feinschliff** (PO): **Ausrichtung als
  Attribut** — neuer Kanon `data-type="number"` an th/td (text-end +
  tabular-nums) ersetzt die text-right-Utilities je Zelle; die POSITION regelt
  die Tabelle automatisch (erste sichtbare Spalte links, letzte sichtbare läuft
  bis zur rechten Kante — rechts anzeigen ≠ rechtsbündig). **Filter-Chips nur
  bei aktivem Filter** (alle Werte gewählt = keine Chips). Die Filter-Panels
  sind jetzt selbst stille Menü-Kompositionen: **„Sortieren" als
  nicht-klickbare Gruppen-Überschrift** (role=heading) mit den drei Einträgen
  direkt darunter (statt Klappmenü), **„Filtern" als Überschrift über den
  Chips**; Werte-/Spaltenlisten unter Überschriften leicht eingerückt (Kanon).
- **„Stilles" Dropdown-Menü als komponierte Variante** (PO 21a/#29): Das
  Einstellungs-Menü war handgestrickt (btn-Zeilen = zu luftig, eigene
  Überschrift) — jetzt ist es eine reine Component-Kombination: `class="popover
  dropdown-menu"` + vorgesetztes `data-dropdown-menu-initialized` lässt das
  Vendor-Menü-CSS (kompakte Einträge, role=heading, Trenner) wirken, ohne dass
  das Menü-Schließ-JS bindet (Einstellungs-Panels bleiben beim Klicken offen);
  der Eintrag-Hover ist als Kanon nachgereicht (Vendor koppelt ihn an sein JS).
  Neue Galerie-Variante in Dropdown Menu (#29) zeigt das Muster. Dazu drei echte
  Flyout-Fixes: Vendor-`[data-popover]` clippt per overflow-x-hidden — Popover
  mit `[data-submenu]` geben den Overflow frei (das Flyout war unsichtbar UND
  unklickbar); Zuklapp-**Gnadenfrist** 300ms (der diagonale Mausweg zum Panel
  verlässt den Eintrag kurz — nachgemessen am 8-Schritt-Pfad) plus unsichtbare
  Hover-Brücke über die 4px-Lücke. Außerdem: Tabellen frieren ihre Höhe nach
  `document.fonts.ready` neu ein — die Fallback-Font-Messung ließ beim Laden
  unten Luft, die erst beim Seitenwechsel verschwand.
- **Data Table (#21): Einstellungs-Menü neu geordnet** (PO): Zahnrad-Icon
  (lucide settings) als EINZIGES Werkzeug neben der Suche; Menüaufbau: Zeile 1
  „Filter zurücksetzen", Zeile 2 „Zeilen pro Seite" als **Rechts-Flyout**
  (neuer Kanon `[data-submenu]`/`[data-submenu-panel]`, öffnet bei Hover/Fokus
  neben dem Auslöser), darunter „Spalten" **im Filter-Combobox-Stil**: Chips der
  sichtbaren Spalten (X blendet aus) über der Spaltenliste mit Haken
  (`data-dt-colpanel`, gleiche wireFilterCombo-Quelle) — inklusive Suchfeld im
  Chips-Feld wie in 18e (tippen filtert die Spaltenliste, Leer-Hinweis); das
  funnel-x-Icon steht ZUSÄTZLICH wieder in der Toolbar (Reset-Anker mehrfach
  verdrahtbar). Der **Zähler** steht
  jetzt in derselben Zeile wie der Seitenwechsler (der springt nicht mehr) und
  zeigt ohne Auswahl die Gesamtzahl („12 Einträge") statt sich auszublenden.
- **Data Table (#21): Vollausbau verfeinert** (PO): **jede Spalte** ist jetzt
  filter- UND sortierbar (Trichter mit Sortieren-Submenü auch an E-Mail/Betrag;
  lange Wertelisten scrollen im Panel); Suche und die zwei Werkzeug-Icons teilen
  sich EINE Zeile dicht über der Tabelle; das **Einstellungs-Icon bündelt alles
  mit Untermenüs** („Spalten" ein/aus + „Zeilen pro Seite" als Menü-Radios — der
  Fußzeilen-Select entfällt; Falle behoben: wireMenuChecks stoppt die
  Capture-Propagation, der Radio-Listener sitzt deshalb am Menü). Der
  **Auswahl-Zähler** ist klein (text-xs), sitzt direkt unter der Tabelle und
  erscheint nur bei Auswahl; die **Zeilen-Checkboxen sind unsichtbar**, bis die
  Zeile gehovert, markiert oder fokussiert ist (Kopf-Checkbox bleibt);
  **Rechtsklick-Aktionen sind im Standard aktiv** (Context Menu um die Tabelle).
  **Doppelrahmen-Fix (i):** die letzte SICHTBARE Zeile verliert ihren
  Unterstrich (der Vendor kannte nur :last-child — bei Pagination/Filter ist die
  letzte sichtbare selten das letzte Kind). Suche mit echten Tastenanschlägen
  verifiziert (funktionierte auch vorher — bei Bedarf hart neu laden).
- **Data Table (#21): Standard = Vollausbau** (PO): a) vereint jetzt alles —
  Suche (umbenannt von „Filtern"), Auswahl (Checkbox + Zeilenklick + Zähler),
  **Mehrspalten-Sortierung** mit stillen Icons (kein Doppelpfeil im Ruhezustand,
  Pfeil erst bei aktiver Sortierung), **Spaltenfilter-Trichter erst bei
  Kopf-Hover** (Kanon; offen/aktiv/fokussiert bleibt sichtbar), im Filter-Panel
  ein **Sortieren-Submenü** (aufsteigend/absteigend/nicht sortieren,
  `data-dt-sortdir` — wirkt auf die Spalte des Panels), oben rechts **nah an der
  Tabelle** Filter-Reset (funnel-x) und ein **Einstellungs-Icon** (Spalten
  ein-/ausblenden), plus nummerierte Pagination mit Zeilen-pro-Seite.
  **Höhenverhalten jetzt Variante:** Standard hält die Tabellengröße, neue
  Variante `data-dt-shrink` lässt sie mit dem Inhalt schrumpfen (eigenes
  Beispiel). Alle Datenbeispiele haben jetzt **12 Einträge** (Zeilenaktionen/
  Rechtsklick bleiben bewusst bei 3 — dort geht es ums Menü); SPOT: alles über
  dieselben `data-dt-*`-Anker, keine Sonderlogik je Beispiel.
- **Spaltenfilter-Popover repariert** (PO 21e/f): `wireTableMenu` fand die
  Popover-Trigger nicht (suchte `aria-haspopup`, Popover-Trigger tragen nur
  `aria-expanded`) — die Panels blieben absolut im `.table-container` und ließen
  ihn scrollen; zudem explodierte das fix positionierte Panel auf Viewport-Breite
  (Vendor `min-w-full` bezieht sich bei `position: fixed` plötzlich auf den
  Viewport → inline neutralisiert). Und: die Panels erben im fetten Spaltenkopf
  das font-bold — `[data-filter-combo]` setzt jetzt `font-normal text-start`,
  abgewählte Einträge stehen normal.
- **Tabellen schrumpfen nicht mehr — Standard** (PO): fehlende Einträge (Filter,
  kurze Seiten) verkleinern die Tabelle nicht mehr — die Höhe des vollen Zustands
  bleibt als min-height eingefroren, nichts schiebt sich (ersetzt den
  margin-Ausgleich, der den Abstand hielt, die Tabelle selbst aber sichtbar
  schrumpfen ließ). **Filter-Combobox jetzt wirklich wie 18e:** die Auswahl
  erscheint als **Chips mit Entfernen-X** im Suchfeld (gleiche Vendor-Klassen
  `.combobox-chip`/`-chip-remove` wie die Multi-Combobox); Chip-X wählt ab und
  filtert die Tabelle mit, Zurücksetzen stellt die Chips wieder her
  (`c22-fc-change`/`c22-fc-refresh`-Ereignisse).
- **Combobox (#18): neue Variante „Als Filter-Dropdown"** (PO): die komplette
  Mehrfachauswahl-Combobox (18e) lebt in EINEM Popover — Trichter-Trigger,
  Suchfeld filtert die Liste, Klick togglet die Auswahl, Leer-Hinweis bei null
  Treffern; kein Dropdown im Dropdown. Kanon `[data-filter-combo]` + `wireFilterCombo`;
  dazu neuer Kanon: **Mehrfachauswahl-Listboxen** (`aria-multiselectable`) markieren
  per Haken statt Füllung (gleiche Linie wie menuitemcheckbox/Checkbox; die
  Combobox selbst behält ihren Vendor-Haken). **Data Table nutzt sie:** die
  Spaltenfilter (e/f) sind jetzt Filter-Comboboxen statt Checkbox-Menüs.
  **Mehrspalten-Sortierung:** sekundäre/tertiäre Schlüssel tragen ²/³ hinter dem
  Pfeil (primär bleibt unmarkiert). **Zurücksetzen (f)** ist ein Icon-Knopf
  (funnel-x) statt Textknopf.
- **Data Table (#21), fünfte Runde** (PO): **Icon-Bug behoben** — `svg.hidden = …`
  ist bei SVG nur eine JS-Expando (`hidden` ist HTMLElement-IDL), die Sortier-Pfeile
  wechselten deshalb nie und die früheren Asserts lasen die eigene Expando zurück;
  jetzt `toggleAttribute` (auch beim Slider-Stummschalter). Beim Sortieren wird aus
  dem Doppelpfeil der Richtungspfeil, Zyklus unsortiert→auf→ab→unsortiert.
  **Neu:** d) Mehrspalten-Sortierung (`data-dt-multisort` — zuletzt geklickt =
  primär, vorige bleiben sekundäre Schlüssel); e) **Spaltenfilter** statt
  Freitextsuche (Trichter-Icon je Spalte, Dropdown mit an-/abhakbaren Werten,
  aktiver Filter zeigt den Pressed-Accent); f) Sortieren & Filter kombiniert
  **mit Zurücksetzen-Knopf** (`data-dt-reset` leert Suche, Filter und
  Sortier-Stapel); h) Zeilenaktionen **per Rechtsklick** (gleiches Menü als
  Context Menu). Zeilenmenüs öffnen jetzt nach unten UND **nach rechts**
  (Start-bündig); die Höhen-/Platzreserve gegen springende Fußzeilen ist
  **Standard für alle Data Tables** (auch beim Filtern), nicht nur bei Pagination.
- **Galerie: Abhängigkeits-Anzeige je Component** (PO): unter jedem Titel steht
  jetzt „nutzt: …" und „genutzt von: …" — abgeleitet aus kuratierten
  Markup-Signaturen (`SIGNATURES` in build.py, ein eindeutiger Marker je
  Component; Icon bewusst ausgenommen, es steckt in fast jedem Partial). Die
  Einträge verlinken auf die jeweilige Sektion.
- **Data Table (#21), vierte Runde** (PO): Sortieren zykliert jetzt
  **unsortiert → auf → ab → unsortiert** (die dritte Stufe stellt die
  Ursprungsreihenfolge wieder her, Icon zurück auf neutral, aria-sort entfällt).
  Neue Varianten **„Mit Filter"** und **„Sortieren & Filter kombiniert"**.
  Zeilenmenüs öffnen wie bei shadcn **unter dem Trigger, Ende-bündig** (Delta 0px
  nachgemessen; data-side="left" bleibt möglich) — die „Flug-Animation von oben"
  ist weg (Koordinaten werden übergangsfrei gesetzt; Breite per offsetWidth
  statt Rect, das die Scale-Öffnungsanimation verfälschte). **Zellpolster auf den
  Vendor-Kanon normalisiert** (SPOT): 120 von Hand wiederholte `px-3 py-2`/`px-2
  py-2` entfernt — Data Table nutzt jetzt dieselben shadcn-Zellmaße wie das
  Table-Primitiv (th `px-2 h-10`, td `p-2`); Sonderfälle (Checkbox-Spalte,
  Sortier-Köpfe) bleiben explizit.
- **Audit-Runde (autonom):** Galerie-Linie „keine RTL-Demos außerhalb von
  Direction" ist jetzt **mechanisch geprüft** (Hygiene-Regel 13); die letzte
  verbliebene RTL-Demo (Textarea) ist entfernt. Konsolen-Sweep über die ganze
  Galerie (Laden + 51 Trigger auf/zu): null Fehler/Warnungen; keine doppelten
  IDs über alle Partials. Sheet-Restverweis in einem CSS-Kommentar bereinigt,
  veraltete Galerie-Nummer in CLAUDE.md neutralisiert.
- **Data Table (#21), dritte Runde** (PO): **Dropdown-/Scrollbalken-Ursache
  gefunden** — schon die GESCHLOSSENEN Popover (opacity-0, absolut positioniert)
  blähten den Scrollbereich des `.table-container` auf: dauerhafter vertikaler
  Scrollbalken, der beim Öffnen sprang, und geclippte Menüs. Neuer Ansatz
  `wireTableMenu`: Popover in Tabellen sind ab Verdrahtung `position: fixed`
  (raus aus dem Container-Fluss), beim Öffnen kommen die Viewport-Koordinaten
  (data-side="left" links neben den Trigger, sonst darunter, an den Viewport
  geklemmt) — Container bleibt durchgehend scrollbar, nichts springt; die
  Overflow-Umschalt-Regel ist ersetzt. **Sortierte Spalte sichtbar** (c): der
  aktive Spaltenkopf trägt den Accent-Zustand, nicht nur den Pfeil. **Tabelle
  endet am letzten Eintrag** (e): statt den Rahmen auf volle Seitenhöhe zu
  ziehen, endet die Tabelle mit der letzten Zeile — der Platz der vollen Seite
  bleibt als margin-bottom reserviert, die Fußzeile steht fest.
- **Data Table (#21), zweite Runde** (PO): Auswahl per **Zeilenklick ist Standard**
  (Klick irgendwo auf der Zeile togglet; Bedienelemente bleiben unberührt,
  Zeiger-Cursor auf den Zeilen) + neue Variante „Auswahl per Zeilenklick" ohne
  Checkbox-Spalte (`data-dt-rowselect`, Zähler zählt `data-state`). Die
  Auswahlspalte ist schmal (`w-px`, pe-1) — die Folgespalte beginnt direkt.
  Pagination hält die **Tabellenhöhe stabil** (volle Seitenhöhe wird als minHeight
  eingefroren — die Fußzeile springt auf kürzeren Seiten nicht mehr hoch). Die
  Overflow-Freigabe des `.table-container` greift jetzt für alle Popover-Arten
  (`aria-expanded` ODER offenes `data-popover`).
- **Data Table (#21) funktional + fette Köpfe + Dropdown-Fix** (PO): neues
  `wireDataTable` (c22.js) macht die komponierten Muster echt — Filter siebt
  Zeilen, Zeilenauswahl pflegt `data-state=selected`, Zähler und
  Alle-auswählen-Checkbox, das Spalten-Menü blendet Spalten ein/aus
  (`data-dt-col`), Spaltenköpfe sortieren zyklisch auf/ab (`data-dt-sort=
  "text|number|date"`, aria-sort am `th`, Icon-Trio folgt), und die Pagination
  paginiert wirklich (12 Demo-Zeilen, Zeilen-pro-Seite-Select 5/10/20,
  nummerierte Knöpfe generiert, Rand-Knöpfe disabled). Spaltenbeschriftungen
  jetzt fett (font-bold, auch in den Sortier-Buttons). Kanon-Fix:
  `.table-container` (overflow-x-auto) kappte offene Dropdowns — solange ein
  Menü darin offen ist (`:has([aria-expanded='true'])`), wird der Overflow
  freigegeben.
- **Table (#56) / Data Table (#21) ausgedünnt** (PO-Entscheid: kein Merge — Primitiv
  vs. Komposition, wie Bubble/Message): die deckungsgleichen Doppel-Beispiele sind
  raus — „Einfache Tabelle (nur Lesen, mit Caption)" aus Data Table (= Table a),
  „Mit Zeilenaktionen" aus Table (Interaktion gehört in die Komposition, bleibt
  Data Table c). Kopfkommentare verweisen jetzt gegenseitig.
- **Switch (#55): Pille exakt mittig + Variante „Switch am Zellenanfang"** (PO):
  Der Vendor-Track ist `1.15rem` = 18.4px hoch — der 0.4px-Bruchteil verteilt sich
  beim Pixel-Snapping ungleich, die 16px-Pille hing sichtbar außermittig
  (nachgemessen 9/17 Achtel-Pixel oben/unten). Kanon-Fix: 18px Track ⇒ 16px
  Innenhöhe = exakt Pillenhöhe, jetzt 11/11. Neue Karten-Variante mit dem Switch
  am Zeilenanfang (Text rechts daneben), als Ergänzung zu „Switch am Zeilenende".
- **Progress (#45): Ring-Variante im Spinner-Stil** (PO): neuer Kanon
  `.progress-ring` — ein Ring, der sich ab 12 Uhr im Uhrzeigersinn füllt
  (conic-gradient primary/muted, per Radial-Maske zum Ring gestanzt; Dicke =
  Balkenhöhe h-1.5). Wert über `--progress` wie bei `.progress-surface`, Größe per
  `size-*`, Statusfarben über `data-variant` (gleiche Rollen wie Balken/Slider);
  Beispiel mit zentriertem Prozentwert im Ring. **Attachment (#5d)**: neue
  Zustand-Zeile „Fortschrittsring" — der Ring sitzt in der `.item-media`-Kachel,
  wo sonst der Spinner dreht (Kontext-Kanon: Icon-Maßstab size-5, Ringdicke 3px,
  Rest-Track in Hintergrundfarbe — muted wäre auf der muted-Kachel unsichtbar),
  mit Prozent/Größen-Angabe und Abbrechen/Stopp-Aktionen wie die Nachbarzeilen.
- **Toast (#60): Alert als Design-Vorlage** (PO): Toasts sprechen jetzt dieselbe
  Status-Sprache wie Alert/Badge — die Kategorie-Icons bekommen die Status-Token
  (`success`/`warning`/`info`, error = `destructive`-Rolle); vorher färbte
  `data-category` im Vendor NICHTS, Erfolg/Fehler/Warnung sahen farblich identisch
  aus. **Zusatz-Variante `data-variant="mono"`**: alles einfarbig, nur das
  Fehler-Icon bleibt rot (exakt Alerts Schema; „mono" neu im Varianten-Vokabular
  als Nicht-Farb-Ausführung). **Anatomie = Alert:** das Icon sitzt oben links neben
  dem Titel (Grid, translate-y-0.5) statt vertikal mittig; Aktions-Spalte bleibt
  rechts. **Hintergrund-Variationen:** `data-variant="tinted"` = getönter
  Status-Hintergrund (gleiches Muster wie `.alert[data-variant='warning']`:
  `border-<rolle>/40` + `bg-<rolle>/10`), `data-variant="ghost"` = ohne
  Hintergrund. **Geteilte Größenleiter:** Standard-Toast = S (13px),
  `data-size="lg"` = EXAKT die Alert-Maße (text-sm, px-4 py-3, Icon size-4 —
  nachgemessen identisch), `sm` = kompakte Stufe darunter. Da das Vendor-JS das
  Toast-Markup generiert, stempelt der Galerie-Helfer `c22Toast()` Variante/Größe
  auf den erzeugten Toast — kein Vendor-Eingriff. Nebenbei-Fix: das
  Aktion-Beispiel übergab `action` ohne `href`/`onclick` — der Vendor rendert den
  Knopf dann gar nicht, es erschien nur „Später".
- **Slider (#53) bedienfreundlicher**: Zeiger-Cursor auf dem ganzen Regler und der
  Hover-Ring des Griffs zündet beim Hover irgendwo auf dem Slider (Kanon-Regel;
  Vendor löste ihn nur auf dem Thumb-Pseudo selbst aus). **Neue Variante
  „Mit Stummschalter"** (`data-mute` + `wireMute`): der Knopf setzt den Füllstand
  auf die Track-Hintergrundfarbe (`data-muted` — Track wirkt leer, kein Ausgrauen,
  bleibt bedienbar) und tauscht auf das Durchgestrichen-Icon; Klick/Ziehen im
  Regler entstummt wieder. **Vier shadcn-Varianten nachgebaut, die Basecoat bewusst
  auslässt:** „Bereich" (zwei Griffe) und „Mehrfach" (drei Griffe) über den neuen
  Kanon `[data-slider-multi]` — native Range-Inputs deckungsgleich gestapelt, nur
  die Griffe nehmen Zeiger-Events an, die Hülle malt die Füllung zwischen kleinstem
  und größtem Wert (`wireMultiSlider` klemmt Griffe an ihre Nachbarn). Track-Klick
  springt wie beim einfachen Slider: der DICHTESTE Griff springt an die Klickstelle
  und bleibt bei gehaltener Maus gegriffen (Pointer-Capture auf der Hülle; bei
  übereinanderliegenden Griffen gewinnt der in Klickrichtung), Zeiger-Cursor auch
  auf dem Track, und beim Track-Hover zeigt der dichteste Griff den Hover-Ring
  (`data-hover` — kündigt an, wen ein Klick greifen würde);
  „Vertikal" (`data-orientation="vertical"`, natives Element via `writing-mode:
  vertical-rl` + `direction: rtl` → min unten, Füllung nach oben, Griff-Querversatz
  über die Block-Achse); „Gesteuert" (Bereich + Live-`<output>`, Wert von außen
  gelesen/gesetzt). **Nach Basecoat nachgezogen:** eigenes
  „Deaktiviert"-Beispiel (stand nur im Formularfeld-Beispiel) und die
  Wertanzeige (b) auf das Basecoat-Markup (`label`-Klasse + `grid gap-1` statt
  Roh-Utilities). **Skala-Kanon
  `[data-slider-scale]`**: Beschriftungen sitzen mittig unter ihrem Ankerpunkt
  (Position `--p` = value/max, rechnet den Thumb-Versatz ein — mit justify-between
  saßen die mittleren Werte links vom Anker). RTL-Demo entfernt (Galerie-Linie).
- **Separator (#50): drei neue Varianten nach shadcn-Base** — „Vertikal" (eigenes
  Beispiel), „Menü" (vertikale Linien zwischen mehrzeiligen Einträgen) und „Liste"
  (horizontale Linien zwischen `dl`-Zeilen); „Standard" zeigt jetzt rein horizontal
  zwei Textblöcke (die Vertikal-Zeile ist ins eigene Beispiel gewandert). Dabei Kanon-Fix: der Preflight setzt
  `hr { height: 0; border-top: 1px }` — die explizite Höhe schaltete
  `align-self: stretch` ab, vertikale Separatoren kollabierten in auto-hohen
  Flex-Zeilen auf den 1px-Border. `.separator[data-orientation='vertical']` ist
  jetzt wie im shadcn-Base-Original `w-px self-stretch` (+ `h-auto border-none`
  gegen den Preflight) statt `h-full` — füllt damit auch Zeilen ohne feste Höhe;
  die Werkzeugleisten-Linie behält ihre `h-5!`-Kappung (`self-center`).
- **Message-Fußzeile: Aktions-Elemente erst bei Hover** (SPOT): Kopieren und React-Knopf
  in `data-reactions`-Fußzeilen erscheinen erst beim Hover der Blase oder der Fußzeile
  (Deckkraft statt display — die Chips springen nicht); **Reaktions-Chips bleiben immer
  sichtbar**. Der Blasen-Chevron bekommt einen **großzügigen Halo in Blasenfarbe** —
  als Radial-Verlauf INNERHALB der Knopf-Box (`--bubble-bg` je Variante) statt
  box-shadow, damit er geometrisch nie über die Blase hinausläuft; die Blase hält zur
  Chevron-Seite etwas mehr Textabstand (24px, beidseitig symmetrisch), und der
  Ghost-Hover-Schleier ist auf dem Chevron-Knopf aus — Highlight kommt allein vom
  Chevron selbst (60 % → 100 %).
  **Reaktions-Zähler:** bei EINER Reaktion nur das Emoji, die Zahl erscheint ab zwei
  (`wireReactions` blendet den Zähler um, auch bei bestehenden Chips).
- **Message-Nachschliff:** Chevron-Knopf erbt die Blasen-Textfarbe auch beim Hover (der
  Ghost-Hover färbte sonst auf accent-foreground — schwarz auf dunkler Blase); die
  Fußzeile spannt in der Blasen-Spalte die **volle Blasenbreite** (Hover-Fläche zum
  Einblenden = ganze Breite; d/e beidseitig in `data-bubble-col`); der Datei-Anhang (f)
  hat einen **Download-Knopf**.
- **Scroll Area (#48) + Select (#49) auf den Scrollbar-Kanon** (SPOT-Fund): beide nutzten
  Basecoats `.scrollbar-sm` direkt statt des Kanons `.scrollbar` + `data-size="sm"`
  (Scrollbar #67) — vereinheitlicht. **Neue Kanon-Größe `data-size="thin"` (4px)**:
  48 zeigt sie als eigene Variante neben dem wiederhergestellten „Kompakt" (sm), das
  Kanon-Zuhause #67 führt sie ebenfalls (Firefox-Abbildung auf `scrollbar-width: thin`).
  RTL-Beispiele in beiden entfernt (Galerie-Linie).
- **Select (#49): der Trigger füllt die Hülle** — Vendor setzte `width: fit-content`
  (Knopfbreite folgte der Beschriftung, Position/Panel wirkten dagegen beliebig); jetzt
  bestimmt der `.select`-Container Knopf UND Panel gemeinsam, wie bei Input/Native
  Select (`.select:not(select) > button { w-full }`). Die Beispielhüllen waren mit
  `max-w-xs` (320px) überbreit — kompakte Demobreiten (w-48, Zeitzonen w-64;
  Formularfeld-Beispiele bleiben bewusst in voller Feldbreite).
- **Select (#49): Größen als S/M/L** — neue `data-size="lg"`-Ausführung (h-10, C22-Regel;
  der Vendor kennt nur Standard/sm), Reihenfolge Klein · Standard · Groß in einer Zeile.
  Das Zustände-Beispiel (e) tanzte aus der Reihe (`w-full`-Kinder rissen das Flex-Raster
  auseinander und klebten links) — feste Breiten, sauber zentriert.
- **Resizable (#47): Trennlinien-Varianten im shadcn-Stil** — `data-resize-handle`
  zwischen zwei Panels mit schlankem, dickerem Griff (`data-resize-grip`, 6×32px-Pill)
  in der Mitte. **Standard: nur der Griff zieht** (PO); die Variante
  `data-resize-handle="line"` zieht an der ganzen Linie (unsichtbar verbreiterte
  Greif-Fläche). Neue Verdrahtung `wireResizeHandle` (Pointer-Capture, ändert die
  flex-basis des Panels davor; Grenzen = dessen min-/max-Klassen, vertikal via
  flex-col automatisch). „Drei Panels" und „Verschachtelt" laufen jetzt ebenfalls über
  die Standard-Trennlinien (der innere Quer-Teiler via `aria-orientation="horizontal"`
  — der Kanon kann beide Ausrichtungen); das native Vertikal-Beispiel ist raus, ein
  CSS-`resize`-Beispiel bleibt als „Nativ"-Alternative.
- **Labels zeigen die Zeigehand** (PO 46a): `label[for]` und Labels mit eingebettetem
  (nicht deaktiviertem) Eingabefeld sind im Cursor-Kanon.
- **Popover (#44) nach der Basecoat-Quelle vervollständigt:** Standard (Titel +
  Beschreibung, w-72), **Ausrichtungs-Trio** (`data-align` start/center/end, w-56),
  **alle sechs Seiten** (`data-side` top/right/bottom/left/inline-start/inline-end,
  w-40), Formular mit vier Maß-Feldern; die Praxis-Beispiele Aktionen (align end)
  und Profilkarte (side right) bleiben. RTL nach Galerie-Linie ausgelassen.
- **42c:** geöffnete Untermenü-Chevrons zeigen nach **links** (zum Panel hin: zu = −90°,
  offen = 90°) statt nach unten.
- **Progress (#45):** RTL-Beispiel entfernt (Galerie-Linie).
- **Navigation Menu (#42) neu geschnitten:** a) **Standard ohne Container** — alle vier
  Menü-Bauformen in einer Leiste (Produkte einspaltig · Komponenten zweispaltig mit
  **unabhängigen Kartenhöhen** [zwei flex-Spalten im Grid statt ausgerichteter
  Grid-Zeilen, gemischt 1–3-zeilige Beschreibungen nach der shadcn-Vorlage] · Erkunden
  mit Bild · Lösungen als **horizontale Icon-Zeilen** mit 40px-Icon-Box) plus aktive
  Seite ohne Unterstrich; b) **mit Container und Unterstrich** (aktive Seite);
  c) **Vertikal ohne Container** mit aktiver Zeile und ALLEN Bauformen aus a
  (Untermenüs öffnen per `data-side="right"`). `data-rich` erzwingt `text-start`
  (der Beispiel-Wrapper vererbte sonst Zentrierung in mehrzeilige Beschreibungen).
- **Navigation Menu (#42) entschlackt:** neuer Kanon `data-rich` für mehrzeilige
  Menü-Einträge (Titel + Beschreibung, Icon-Grid, Bild-Karte) — ersetzt die
  `flex-col!`-Utility-Ketten aus der Vor-Layer-Entmachtungs-Zeit; einheitliches
  Abstands-Raster (py-2, gap-0.5, gemessen identisch über alle Einträge),
  **Beschreibungen dürfen mehrzeilig umbrechen** (der abgeschnittene Text unterm Bild
  ist damit vollständig) und **Link-Menü-Einträge zeigen die Zeigehand**
  (`a[role="menuitem"]` im Cursor-Kanon — der Vendor erzwang cursor:default).

- **Tippt-Indikator: Standard = gefüllte Punkte** in Seiten-Punkt-Größe (8px), sanft
  pulsierend; `data-typing="bounce"` = hüpfend, `"pulse"` = stark pulsierend. Dabei den
  9-vs-39-Unterschied (Ovale vs. Kreise) gefixt: die Punkte sind Flex-Kinder und wurden
  ohne `shrink-0` im schmalen Container horizontal gequetscht — jetzt im SPOT quetschfest. **Chronologie-Kanon:** der Verlauf liest sich von
  oben nach unten, die neueste Nachricht steht unten — Tippen daher immer als unterste
  Zeile (Status-Beispiel entsprechend umsortiert); die Blasen-Spitze zeigt weiterhin
  nach oben zum Absender.
- **Fußzeilen-Kanon für Nachrichten** (PO): erlaubte Aktionen sind Kopieren · Antworten ·
  Reagieren („+"/React-Knopf mit Schnellauswahl 👍 ❤️ 🎉) · Info · Löschen, plus
  „Erneut senden" nur bei Fehlschlag. **Zuordnung:** das Gegenüber bekommt Antworten ·
  Kopieren · Info (+ Reagieren), die eigene Seite Kopieren · Info · Löschen. Beispiele
  c–e folgen dem Kanon **beidseitig**: c) Aktionszeile bei Hover, d) Reaktions-Chips
  beidseitig immer sichtbar, e) **neu: Chevron-Menü AUF der Blase** — der Trigger liegt
  als Overlay über dem Inhalt (`data-bubble-menu`, SPOT: kein reservierter Platz), beim
  Gegenüber rechts oben, bei mir links oben; er erscheint beim Hover der Blase und wächst
  dabei deutlich auf (20px-Chevron, Scale 0.75 → 1.1). Menü-Inhalt Antworten/Info bzw.
  Info/Löschen (destruktiv, entfernt die Nachricht — `data-message-delete`, neue
  Verdrahtung). **Kopieren + React-Knopf sind dauerhaft sichtbar** (Größe = SPOT mit c,
  icon-sm; von außen 6px eingerückt), Fußzeilen-Reihenfolge auf BEIDEN Seiten gleich und
  links-nach-rechts: Kopieren · Reagieren · Chips. **Reaktions-Chips landen immer rechts
  vom React-Knopf** (auch neu hinzugefügte — `wireReactions` hängt ans Ende statt vor
  das „+"; d entsprechend umgestellt). Die Absender-Fußzeile ist **linksbündig an der
  Blasenkante** (neue SPOT-Spalte `data-bubble-col`; die 80%-Breitenbremse wandert dabei
  von der Blase auf die Spalte, sonst ragt die Fußzeile links raus). Chevron-Kontrast:
  Ruhe 60 % Deckkraft, beim Hover des Knopfs 100 % — auch auf der dunklen Primary-Blase
  klar sichtbar.
- **Bubble (#9) und Message (#39) sauber getrennt** (PO): Bubble ist jetzt das reine
  **Primitiv** (Form, Varianten, Gruppierung, Ghost, Tippt — 5 Beispiele); **Reaktionen
  und Fehlgeschlagen sind zu Message umgezogen**, denn sie sind Fußzeilen einer
  Nachricht, keine Eigenschaft der Blase.
- **Message hat jetzt EINE kanonische Zeilen-Anatomie** (`.message` in components.css,
  SPOT): Avatar oben verankert · `<header>` mit Name + `<time>` **immer oben** (beim
  Absender per `data-align="end"` gespiegelt) · Inhalt (`.bubble`/`.bubble-group`/
  `data-typing`) · `<footer>` als **einziger Fuß-Slot** für Status ODER Aktionen
  (`data-message-actions`) ODER Reaktionen (`data-reactions`). Alle Beispiele füllen
  nur noch Slots — die früheren Streuungen (Zeit mal oben/mal unten, wechselnde
  Flex-Ketten) sind strukturell unmöglich. Aktionszeilen blenden bei
  `.message:hover`/Fokus ein.

- **Pagination (#43) entschlackt:** „Am Rand ausgegraut" und „Mit Eingabe der Seitenzahl"
  entfernt — beides ist seit der Fensterlogik redundant (Standard graut am Rand
  automatisch aus; die Sprung-Variante hat das Eingabefeld). Übrig: Standard · Kompakt ·
  Sprung+Eingabe · Rand ausgeblendet · Punkte mit Knöpfen · Punkte s/m/l · Einfach.
- **Sprechblasen-Spitze zeigt jetzt nach OBEN** (Bubble #9 + Message #39, ein Kanon in
  components.css): fast komplett spitz (2px statt 4px), sitzt an der dem Absender
  zugewandten oberen Ecke; in `.bubble-group` behält nur die **oberste** Blase die
  Spitze (vorher unten/letzte). MessageGroup verankert den Avatar passend oben.
- **Tippt-Indikator ist SPOT** (`data-typing` auf `.bubble`, drei leere `<span>`):
  zwei Ausführungen mit kräftigerer eigener Animation — Standard hüpfend (Überhöhung +
  Aufhellen), `data-typing="pulse"` pulsierend (Größe + Deckkraft). Beide als Varianten
  bei Bubble 9g; Message 39e nutzt dasselbe Markup.
- **Message-Anhänge (39d) sind echte `.bubble`** (vorher handgerollte Divs ohne
  Ecken-Kanon) — Bild- und Datei-Anhang bekommen damit automatisch Spitze und Varianten.
- **Message-Aktionszeile ist SPOT** (`[data-message-actions]`): Hover-/Fokus-Einblendung
  aus einer Regel statt kopierter Utility-Ketten. **39c ist funktional:** Kopieren
  kopiert den Blasentext (`data-copy` + `data-copy-scope`, mit Haken-Feedback),
  Gut/Schlecht sind ein gegenseitig ausschließendes `aria-pressed`-Paar
  (`data-feedback`, neue Verdrahtung `wireFeedback`).

- **Pagination (#43) um vier Varianten erweitert:** Seitenzahl **eintippbar** (Zurück ·
  „Seite [Feld] von 12" · Weiter), **Punkte mit Richtungsknöpfen** (erste Seite, Zurück
  ausgegraut), **nur Punkte** in drei Größen (`data-size="sm"`/Standard/`"lg"`) und
  **Randfall „ausgeblendet"** — der Zurück-Knopf ist per `invisible` versteckt statt
  ausgegraut, der Platz bleibt reserviert (nichts springt).
- **Pagination ist jetzt funktional** (`wirePagination` in c22.js, Verdrahtung über
  `data-pagination`): Zahl-Listen laufen über die **Standard-Fensterlogik mit IMMER
  7 Elementen** — bis Seite 4 `1 2 3 4 5 … n`, ab n−3 gespiegelt, dazwischen
  `1 … i−1 i i+1 … n`; bei n ≤ 7 alle (Zahl-/Ellipsen-Knöpfe werden je Stand aus den
  Markup-Vorlagen neu erzeugt, die Ellipse ist ein typografisches „…" auf der
  Grundlinie statt des mittigen Icon-Punkte-Trios), Punkte wechseln die Seite,
  Richtungs-/Sprungknöpfe werden an ihren Chevron-Icons erkannt (±1 bzw. Anfang/Ende),
  Zahlenfeld und „Seite X von Y"-Zähler werden mitgepflegt (Eingabe klemmt auf 1…max).
  **Randverhalten an beiden Enden:** Knöpfe grauen aus — Links per `aria-disabled`
  (neue SPOT-Regel `.btn[aria-disabled='true']`, Links können kein `disabled` tragen) —
  bzw. ein anfangs unsichtbarer Knopf blendet sich aus/ein. Die Sprung-Variante (c)
  zeigt die Seitenzahl jetzt als **echtes Eingabefeld** (vorher ein Knopf, der wie ein
  Input aussah — Klick tat nichts). Das Seitenzahl-Feld ist schmaler (w-12).
- **Menü-Checkboxen/-Radios schalten um statt zu schließen** (`wireMenuChecks`, PO 38c):
  ein Klick auf `menuitemcheckbox`/`menuitemradio` togglet `aria-checked` (Radio räumt
  seine Gruppe) und lässt das Menü offen — Basecoats Schließ-Handler sieht den Klick
  nicht mehr (Capture-Phase). Normale Einträge schließen weiter. Menubar 38c nutzt
  jetzt den Indikator-Kanon (`data-mark="indicator"` — Haken/Punkt statt
  Hintergrund-Füllung, wie Dropdown 26c/d).
- **Punkt-Kanon verschmolzen (SPOT):** Carousel- und Pagination-Punkte teilen EINE Regel;
  der sichtbare Punkt ist jetzt ein `::before` im Zentrum eines **größeren, aneinander
  anschließenden Klickbereichs** (Punkt-Container ohne gap, Pitch = Knopfbreite; Standard
  8px Punkt / 16px Klick, sm 6/12, lg 12/24). Beim Carousel pixelgenau ohne optische
  Änderung verifiziert (Punktmitten identisch), Overlay-Punkte samt Schatten umgezogen.

- **Kalender (#12) neue Variante `data-clearable`:** ein „Löschen"-Knopf neben „Heute"
  entfernt die Auswahl (feuert `c22:calendar-change` mit `selected: null`; der Datums-Input
  leert dann sein Feld).
- **C22-Datumsfeld (31a):** Kalender-Icon rechts im Feld, das Kalender-Panel öffnet in
  **Eigenbreite** statt Feldbreite (`min-w-0` gegen Vendors `min-w-full`), und der Kalender
  ist `data-clearable`.
- **Suchfelder:** WebKits nativer Lösch-Knopf ist abgeschaltet — das C22-Lösch-X ist der
  Kanon (31b zeigte sonst zwei X).
- **Datums-Input:** das Kalender-Icon zeigt die Zeigehand und öffnet den Kalender (die
  Feld-Hülle zählt als Feldfläche, kein Außenklick mehr); **eine Datumswahl schließt den
  Kalender** — „Heute", Blättern und „Löschen" halten ihn offen. Gilt für alle
  `data-date-input`-Felder (31a, Date Picker e/h).
- **Marker (#37) ist jetzt eine echte SPOT-Component `.marker`** (Vorbild shadcn Base
  „Marker"): vorher waren alle Varianten rohe Utility-Ketten im Markup. Neu in
  components.css — Grundzeile (Icon-Größe aus der Klasse, wie bei `.btn`),
  `data-variant="bordered"` (Unterstrich), `data-variant="separator"` (zentriertes Label,
  Linien als `::before`/`::after` statt Span-Hack), `a.marker`/`button.marker` polymorph
  klickbar (Hover hebt Text + unterstreicht). Beispiele nach der shadcn-Demo aufgebaut:
  a) ist ein **komponierter Konversationsverlauf** (Branch-Wechsel · „Denkt nach …" mit
  Spinner/Shimmer · Trennlinie „Unterhaltung komprimiert" · „4 Dateien durchsucht"),
  dazu **Gestapelt** (`flex-col`, Icon über dem Inhalt — „Synchronisierung abgeschlossen"),
  Rahmen 3-zeilig, drei Trennlinien-Label, zwei Ladezustände, Link + Button. Der **Link**
  trägt seinen Unterstrich dauerhaft (Link-Konvention wie in der Quelle), der Button bleibt
  ohne; beide heben beim Hover die Textfarbe. Der **Stapel-Abstand ist SPOT**:
  `.marker + .marker` (48px) in components.css statt gap-Utilities im Markup,
  einheitlich für alle Varianten inklusive der gerahmten Zeilen.
  Vokabular um den Strukturwert `separator` erweitert (tests/test_conventions.py).
- **Native Select (#41):** RTL-Beispiel entfernt (gleiche Linie wie Item/Label); alle
  6 Basecoat-Quell-Varianten sind abgedeckt, dazu Feld- und Input-Gruppen-Einbau.
- **Label (#36):** RTL-Beispiel entfernt (Linie wie bei Item — für die deutsche Galerie ohne
  Mehrwert); das **schwebende Label** (`.field[data-float]`) ist von Field (#28) hierher
  umgezogen — es ist eine Label-Bauform, die CSS-Regel bleibt unverändert in components.css.
- **Kbd Sondertasten (35b) erweitert:** Umschalt (⇧ arrow-big-up), Windows-Taste (grid-2x2),
  Befehlstaste ⌘ (command), Optionstaste ⌥ (option) und „Entf" ergänzt.
- **Tastengruppen-Kanon `.kbd-group` (#35, SPOT):** Kombinationen benachbarter Tasten haben
  jetzt überall EINEN Abstand (4px, wie die Kürzelspalten der Menüs) — vorher streuten
  Sondertasten-Reihe und Eingabefeld-Span auf 8px (Vendor). „+"-Kombinationen rücken mit
  `data-join="plus"` enger zusammen (2px). Umgestellt: Kbd a–d, Input Group (kbd-Variante),
  Empty (Suchfeld).
- **Item (#34) mit allen Basecoat-Quell-Varianten vervollständigt** (basecoatui.com/components/item):
  neu sind Verifizierungs-Link (`a.item` klein mit Icon + Chevron), **Avatar-Gruppe**
  (`.avatar-group` in `figure`), **Medienliste** (Vorschaubild in `figure`, zweite `section`
  rechtsbündig für die Dauer), externer Link (`target="_blank"` + external-link-Icon) und
  **Item im Dropdown-Menü** (`span.item border-0 p-0 shadow-none` in `role="menuitem"`).
  Bewusst ausgelassen: die RTL-Demos der Quelle (arabische Beispiele — für die deutsche
  Galerie ohne Mehrwert). Vorgangsstatus (j): „Läuft"-Badge mit Spinner, „Fertig" mit
  Haken; `header`/`footer` grenzen sich per Trennlinie (`border-b`/`border-t`) vom
  Inhalt ab.
- **Input OTP (#33) ist jetzt interaktiv** (`wireOtp` in c22.js, SPOT über `.input-otp-slot`):
  Tippen springt automatisch ins nächste Feld; Backspace leert ein gefülltes Feld und
  bleibt dort (die nächste Eingabe gehört in die frei gewordene Stelle), erst in einem
  leeren Feld springt es zurück und leert das vorige. Fokus markiert den Inhalt — Tippen in ein
  beschriebenes Feld **überschreibt** den Wert. Zeichenfilter aus dem `pattern`-Attribut
  (Buchstaben prallen an Ziffern-Slots ab), Pfeiltasten navigieren, Einfügen verteilt den
  Code ab dem fokussierten Feld.
- **Input Group Suche mit Ergebnisanzahl (32b):** das Lösch-X steht jetzt **links** der
  Ergebnisanzahl, mit Abstand zum Zähler. Der Kanten-Kanon (Klickbereich wächst nach links) greift dabei nur noch
  für Icon-Knöpfe, die tatsächlich das letzte Element am Feldrand sind — mittige Knöpfe
  bleiben symmetrisch.

### Changed — Feinschliff-Runde 3 (PO)

- **Datumsfeld (31a):** das native `type="date"` ist ein geschlossenes Browser-Widget
  (Schatten-DOM-Segmente, verhält sich als EIN Block) — es zeigt jetzt den **Text-Cursor**;
  daneben steht ein **C22-Nachbau** aus Textfeld + C22-Kalender (`data-date-input` mit
  Monat/Jahr-Dropdown): tippen inklusive Vervollständigung, Kalender-Klick schreibt zurück.
- **Lösch-X auch in 31b** (Suche mit Icon, relative-Bauform): sichtbar sobald Text im Feld
  steht — **unabhängig vom Fokus** —, Klick leert und fokussiert; die geteilte Regel deckt
  jetzt `.input-group` und `.relative` ab.

### Changed — Feinschliff-Runde 2 (PO)

- 32h: In Aktionsgruppen (mehrere Icons) wächst der Klickbereich NICHT nach links — die
  Gruppe bleibt kompakt, nur der letzte Knopf trägt die Glyphen-Kante zum Rand.
- 31a: Cursor-Regel fürs native Kalender-Symbol zurückgenommen (Reset auf vorher).
- 32b: **Lösch-X** erscheint, sobald Text im Feld steht (`data-clear` + `:placeholder-shown`);
  Klick leert und fokussiert das Feld.
- 32d: Klick auf ein Text-Präfix/-Suffix fokussiert das Feld (Affixe gehören optisch zur
  Feldfläche, Text-Cursor inklusive) — gilt für alle input-groups.
- 32k: Senden-Knopf in Primärfarbe.

### Changed — Feinschliff-Runde (PO)

- Kontextmenü e): Untermenü-Schließverzögerung 300 → **400 ms**.
- Data Table: markierte Zeilen hovern mit **halbem** Schleier (vom Token abgeleitet — voll
  war zu kräftig).
- Uhr (22c): unmarkierte Kappen hovern per Schleier — accent ging auf dem muted-Zifferblatt
  farblich unter.
- Stepper (22d): **Durchschreiben** — zwei Stunden-Ziffern springen automatisch ins
  Minutenfeld (Inhalt vorgewählt, „0745" läuft in einem Zug durch); Rückwärtslöschen läuft
  vom leeren Minutenfeld ins Stundenfeld weiter.
- Affix-Strippen (32d) erst beim **Verlassen** des Feldes (change) — live wirkte es, als
  verschwänden Zeichen beim Tippen.
- **Knöpfe im input-group malten beim Hovern einen hellen Rahmen** zum Container: `.btn`
  clippt seinen Hintergrund auf die padding-box und trägt einen transparenten 1px-Rahmen —
  im Gruppenkontext jetzt `background-clip: border-box` (31e, 32h u. a.).
- Datumsfeld (31a): das native Kalender-Symbol zeigt den Zeiger-Cursor.
- Passwort-Auge (32f): **Standard zeigt nur, solange gedrückt wird** (Guckloch);
  `data-password-toggle="toggle"` ist die Klick-Toggle-Variante — beide im Beispiel.
- Spinner im Feld (32i) auf `size-8` (32 px — füllt die Feldzeile, kanonische lg-Stufe aus #62).
- Icon-Knöpfe im input-group (32f/g/h) einheitlich auf `data-size="icon-sm"` — dieselbe
  Größe wie der Kalender-Knopf des Date Pickers (SPOT für Feld-Icon-Knöpfe).
- **Rand-Icon-Knöpfe folgen dem optischen Ausrichtungs-Kanon** (PO): die Glyphe sitzt auf
  der Textkante des Feldes (pe-2.5 = Input-Padding, vorher klebte sie ~3 px am Rand), der
  Klickbereich wächst unsichtbar nach links (~40 px breit) und bleibt bündig bis zur Kante —
  auch für den letzten Knopf in Aktionsgruppen und die Zahl-Stepper. Der Lade-Spinner rückt
  auf dieselbe Kante.
- Textarea-Fußzeile (32k): der Zähler sitzt direkt links neben dem Senden-Knopf.

### Changed — Review-Runde: Kontextmenü, Data Table, Uhr, Input-Group-Paket (PO)

- **Kontextmenü:** d) Checkboxen & Radiogruppe nutzt wieder Haken-/Punkt-Indikatoren
  (`data-mark="indicator"`); e) das Hover-Untermenü schließt mit 300 ms Verzögerung
  (Diagonalweg zum Untermenü klappte sofort zu), Öffnen bleibt verzögerungsfrei.
- **Data Table (21):** markierte Zeilen (`data-state="selected"`) hovern per Schleier
  (muted über muted war stumm).
- **Date Picker Uhr (22c):** die markierte Kappe trägt `aria-pressed` und hovert per
  inversem Schleier. **Stepper (22d):** Stunden/Minuten sind echte Eingabefelder — Uhrzeit
  eintippbar (Ziffernfilter, Grenzwerte 23/59, Normalisierung beim Verlassen), die
  Hoch/Runter-Knöpfe arbeiten weiter.
- **Input Group (32):** c/k) Kopfzeilen-Label in primary, Fußzeilen-Zähler klein (text-xs);
  d) Text-Präfixe starten auf der Textkante UND das Feld streift mitgetippte Präfixe/Suffixe
  automatisch ab (`wireAffixStrip`, gilt für alle input-groups); f) das Passwort-Auge
  funktioniert (`data-password-toggle`: type-Umschaltung, Icon-Wechsel eye/eye-off über
  aria-pressed); g/h) Kopieren-Knöpfe kopieren wirklich und bestätigen mit Haken
  (`wireCopy` kann jetzt auch Feldwerte); h/j) Aktions-Gruppen und Dropdown-Hüllen am Ende
  sitzen bündig in der Ecke (Vendor zog mit −4px-Margin über die Kante, plus Block-Padding),
  minimaler Knopfabstand; i) der Spinner eierte — asymmetrisches Vendor-Padding verschob das
  Rotationszentrum, Abstand jetzt als Margin; j) Zahl mit Einheit ist rechtsbündig;
  l) aria-invalid ringt die GRUPPE statt des inneren Felds (wie der Fokus-Kanon).
- **Zahlfelder generell:** Standard ist OHNE native Hoch/Runter-Pfeile; neue Input-Variante
  „Zahl mit Steppern" mit eigenen Knöpfen (`data-number-step`, c22.js).

### Added — Date Picker: Android-Uhr, Zeit-Stepper, Datums-Eingabe

- **Uhr im Android-Stil (`data-clock`, c22.js):** Zifferblatt mit Stundenwahl in zwei Ringen
  (außen 1–12, innen 13–00), danach automatisch Minuten im 5er-Raster; Zeiger + gewählte
  Kappe in primary. Kopf wahlweise als klickbares HH:MM oder mit `data-input` als **echtes
  Eingabefeld**: nur Ziffern/`:` erlaubt, der `:` wird bei vier Ziffern automatisch gesetzt
  (`1100` → `11:00`, `11:00` geht ebenso), beim Verlassen wird normalisiert, und die
  Caret-Position wählt den Zifferblatt-Modus (vor dem `:` Stunden, dahinter Minuten).
  In c) „Mit Uhrzeit (Uhr)" steht die Uhr **immer** als zweite Spalte neben dem Kalender
  (gleiches Layout wie die Bereichsauswahl über 2 Monate), das Zeit-Feld sitzt über dem
  Zifferblatt — unter dem Kalender gibt es kein Uhrzeit-Feld mehr.
- **Zeit-Stepper (`data-time-stepper`, c22.js), neue Variante f):** je zwei Hoch/Runter-Knöpfe
  für Stunde und Minuten; Minuten springen immer auf 00/15/30/45 und tragen beim Umlauf in die
  Stunde über (±1), Stunden laufen 23↔0 um. Die Datumsauswahl im Kalender bleibt davon
  unberührt.
- **Geburtsdatum per Texteingabe (`data-date-input`, c22.js), neue Variante g):** ein
  Eingabefeld statt Button — Fokus/Klick öffnet das Kalender-Popover (eigene Verdrahtung,
  Basecoats Popover akzeptiert nur `<button>` als Trigger), Klick außerhalb/Escape schließt.
  Tippen übernimmt das Datum live in den Kalender und **vervollständigt unsichtbar** aus der
  aktuellen Auswahl: `12` → Tag 12 im Monat/Jahr der Auswahl, `1204`/`12.4` → 12. April im
  Jahr der Auswahl; dazu die vollen Formen `tt.mm.jjjj`, `tt.mm.jj`, `ttmmjjjj`, `ttmmjj`.
  Nur Ziffern und Punkte kommen durch, und bei reiner Ziffernfolge setzen sich die **Punkte
  automatisch** (`1204` → `12.04`, `150788` → `15.07.88`); beim Verlassen wird auf
  `tt.mm.jjjj` normalisiert. Zweistellige Jahre werden pivotiert (über dem aktuellen jj →
  19xx, sonst 20xx — `150788` → 15.07.1988). Ein Kalender-Klick schreibt das Datum
  formatiert zurück ins Feld. Neues Kalender-API dafür: `c22:calendar-set` (Auswahl setzen +
  Monat anzeigen) als Gegenstück zu `c22:calendar-change`.
- **„Per Texteingabe" in zwei Varianten:** e) das Feld trägt `data-date-input` — Fokus/Klick
  ins Feld öffnet den Kalender sofort, Tippen steuert ihn mit derselben Formatierung und
  Vervollständigung; f) klassisch — das Feld bleibt passiv, nur das Kalender-Symbol öffnet.
- **Varianten neu sortiert:** a) Einzeldatum · b) Zeitraum · c) Mit Uhrzeit (Uhr) ·
  d) Mit Uhrzeit (Stepper) · e) Per Texteingabe (Feld öffnet sofort) · f) Per Texteingabe
  (nur Symbol) · g) Geburtsdatum (Monat/Jahr-Dropdown) · h) Geburtsdatum per Texteingabe.

### Changed — Modal-Öffnen entzerrt (Entry-Jank-Gegenmittel)

- Beim `showModal()` hob der Browser Dialog + `::backdrop` aus `display:none` in den Top Layer
  und startete **im selben Frame** die Eintritts-Transition — Layer-Aufbau, Erst-Rasterung und
  Animationsstart kollidierten, der Einstieg ruckelte (der „warme" Exit lief glatt; PO-Befund
  an #23/#25, Recherche mit Quellen). c22.js patcht `showModal` für
  `.dialog`/`.alert-dialog`/`.drawer` nach dem Muster von Material Components/Headless UI:
  ein per Doppel-`requestAnimationFrame` gehaltener Startzustand (`c22-open-hold`,
  `components.css`, `opacity: .001` — Deckkraft 0 dürfte der Browser beim Malen überspringen
  und der Erst-Raster fiele doch in den ersten sichtbaren Frame) gibt dem Browser erst einen
  committeten Frame für den Aufbau, dann läuft der Übergang regulär. Der `::backdrop` wird
  bewusst nicht festgehalten: die Abdunklung fadet sofort ab Frame 1 (Klick-Feedback ohne
  gefühlte Latenz), nur das teure Panel wartet den Aufbau ab. Öffnen ohne JS verhält sich
  unverändert wie vorher.

### Changed — Neuer Auswahl-Kanon: gewählte Einträge fett + primary-gefüllt (PO)

- **Der gewählte Eintrag wird überall gleich markiert** — fett + primary-gefüllte Zeile
  (vorher Dropdown-Variante `data-mark="bold bg"`, 26f): eine geteilte Kanon-Regel in
  `components.css` für Menü-Radios/-Checkboxen (dropdown/context-menu), Listbox-Optionen
  (select/combobox, ersetzt Basecoats Haken rechts) und das Kalender-Monat/Jahr-Dropdown
  (#12, dort entfällt auch der reservierte Haken-Platz). Haken-/Punkt-Indikatorspalten sind
  jetzt die **explizite Variante** `data-mark="indicator"` am Menü; die data-mark-Werte
  `bold`/`bg` entfallen. Dropdown-Menu-Galerie (#26) umgebaut: c) Checkboxen und
  d) Radiogruppe zeigen die Standard-Markierung, e) Haken- und f) Punkt-Indikator sind die
  Varianten. Zustands-Schautafel (#69d) und CLAUDE.md-Konvention entsprechend aktualisiert.

### Changed — Hover-Schleier-Rollout, Schritt 2: Big Bang

- **`--hover-veil-invers` auf 18 %** (PO: Primary-Hover etwas kräftiger).
- **Restliche Flächen-Hovers auf den Schleier umgestellt:** Link-/Button-Badges (primary →
  invers; secondary/outline/ghost → normal, outline/ghost ohne Vendor-Umfärbung von Fläche
  und Text), interaktive `.item`-Zeilen (statt Vendor-`bg-muted`) und **gedrückte Buttons**
  (`aria-pressed` — Toggles, Reaktions-Chips): die behalten beim Hovern ihre accent-
  Druckfläche plus Schleier, statt vom Varianten-Reset weggewischt zu werden.
- **Bewusst NICHT umgestellt:** accent-Hovers in Menüs/Listen/Kalender (dort IST accent der
  Hover-Effekt — er muss identisch zur Tastatur-Markierung bleiben), Link-Unterstreichungs-
  Hover, Carousel-Punkte (Deckkraft-Stufung).
- **Markierte (primary-gefüllte) Zeilen hovern jetzt auch** (PO 12e): Kalender-Monat/Jahr-
  Dropdown, Kanon-markierte Menü-Radios/-Checkboxen und Listbox-Optionen bekommen beim
  Hovern den inversen Schleier über der Markierung — vorher war die gewählte Zeile
  hover-stumm (`hover:bg-primary` war ein No-op).

### Changed — Hover-Schleier-Rollout, Schritt 1: Buttons

- **Alle Button-Varianten hovern jetzt per Schleier statt Prozentfarbe:** ein transparenter
  Schleier legt sich als `background-image` über die unveränderte Grundfläche (Text/Icons
  unberührt) — kontrastfarbige Flächen (primary) nehmen das neue Token
  `--hover-veil-invers` (background-basiert, 14 %: hellt Dunkles im Hellmodus auf, dunkelt
  Helles im Dark-Theme ab), neutrale Flächen (secondary, muted, outline, ghost — und
  destructive, dessen Grundfläche nur eine 10-/20-%-Tönung ist) den foreground-basierten
  `--hover-veil`. Vendor-Hover-Prozentfarben sind neutralisiert;
  `link` behält seinen Unterstreichungs-Hover, Menü-/Listen-Hover (accent) bleiben als
  eigener Kanon unangetastet. Verifiziert je Variante in hell UND dunkel (echter
  CDP-Maus-Hover).

### Changed — Layer-Entmachtung: Basecoat liegt jetzt in einer eigenen Kaskaden-Ebene

- Die Vendor-Komponentenregeln werden in eine **eigene `@layer vendor`-Ebene unterhalb von
  `components`** importiert (Build-Entry + `input.css`): jede C22-Regel gewinnt damit per
  Kaskaden-Layer gegen Basecoat — egal wie spezifisch der Vendor-Selektor ist. Die bisher
  nötigen Spezifitäts-Workarounds (verdoppelte/verdreifachte Selektoren gegen die
  `:is(…)`-Bomben) bleiben vorerst stehen und werden schrittweise zurückgebaut.
  `base/base.css` bleibt ungelayert (enthält `@custom-variant`/`@theme`, die Tailwind nicht
  in `layer(…)` schachteln kann; ihre Regeln stecken intern ohnehin in `@layer base/theme`).
  Verifiziert: 10 Galerie-Scrollabschnitte vorher/nachher pixelidentisch, Suiten grün.
- **Bau-Härtung:** Der Tailwind-CLI meldet Fehler bei Exit 0 — das stille `>/dev/null` in
  `build-gallery.sh` ließ kaputte Builds als Erfolg durchgehen (alte Pack-CSS blieben
  liegen). Der Bau bricht jetzt laut ab, wenn Tailwind einen Error meldet.

### Added — Hover-Schleier-Token + bündige Gruppenrand-Knöpfe (PO)

- **Neues Token `--hover-veil`** (`color-mix(in oklab, var(--foreground) 8%, transparent)`):
  ein theme-adaptiver, transparenter Hover-Schleier für Flächen, deren Hover sonst in der
  eigenen Farbe unterginge — macht Helles im hellen Theme dunkler und Dunkles im Dark-Theme
  heller; als `background-image` aufgetragen, die Grundfarbe bleibt darunter stehen.
  Erste Anwendung: der secondary-Chip des Datei-Uploads (31c).
- **Knöpfe am Gruppenrand sitzen bündig in der Ecke** (geteilte Regel): direkte `.btn`-Kinder
  einer input-group mit `data-align` am Anfang/Ende bekommen volle Höhe, Kante an Kante und
  die Gruppenrundung — Basecoat schob sie mit `margin-inline` von der Kante weg, die
  Hover-Fläche schwebte sichtbar im Feld (31e; gilt jetzt überall, auch Passwort-Auge und
  Kopieren-Knopf in #32).

### Changed — Input/Input-Group-Runde (PO)

- **Feld-Notizen noch dichter am Feld** (`-mt-1.5`) — und die Regel greift jetzt wirklich:
  Basecoats eigene Positions-Overrides (`.field > p:last-child { mt-0 }`, Spezifität 0,2,1)
  schluckten den negativen Margin bisher komplett; mit gespiegelten `last:`/`nth-last-2:`-
  Varianten nachgezogen.
- **Datei-Upload (31c): der native Auswahl-Knopf ist der LINKE TEIL des Feldes** — volle
  Höhe, secondary-Füllung, bündig an Rahmen und linker Rundung (wie ein integrierter
  Gruppen-Knopf, nur gefüllt; `::file-selector-button`, Selektoren verdoppelt — Basecoats
  Sammel-`:is(…)` setzt Padding/Hintergrund mit ~0,3,3).
- **Fokus-Kanon für Kombinationen:** Das Textfeld trägt den Fokus, aber OPTISCH ringt der
  Container — in jeder input-group (Suche integriert 31e, alle 32er). Der Kind-Reset ist
  dreifach geklasst, weil Basecoats `.input`-Fokusregel über ihr Sammel-`:is(…)` sonst
  gewinnt und das Feld zusätzlich ringte.
- **Input (31): RTL-Variante entfernt** (Rechts-nach-links zeigt #24 Direction); dafür zwei
  neue Such-Varianten — **integriert** (rahmenloser Ghost-Knopf in der input-group) und
  **separat** (Feld + eigenständiger Knopf daneben); der fehl am Platz wirkende
  Outline-„Suchen"-Knopf aus der Input-Group a) ist dorthin umgezogen.
- **Input Group (32) aufgefüllt** (nach Basecoat-/shadcn-Doku): a) wieder pur (Icon + Feld),
  neu **Suche mit Ergebnisanzahl** („12 Ergebnisse" als inline-end-Text) und **Label oben /
  Zeichenzähler unten** (`block-start`/`block-end` am einzeiligen Feld).

### Changed — Zweite Nachschärfung: Combobox fett, Field-Feinschliff, schwebendes Label (PO)

- **Combobox (#18): Haken UND fett** — die gewählte Option behält den Vendor-Haken und wird
  zusätzlich fett (weiterhin ohne Füllung).
- **Field-Notizen zusätzlich eingerückt** (`ps-2.5` = die Textkante des Inputs).
- **Fieldset-Legende hatte keinen Abstand zum ersten Feld** (28d gestapelt): Legends nehmen
  am Flex-Gap nicht teil und Basecoat nullt die Margin der label-Variante explizit — mit
  gleicher Spezifität auf `mb-2` nachgezogen.
- **Field i) neue Variante „Schwebendes Label"** (`.field[data-float]`, rein CSS über
  `:placeholder-shown`): das Label liegt im Feld und schiebt sich bei Fokus oder Inhalt auf
  den Rahmen (Hintergrund maskiert die Rahmenlinie); leer + unfokussiert wandert es zurück.

### Changed — Nachschärfungen am Auswahl-Kanon + Field-Runde (PO)

- **Combobox (#18) bleibt komplett bei der Häkchen-Markierung** — vom Auswahl-Kanon
  ausgenommen (`:not(.combobox *)`), dort gilt weiter Basecoats Haken rechts.
- **Dropdown-Menu (#26): c) Checkboxen und d) Radiogruppe wieder wie vorher** mit Haken- bzw.
  Punkt-Indikator (jetzt explizit via `data-mark="indicator"`); der Kanon (fett + gefüllt)
  wird in einer eigenen Variante e) gezeigt.
- **Date Picker c): das Uhrzeit-Feld sitzt mittig** über dem Zifferblatt (`.input` ist
  inline-block — ohne `block` griff `mx-auto` nicht).
- **Field: alle Notizen unterm Feld teilen eine Optik** — klein (`text-xs`, wie der
  Fehlertext) und dichter am Feld; der Fehlertext bleibt nur farblich die rote Ausnahme
  (geteilte Regel in `components.css`).
- **Field d) Responsiv ist jetzt testbar:** in einem per Griff ziehbaren Container
  (`resize-x`), und beide Inputs sind gleich breit (feste Label-Spalte statt Textbreite).
- **Field h) neue Variante „Mit Tabs":** drei Reiter mit unterschiedlichen Feld-Elementen
  (Profil: Text + Textarea · Mitteilungen: Switches · Zahlung: Select + IBAN-Feld) auf
  Basis der Tabs-Component.

### Fixed — input-group: Icongröße und Fokus-Sitz

- Nackte Icon-SVGs im input-group jetzt `size-4.5` (18 px — 16 px war in der Feldzeile zu
  zierlich, PO 27f).
- **Der Fokusring sitzt auf der GRUPPE, nicht auf dem inneren Feld** (ein Feld = ein Rahmen
  = ein Ring): `.input-group:has(:focus-visible)` übernimmt den kanonischen Fokuslook
  (`border-ring` + `ring-ring/50`), das Kind bleibt ring- und outlinefrei.

### Changed — Field (#28d): Labels einzeilig

- Die responsiven Adress-Labels „Straße & Hausnummer"/„PLZ & Ort" brachen in der
  Label-Spalte um — gekürzt auf „Straße"/„Ort" (die Platzhalter tragen das Detail).

### Fixed — Drawer: Scroll ist ab dem Schließen-Klick sofort frei

- Basecoats drawer.js überschreibt `close()` mit einer JS-Choreografie (erst `data-closing`,
  ~Animationsdauer warten, dann natives close) — der Drawer blieb dadurch die gesamte
  Ausfahranimation **modal**, die Seite inert und der Scroll gesperrt (PO: „nach dem Schließen
  bleibt der Scroll hängen"). c22.js **versiegelt** `close` auf Drawer-Dialogen wieder mit dem
  nativen close (nicht beschreibbare Property — Basecoat initialisiert nach uns, seine spätere
  Zuweisung prallt still ab; Esc/Backdrop-Klick rufen weiter `close()` und landen im nativen):
  Der Dialog verlässt den Modal-Zustand **sofort beim Klick**, die Ausfahranimation läuft rein
  in CSS weiter (`transition-discrete` + `overlay` halten Element und ::backdrop bis zum
  Animationsende sichtbar) — exakt das Muster, mit dem der Dialog es schon immer macht.

### Removed — Beta-Marker in der Galerie

- Die „Beta"-Badges an Komponenten-Überschriften (Chart #15, Drawer #25) sind entfernt —
  samt Beta-Flag in `gallery/build.py`; die Komponentenliste führt nur noch
  (title, basecoat, shadcn, custom).

### Changed — Dialog #23b: Sektion scrollt jetzt wirklich

- Der scrollbare Bedingungstext war mit acht Kurzzeilen so kurz, dass der Scrollweg nur
  wenige Pixel betrug — jeder Radtick schlug sofort am Ende an, was sich wie Ruckeln anfühlte.
  Jetzt 20 ausführliche Absätze (~1150 px Scrollweg), damit Rad-, Balken- und Schwungscrollen
  realistisch beurteilbar sind.

### Fixed — input-group: nackte Icon-SVGs wurden bildschirmbreit

- Ein Icon-SVG als direktes Kind eines `.input-group` ohne `size-*`-Klasse rendert in voller
  Breite über dem Feld (SVG ohne width/height dehnt sich im Flex-Container aus; aufgefallen
  in Empty 27f, betraf 7 Stellen in Empty/Combobox/Input Group). Neue geteilte Regel: die
  Gruppe dimensioniert nackte SVGs auf `size-4` — wie `.btn` es für seine Icons tut; eigene
  `size-*`-Klassen gewinnen weiterhin.

### Fixed — input-group: doppelter Rahmen der Kind-Inputs

- Trägt das Kind im `.input-group` wie in allen C22-Beispielen die Klasse `.input`, gewann
  dessen Rahmenregel (`.input[type='text']`, Spezifität 0,2,1) gegen Basecoats Entrahmung
  (`.input-group > input`, 0,1,1) — Gruppe UND Input zeichneten je einen Rahmen (aufgefallen
  im Date Picker e, betraf alle input-groups). Neue geteilte Regel in `components.css` zieht
  mit passender Spezifität nach: `.input`-Kinder im input-group sind wieder rahmen-, radius-
  und schattenlos, den Rahmen stellt die Gruppe.

### Fixed — Carousel-Autoplay tickt nur noch, wenn es sichtbar ist

- Autoplay setzte sein programmatisches Smooth-Scrolling (eine Main-Thread-Animation) alle
  paar Sekunden fort, auch wenn das Carousel längst aus dem Viewport gescrollt oder von einem
  modalen Dialog verdeckt war — auf der langen Galerie-Seite ließ das sichtbare Scroller
  periodisch ruckeln (gemeldet als Stottern im Dialog #23b; im echten Fenster gemessen:
  Frame-Ausreißer bis 133 ms im 3-Sekunden-Takt des Autoplays). Jetzt pausiert Autoplay
  außerhalb des Viewports (IntersectionObserver) und solange ein modaler Dialog offen ist,
  und läuft danach weiter.

### Changed — Date Picker auf den SPOT-Kalender umgestellt

- **Date Picker (#22) nutzt jetzt den Kalender aus #12** statt fünf handgebauter, statischer
  Kalendertabellen: jedes Popover enthält ein `<div data-calendar …>` (c22.js) — Blättern,
  Auswahl, Bereich mit Vorschau, „Heute"-Sprung und Monat/Jahr-Dropdown funktionieren damit
  auch im Date Picker; Kalender-Optik/-Logik lebt nur noch an EINER Stelle. Im Popover trägt
  der Kalender `p-3` statt `rounded-lg border p-3` — den Rahmen stellt das Panel.
- **Kalender-Klick schloss das Popover** (Fix in `c22.js`): `render()` ersetzt das Raster per
  `innerHTML`; beim Eintreffen des Klicks an `document` war der geklickte Button schon
  ausgehängt und Basecoats `panel.contains(e.target)`-Prüfung hielt den Klick für „außerhalb".
  Gerendert wird jetzt erst nach dem Bubbling (`setTimeout(0)`) — Tag wählen und Blättern
  lassen das Popover offen (dasselbe Detached-Node-Muster wie beim Kontextmenü).
- **Monat/Jahr-Dropdown wurde vom Popover abgeschnitten** (Fix in `components.css`): Basecoats
  `[data-popover]` scrollt (`overflow: hidden auto`) und clippte das absolut positionierte
  Menü; solange es offen ist (`:has([data-cal-menu])`), clippt das Panel nicht — analog zur
  Flyout-Regel des Kontextmenüs.

### Changed — PO-Review-Runde: Rollen komplettiert, Zustands-Marker, Carousel-Feinschliff

- **Grund-Ausführungen vervollständigt** (Button/Bubble/Badge bieten jetzt alle sechs:
  primär/sekundär/outline/muted/ghost/destruktiv; Bubble+Badge zusätzlich die drei Statusrollen):
  neu sind `.btn[data-variant="muted"]` (gedämpft, aber bedienbar — „deaktiviert" bleibt das
  `disabled`-Attribut), `.badge[data-variant="muted"]` und die getönten Bubble-Statusrollen
  `success`/`warning`/`info` (analog zur destructive-Bubble). Galerie-Beispiele von Button (#10),
  Badge (#7) und Bubble (#9b) entsprechend ergänzt; die „Wer nutzt was"-Reihen in Color Roles
  (#69c) zeigen jetzt je Komponente den vollen Satz.
- **Color Roles: neues Beispiel „Zustands-Marker"** — der Interaktions-Kanon als Schautafel:
  Hover/Aktiv in Menüs (`accent`-Paar, nie bg-muted), ausgewählte Option (Haken rechts,
  `--check-icon` via Basecoats `[role=option][aria-selected]`), Fokusring (`ring`/`border-ring`)
  und Gedrückt (`aria-pressed` → accent).
- **Reaktions-Chips (9e):** die eigene (gedrückte) Reaktion trägt zusätzlich zum accent-Grund
  einen dunklen Rahmen (`border-primary`, themefolgend — geteilte Regel in `components.css`).
- **Progress „In einer Karte" (45e) auf die Foundation umgebaut:** statt der rohen
  Utility-Karte jetzt eine `.item`-Zeile mit `item-media`, `btn-close` und dem geteilten
  `data-actions="corner"`-Fortschrittslayout — identisches SPOT-Konstrukt wie Attachment.
- **Carousel (#14):** a) zweite Variante `data-carousel-nav="auto-hide"` — deaktivierte
  Randpfeile werden komplett ausgeblendet statt ausgegraut (visibility, Layout bleibt ruhig);
  b) Rahmen-Pfeile über die neue geteilte Regel `data-carousel-frame` — nur noch Position +
  Schatten (SPOT), die Farben kommen ganz normal vom themefolgenden outline-Button
  (keine Overlay-Sonderoptik, PO);
  d) „Zähler im Bild" hat die Pfeile jetzt IM Bild wie bei c; neue letzte Variante
  **Endlos** (`data-carousel-loop`, `c22.js`): „Weiter" auf der letzten Folie springt zum
  Anfang, „Zurück" am Anfang ans Ende, die Pfeile bleiben immer bedienbar.
- **Kontextmenü (#20): Standard ist jetzt „bleibt offen"** — ohne `data-close` schließt das
  Menü erst bei Klick/Rechtsklick woanders, Escape oder Scroll (wie native Kontextmenüs);
  `leave`/`leave-delay` sind explizite Varianten (Galerie-Beispiele/Labels umsortiert).
- **`.kbd` mit Mindestbreite** (`min-w-5`): Einzelzeichen-Kappen ([ ] R …) sind jetzt gleich
  breite Quadrate — vorher standen die „Strg"-Kappen der Kürzelspalte je nach Zweittaste
  versetzt (ungleiche Abstände im Kontextmenü).
- **Ghost-Badge ohne Hover**, wenn es kein Link/Button ist: Basecoats Ghost-Hover (bg-muted)
  ist für interaktive Badges gedacht — statische `span`-Badges reagieren nicht mehr auf die
  Maus (`:not(a):not(button)`-Override).
- **Galerie: Cache-Busting für CSS/JS** (`gallery/build.py`): alle Asset-URLs tragen die mtime
  als `?v=` — der lokale http.server sendet keine Cache-Header, Browser cachten heuristisch und
  zeigten nach einem Rebuild altes Aussehen/Verhalten, bis man hart neu lud. Nach einmaligem
  Hart-Reload holt der Browser Änderungen jetzt immer automatisch.
- **Outline-Buttons im Dunkelmodus deckend** (PO, SPOT, global): Basecoats Dark-Regel malt sie
  mit `color-mix(--input 30%, transparent)` — über Bildern (Carousel-Rahmen-Pfeile) schien das
  Motiv durch. **Falle dabei:** `--input` ist im Dark-Theme SELBST halbtransparent (weiß /0.15),
  ein Mix über `--input` erbt dieses Alpha und bleibt durchscheinend. Die gleiche wahrgenommene
  Farbe (aufgehelltes Schwarz) wird deshalb aus den beiden DECKENDEN Tokens gemischt:
  `--foreground` 5% über `--background` (Hover 8%). Pixel-verifiziert: Button über Weiß =
  Button über Schwarz, null Durchsicht.
- **Carousel-Standard: Randpfeile ausblenden** (PO): deaktivierte Pfeile am Anfang/Ende sind
  jetzt STANDARD-mäßig unsichtbar (visibility, Layout ruhig) — für alle Carousels ohne
  Zusatzattribut; die frühere `data-carousel-nav="auto-hide"`-Variante entfällt (Galerie-
  Beispiel a wieder eines). Der Endlos-Modus deaktiviert nie und zeigt immer beide Pfeile.
- **Kontextmenü: Untermenü per Klick ist Standard** (neue Galerie-Variante): ein verschachteltes
  Panel mit `hidden` im Markup wird per Klick auf seinen `aria-haspopup`-Eintrag geöffnet/
  geschlossen (`aria-expanded` gepflegt, Geschwister-Untermenüs schließen sich, beim Schließen
  des Menüs klappen Untermenüs zu); Auswahl im Untermenü schließt das ganze Menü. Die
  Hover-Variante (CSS `group-hover`, ohne `hidden`) bleibt als explizite Ausführung erhalten.
- **Kontextmenü-Fix Untermenü:** das Flyout-Untermenü (20e) erschien IM Mutter-Menü statt
  daneben — das `overflow-y-auto` des Panels (für lange Menüs) clippte den absolut
  positionierten Flyout bzw. machte ihn zur Scrollfläche. Fix per `:has()`: ein Panel, das ein
  Unter-Panel enthält, bekommt `overflow-visible` (lange Menüs und Flyouts schließen sich aus).
- **Galerie-Server ohne Browser-Cache** (`scripts/serve-gallery.py`): sendet
  `Cache-Control: no-store` für alles — der nackte http.server ließ Browser sogar die
  index.html heuristisch cachen, wodurch trotz `?v=`-Buster alter Stand sichtbar blieb.
- **Kontextmenü-Fix „schließt von selbst":** der globale Scroll-Schließer lief im Capture-Modus
  über ALLE Scroll-Events der Seite — das Autoplay-Carousel scrollt alle 3s programmatisch und
  schloss damit jedes offene Menü, egal wo die Maus war. Jetzt schließt ein Scroll nur noch,
  wenn der gescrollte Container das Menü wirklich bewegt (Dokument/Fenster oder ein Vorfahr des
  Panels); Scrollen im Menü selbst schließt ebenfalls nicht. Headless verifiziert: Menü bleibt
  auf der echten Galerie-Seite trotz laufendem Autoplay offen, Außenklick schließt weiter.

### Changed — Bubble-Beispiel „Mit Reaktionen" interaktiv

- Das Reaktions-Beispiel der **Bubble** (`c22/components/bubble.html`, Galerie-Nr. 9e) ist jetzt
  funktional: **Klick auf einen Reaktions-Chip** setzt/entfernt die eigene Reaktion (Zähler ±1,
  `aria-pressed` → Accent-Look aus `.btn[aria-pressed]`); **fällt der Zähler auf 0, verschwindet der
  Chip** (Chat-Konvention). Der **„+"-Button** öffnet ein kleines Emoji-Popover (Basecoat-`.popover`);
  die Auswahl erhöht einen vorhandenen Chip (nur einmal je Nutzer) bzw. legt einen neuen (Zähler 1) an
  und schließt das Popover.
- Chips auf Foundation umgestellt: Emoji sind **Text** (keine Icons, kein `data-icon-lu`), der Chip ist
  ein `.btn[data-variant="outline"][data-size="xs"]` mit `data-reaction="<emoji>"` und Zähler in
  `[data-reaction-count]`; die eigene Reaktion steckt in `aria-pressed`.
- Neuer c22.js-Baustein **`wireReactions`** (`[data-reactions]`, in `init()` registriert, idempotent
  via dataset-Flag): reine Demo-/UI-Logik ohne Persistenz — die echte Anbindung (wer hat womit reagiert)
  bleibt Sache der App. Ohne JS bleibt das statische Markup gültig (Chips sichtbar, nur ohne Klick).

### Added — „Code Block"-Komponente (Nr. 70)

- Neue Komponente **Code Block** (`c22/components/code-block.html`, Galerie-Nr. 70 — ans Ende
  gehängt, Nummern 1–69 stabil, Kategorie „Anzeige"): der mehrzeilige Codeblock ist jetzt eine
  eigene Komponente statt nur eines Typography-Beispiels. Neue SPOT-Klasse **`.code-block`**
  (`components.css`) bündelt die bisherige Optik (Muted-Fläche, `rounded-lg`, `p-4`, `text-sm`,
  `overflow-x-auto`, Mono im `<code>`) an EINEM Ort; `typography.html` nutzt sie jetzt statt der
  rohen Utility-Kette (die Optik kommt aus einer Quelle, der Block bleibt dort als Auftritt sichtbar).
- Fünf Varianten: (a) **Standard**, (b) **Copy-Button** oben rechts (`.btn` ghost + `.code-block-copy`),
  (c) **Zeilenanzahl** als dezente Fußzeile, (d) **Zeilennummerierung** über das Feature-Attribut
  **`data-line-numbers`** (bewusst kein `data-variant` — Zeilennummern sind keine Farb-Rolle,
  Suite-Regel 12), (e) **ausklappbarer Container-Code** (gerendertes Demo + `<details>` mit escaptem
  Quelltext, reines HTML ohne JS).
- **Optische Ausrichtung des Copy-Buttons** nach dem Modell `.btn-close[data-corner]`: die Glyphe
  sitzt auf dem `p-4`-Content-Raster, die 32er-Klickfläche bleedet in den Innenabstand — SPOT als
  `.btn.code-block-copy` in `components.css`; der Button hängt in einem relativen Wrapper, damit er
  nicht im `overflow-x-auto` mitscrollt.
- **Zeilennummern werden nicht mitkopiert:** Nummern sind reiner CSS-Counter (`::before`) und damit
  weder Teil von `code.textContent` noch der Selektion, zusätzlich `user-select: none`.
- Neuer c22.js-Baustein **`wireCopy`** (`[data-copy]`, in `init()` registriert): kopiert den Textinhalt
  des zugehörigen `<code>` per `navigator.clipboard`, Feedback = Icon wechselt ~2s auf ein Häkchen
  (aria-label „Code kopieren" → kurzzeitig „Kopiert", via `data-copy-done` überschreibbar). Ohne JS
  bzw. ohne Clipboard-API ist der Button wirkungslos, das Markup bleibt gültig.

### Added — „Color Roles"-Komponente (Nr. 69) + Status-Rollen als vollwertige Paare

- Neue Komponente **Color Roles** (`c22/components/color-roles.html`, Galerie-Nr. 69 — ans Ende
  gehängt, Nummern 1–68 stabil, Kategorie „Anzeige"): macht das Token-Rollen-System sichtbar und
  verbindlich. Zeigt (a) die **Kernpaare** (background/foreground, primary, secondary, muted, accent,
  destructive, card, popover) als Fläche + zugehöriger Foreground-Text, (b) die **Statuspaare**
  success/warning/info je als Fläche+Foreground UND getönte Ausführung, (c) **„Wer nutzt was"** —
  Live-Demos (Button-/Bubble-Varianten, Badge-Status) mit dem Kernsatz: die Rollen-Paare sind der
  SPOT, `data-variant` greift sie ab, umfärben = Tokens ändern, nie die Komponente. Nur
  Token-Utilities, keine Hex-Werte.
- **Status-Rollen success/warning/info sind jetzt vollwertige Farbrollen-Paare** wie primary/secondary:
  die Foregrounds (`--success-foreground`/`--warning-foreground`) und die `@theme inline`-Mappings
  (`--color-success` …) existierten bereits; die Flächen bleiben themeunabhängig (Foreground liest in
  beiden Themes), darum kein `.dark`-Wert. Badge-Status (`badge.html`) von der Inline-Kette
  `bg-success text-success-foreground border-transparent` auf `data-variant="success/warning/info"`
  umgestellt (SPOT `.badge[data-variant=…]` in `components.css` war schon da). **Buttons bekommen
  bewusst KEINE Status-Varianten** (PO — passt dort nicht).
- **Destructive-Rollen-Paar vervollständigt:** vega definierte nur `--destructive` ohne Foreground —
  jetzt `--destructive-foreground` (+ `@theme inline`-Mapping), damit `text-destructive-foreground`
  existiert und destructive ein echtes Paar ist. Themeabhängig: weiß im Hellen (dunkles Rot), dunkel
  im `.dark` (helles Lachs-Rot) — beide Themes lesbar (headless-Chrome geprüft).

### Changed — Varianten-Vokabular geschlossen + Bubble-default normalisiert

- **Bubble `data-variant="default"` → `"primary"`** normalisiert (Markup, `components.css`,
  Galerie-Label): der explizite Variantenname heißt jetzt `primary`; die attributlose Blase bleibt
  über `.bubble:not([data-variant])` die primary-Blase. Angleichung an das gemeinsame Rollen-Vokabular.
- **Konventions-Suite Regel 12** (`tests/test_conventions.py`): jedes `data-variant` in
  `c22/components/*.html` muss aus dem festgeschriebenen Vokabular stammen (Konstante
  `ERLAUBTE_VARIANTEN`: Farb-Rollen primary/secondary/muted/accent/tinted/outline/ghost/link/
  destructive/success/warning/info + die Nicht-Farb-Ausführungen line/label/elevated/card/bordered).
  Regel 4 prüft die Form, Regel 12 die Mitgliedschaft; inkl. Selbsttest (Regex schlägt bei einem
  erfundenen Wert an, gültige Werte nicht) — analog zu Regel 6 gegen das Wegrefactoren.

### Added — Close-Button-Komponente (Nr. 68)

- Neue Komponente **Close Button** (`c22/components/close-button.html`, Galerie-Nr. 68 — ans Ende
  gehängt, die Nummern 1–67 bleiben stabil): der repo-weite Schließbutton (X) als SPOT-Klasse
  `.btn-close`, aufgebaut auf `.btn` (`class="btn btn-close" data-variant="ghost"` +
  `data-icon-lu="x"`, `aria-label` Pflicht). Normiert an EINEM Ort statt per Utility-Kette je
  Einsatzstelle:
  - **Größen** über `data-size` — `sm` (24px/12px-X), Default `m` (32px/16px-X), `lg` (40px/20px-X);
    bilden die bestehenden `.btn`-Icon-Kacheln ab. Selektor `.btn.btn-close` (0,2,0) schlägt
    Basecoats `.btn:not([data-size])`/`.btn[data-size=…]` über die spätere Quellreihenfolge, sonst
    erzwänge Basecoat seine Pillen-Höhe. Im Bestand wird überall **m** genutzt; s/l sind ein
    Angebot in der Galerie.
  - **Ecken-Einsatz** über `data-corner` nach dem Modell der optischen Ausrichtung: die Glyphe
    sitzt auf dem Content-Raster des Containers, die Klickfläche bleedet (Inset = Padding −
    Ring). `data-corner` → p-4-Raster (Inset 8, Glyphe bei 16), `data-corner="panel"` →
    p-6-Raster (Inset 16, Glyphe bei 24, Dialog-/Sheet-Panels). Basecoats `.dialog`
    positioniert seinen Schließknopf selbst — dort **kein** `data-corner`, nur Klasse +
    Variante (kein Doppel-Styling).
  - **Auf Bild** über `data-on-image` (frosted: getönter `bg-background`-Grund + Backdrop-Blur,
    kräftiger beim Hover) — ersetzt die rohe Overlay-Utility-Kette aus `attachment.html`,
    theme-fähig aus Tokens. PO-Ausnahme: die X-Glyphe bleibt m (16px), nur der sichtbare
    Container ist kleiner (24px-Fläche, Ring 4).
- **Repo-weit auf `.btn-close` umgestellt** (durchgängig Größe **m**, icon-xs/icon-sm-Streuung
  vereinheitlicht): `attachment.html` (alle X), `dialog.html` (3×, Basecoat-positioniert),
  `sheet.html` (4×, `data-corner="panel"` statt `absolute top-4 end-4`), `progress.html` (Upload
  abbrechen). Nicht umgestellt, weil **keine** Schließ-X: `drawer.html` (Papierkorb-„Entfernen",
  eigenes Löschen-Icon) und `combobox.html` (`data-clear`-Eingabe-Löscher im Input).

### Changed — Attachment (Nr. 5) Feinschliff + optische Ausrichtung (repo-weites Modell)

- **Optische Ausrichtung (PO-Modell, SPOT):** Das Content-Raster bleibt die eine Wahrheit — die
  **sichtbare Glyphe** (16px-X, Pause, Retry) sitzt exakt auf den normalen Innenabständen des
  Containers (Item default 16/14, sm 12/10, xs 10/8), genau wie Text und Icon-Kachel. Die
  **Ausnahme ist die unsichtbare Klickfläche**: sie ist um die Glyphe zentriert und bleedet in
  den Innenabstand (Flächen-Inset = Content-Padding − Ring). In `data-actions="corner"` ist die
  Fläche 24px bei voller m-Glyphe (Ring 4) — dadurch passen zwei Aktionen in die **natürliche
  Zeilenhöhe** (die frühere Mindesthöhe `5.25rem` ist gestrichen, der Container wächst nicht
  mehr). Der Aktions-Stapel ist **von oben gerechnet** (X auf dem Raster, Zweitaktion direkt
  darunter, Glyphen ~8px auseinander) — die Position ist damit in jeder Zeilenhöhe identisch,
  auch wenn ein Fortschrittsbalken die Karte nach unten verlängert. In einzeiligen Zeilen ohne
  Ecken-Modus bleedet der Schließbutton um seinen Ring (`-me-2`), damit die Glyphe ebenfalls
  auf dem Raster sitzt.
- **Stop-Icon (SPOT):** gefülltes Stop-Viereck (PO-Wunsch: Fläche, kein Rahmen) in
  Lucide-Geometrie-Anmutung (14px-Rect, rx 2) — optisches Gewicht passend zu `rotate-ccw`,
  keine Icon-Größen-Streuung mehr (der alte 12px-Rect war zu klein).
- **Scroll-Kanten-Fade** für die scrollbare Gruppe: neuer Baustein `data-scroll-fade`
  (Maske in `components.css`, Zustandspflege `data-at-start`/`-end` in `c22.js`) — der Inhalt
  läuft an der Kante weich aus, an der es weiterscrollt; am Anfang/Ende fällt der jeweilige
  Fade weg. Wiederverwendbar für jede horizontale Scrollreihe (LTR).
- **Bubble `muted`** jetzt mit ausgegrautem Text (`text-muted-foreground`) — war sonst optisch
  identisch mit `secondary`; die Unterscheidung trägt jetzt der Text, nicht nur die Fläche.
- **Neue Bilder-Variante „Kopfzeile"** (eigener Galerie-Buchstabe, nachfolgende Buchstaben
  verschieben sich um eins): Titel + Schließbutton ÜBER dem Bild, keine Details unten. Der
  Titel läuft nach rechts weich in Transparenz aus statt mit „…" abzuschneiden — neue
  wiederverwendbare Regel **`.truncate-fade`** (Maskenverlauf über die letzten 2rem,
  `components.css`; physisch „to right", in RTL nicht einsetzen). Der X bleedet horizontal um
  seinen Ring und vertikal minimal (`-my-1`), damit die Glyphe auf dem Content-Raster sitzt
  und die 32px-Klickfläche die Titelzeile nicht aufbläht (geteilte Regel in `components.css`).
- **Größen-Beispiel neu geordnet:** Container-Raster in allen drei Zeilen einheitlich (kein
  `data-size` mehr am Item) — nur die Icon-Kachel skaliert, dafür kann `.item-media` ihre
  Größe jetzt auch direkt als eigene Variante tragen (`data-size="sm"/"xs"` auf der Kachel).
  Erste Zeile zweizeilig, zweite und dritte einzeilig (Name · Größe · X mittig).
- **Fortschrittsbalken (Zustand „lädt hoch"):** liegt im Content-Raster — links UND rechts
  gleich weit vom Rahmen (16px, bündig mit Icon-Kachel) und mit bewusst minimaler Luft zum
  unteren Rand (4px, sanktionierte Raster-Ausnahme, einmal in `components.css` definiert).
- **Neue Progress-Variante `.progress-surface`** (in Progress Nr. 45 gebaut, in Attachment 5c
  als weitere Zustandszeile genutzt): der **Container-Hintergrund selbst** ist der Fortschritt —
  primär-getönte Füllung bis `--progress` (Inline-Style wie beim Füllspan), Farbe per
  `color-mix` aus Tokens, dark-fähig.
- **Größenzeilen:** der Schließbutton ist in allen drei Zeilen (default/sm/xs) homogen **m**
  (gleiche Glyphe) — skaliert nicht mit der Icon-Kachel mit.

### Changed — Scrollbar: globaler Standard + Puffer an Rundungen

- **Der pfeillose Token-Balken ist jetzt der globale Standard** für jede Scrollfläche der Seite
  (SPOT): nackte `::-webkit-scrollbar`-Pseudos in `components.css` matchen universell, Firefox
  erbt `scrollbar-color` von `:root` (die Property erbt) im bestehenden `@supports`-Zweig. Die
  Klasse `.scrollbar` braucht es nur noch als Hook für die Varianten (`data-size`/`data-track`/
  `data-buttons`); Aussteiger bleiben `data-buttons="arrows"` (native Route), `.no-scrollbar`
  und Vendor-Sonderfälle (Command-Liste). Damit sind auch bisher native Balken (z.B. die
  Galerie-Seitenleiste) automatisch im C22-Look.
- **Neues Token `--scrollbar-inset`** (an `--radius` gekoppelt): der Track endet um diesen
  Puffer vor den Ecken, damit der Daumen nicht über die Container-Rundung läuft. Greift
  **automatisch**, sobald die Scrollfläche selbst eine `rounded-*`-Utility trägt (berechnetes
  `border-radius` kann CSS nicht abfragen; im kanonischen Markup ist die Klasse der
  verlässliche Marker, und Track-Pseudos existieren nur auf echten Scrollflächen). Explizit
  erzwingen per `data-scrollbar-inset` (Rundung auf dem Eltern-Container), abschalten per
  `data-scrollbar-inset="false"`. Nur `::-webkit`-Route — Firefox kennt keine Track-Ränder.
  Neues Galerie-Beispiel 67i zeigt den Vergleich mit/ohne Puffer.

### Added — Scrollbar-Komponente (Nr. 67)

- Neue Komponente **Scrollbar** (`c22/components/scrollbar.html`, Galerie-Nr. 67 — ans Ende gehängt,
  die Nummern 1–66 bleiben stabil): eigene, themefolgende Scrollbalken auf Basis von Basecoats
  `.scrollbar`/`.scrollbar-sm`. Die fünf Tokens `--scrollbar-width`/`-sm-width`/`-thumb`/`-track`/
  `-radius` sind jetzt ein sichtbarer C22-Seam in `tokens.css` (Thumb bewusst kräftiger als der
  Vendor-Default `var(--border)`: `color-mix` aus `--muted-foreground`, folgt beiden Themes
  automatisch; Track transparent). **Pfeillos ist der C22-Standard** (PO-Entscheid):
  `.scrollbar`/`.scrollbar-sm` fahren die `::-webkit`-Custom-Route mit explizit
  ausgeblendeten Schrittknöpfen; Firefox behält die Token-Farben über einen eigenen
  `@supports (-moz-appearance: none)`-Zweig. Varianten per Variant-Contract in
  `components.css`: `data-size="sm"/"lg"` (Breite als Token-Override; „sm" = Basecoats
  `.scrollbar-sm`), `data-track="visible"` (sichtbare Rinne), `data-buttons="arrows"`
  (native `scrollbar-color`-Route: Token-Farben + native Systempfeile unter Chromium/Linux,
  bewusst ohne eigene Pfeil-Grafiken). Die `.no-scrollbar`-Utility bleibt der Weg zum
  kompletten Ausblenden.
- Dokumentierte Engine-Grenzen: Firefox kennt bei `scrollbar-width` nur auto/thin/none
  („sm" wird thin, „lg" wirkt dort nicht) und rendert grundsätzlich keine Pfeile. Modernes
  Chromium ignoriert `::-webkit-scrollbar`-Styles, sobald `scrollbar-color`/`scrollbar-width`
  gesetzt sind — der Default setzt sie deshalb auf `auto` zurück, die Pfeil-Variante nutzt
  genau diesen Effekt für die native Route. `::-webkit-scrollbar-button` matcht je Ende
  mehrere Slots (single + double button) — ungefiltert ergäbe das Doppelpfeile, weshalb es
  keine eigenen `::-webkit`-Pfeil-Grafiken gibt. Die Firefox-Weiche läuft bewusst über
  `-moz-appearance` statt `@supports selector(::-webkit-scrollbar)` (Firefox parst unbekannte
  `::-webkit`-Pseudos aus Webkompat-Gründen als gültig).

### Changed — Attachment: Ecken-Aktionen, größere Icon-Kachel, Upload mit Fortschritt

- Attachment (Nr. 5) nach PO-Feedback überarbeitet: Aktionen sitzen per neuem
  `data-actions="corner"` (geteilte Regel in `components.css`, Variant-Contract) oben rechts in
  der Ecke und stapeln vertikal — Schließen-X immer oben, Zweitaktion (Pause/Retry) darunter;
  absolut positioniert (mit reservierter `pe-10`-Spalte), weil `.item` flex-wrap ist und das
  aside in schmalen Karten sonst unter den Text fiele. Die generische `.item`-Komponente bleibt
  unverändert.
- Die geteilte `.item-media`-Kachel schließt jetzt mit dem zweizeiligen Textblock ab
  (size-9 → size-10, inneres SVG size-4 → size-5; sm behält size-8 mit explizitem size-4-SVG) —
  gilt bewusst überall, auch in der Progress-Karte.
- Beispiel „Zustände": zweite Upload-Variante mit Fortschrittsbalken (`.progress`-Foundation)
  und Meta-Zeile „64 % · 12,4 MB / 19,3 MB"; Beispiel „Größen" mit einzeiliger xs-Zeile
  (Dateiname · Größe · X) und X in allen drei Größen; Beispiel „Gruppe" mit X pro Karte.

### Fixed — Item-Größenabstufung sm und Fehlertext-Kanon

- `.item[data-size='sm']` änderte nur gap/padding, nicht die Typo (Basecoat stuft nur `xs` ab) —
  default und sm sahen praktisch gleich aus und der sm-Text wirkte durch das knappere Padding
  sogar größer. Neue Mittelstufe in `components.css`: die Meta-Zeile (`p`) wird `text-xs`,
  explizite `text-*`-Utilities im Markup gewinnen weiterhin.
- Fehlertext im `.item`-Kontext vereinheitlicht: `p[role='alert']` trägt den Kanon
  `text-destructive text-xs` über eine geteilte Regel (analog `.field[data-invalid]`),
  statt gestreuter Utilities pro Zeile.

### Added — theming axes (phase A) and the Phosphor icon set

- Five more token axes, each a documented override seam a future theme generator can drive
  (see `docs/theming.md`, now fifteen axes plus the normative **variant contract**): icon stroke
  width (`--icon-stroke`, scoped so chart lines stay untouched), shadows as runtime tokens
  (`--shadow-2xs…2xl`; `shadow-md`/`shadow-lg` now resolve at runtime), motion
  (`--default-transition-duration`/easing seam plus a global `prefers-reduced-motion` fallback),
  heading weight (`--font-weight-heading`), and a named z-index ladder (`--z-popover`/`--z-context`)
  replacing the last magic number.
- The Phosphor icon subset (MIT) from C22 0.2.0 returns as the second icon library: 21 icons ×
  6 weights in `c22/static/js/icons.js`, a declarative `data-icon-ph`/`data-weight` host filled by
  `c22.js` (plus `window.C22.phIcon(name, weight)`), and a new **Icon** gallery component — the
  gallery now shows 66 components. Weights double as the icon-weight axis for fill-based icons.

### Added — icon names (`data-icon-lu`), the foundation of the icon-library axis

- Every inline lucide `<svg>` in the partials (419 across 51 files) now carries its machine-readable
  name as `data-icon-lu="<lucide-name>"` — the prerequisite for the generation-time library switch
  (axis 8): a tool can only swap icon markup by *name*. Names are the **canonical** lucide-static
  1.25.0 ones (aliases like `x-circle`/`bar-chart-3` resolved to `circle-x`/`chart-column`); the
  four icon strings in `c22.js` (calendar chevrons/nav) are named by hand. `data-icon` itself stays
  Basecoat's `inline-start`/`inline-end` padding hint — untouched, hence the separate attribute.
- `tools/annotate-icons.py`: repeatable annotator — downloads the pinned `lucide-static` npm tarball
  to a cache outside the repo, builds a geometry signature per icon (normalised, sorted child
  elements), matches every lucide-like `<svg>` in the partials and writes/corrects `data-icon-lu`
  idempotently (second run: zero changes). Older redesigned lucide forms and the one custom glyph
  (GitHub logo in `badge.html` → `data-icon-lu="github"`) live in a curated override table;
  anything unmatched is reported with file:line instead of guessed.
- `docs/icons.md`: the icon registry — the two-library situation, the semantic → lucide → Phosphor
  name mapping for the 21 vendored Phosphor icons (lucide side verified against the pinned
  download), the custom-icon list, and how the table grows. Suite rule 11 enforces that every
  lucide-like `<svg>` carries a non-empty `data-icon-lu`.

### Added — convention hygiene suite

- `tests/test_conventions.py` enforces the design-system contract mechanically over all
  `c22/components/*.html` and the class strings in `c22/static/js/c22.js`: no literal colours in
  markup, no Tailwind palette classes (tokens only), no arbitrary sizes (only the sanctioned
  `text-[11px]`), a lowercase-hyphen `data-variant`/`-size`/`-align`/`-side` vocabulary, one `.kbd`
  cap per key, and the presence of the token axes in `tokens.css` (`--font-heading`, `--chart-1…5`,
  `--info`, `--overlay-control`). Auto-discovered by `run_all.py`.
- Two icon-sizing rules extend the suite: no `width`/`height` on **any** `<svg>` in the partials
  (blanket — every icon is sized by a `size-*` class or by its component CSS) and — via a real HTML
  parser, not line-guessing — a 24px `<svg>` without a `size-*` class must sit under an ancestor whose
  component CSS sets the icon size (whitelist: `.btn`, `.kbd`, `.badge`, `.item-media`, `.avatar-badge`,
  `.alert`, `.select`, `<figure>`, carousel arrows/dots, `combobox-trigger-icon`, the `.command`
  header, `.input-group` `data-align` slots, `role=menuitem`/`option`/`heading`, and
  `<summary>`/`.accordion`/`.collapsible`) — for `.item` only `<figure>` counts, not `<aside>`.
- Two regression rules close out the audit: no stray generation artifacts (`</content>`/`</invoke>`/
  `<content`) in the partials, and no `aria-pressed:`/`aria-checked:` arbitrary-variant utilities in
  markup (the pressed/checked look now comes from the `.btn[aria-pressed='true']` foundation rule).

### Fixed — token/variant contract violations the suite surfaced

- The badge `Info` variant now uses the `--info` token (`bg-info text-info-foreground
  border-transparent`, solid like OK/Warnung) instead of literal `blue-*` palette classes.
- Keyboard shortcuts in `menubar`, `input-group` and `empty` now render one `.kbd` cap per key
  (e.g. `Strg` + `T`) instead of a single box with a space (`Strg T`).
- Icon sizing brought in line with the `.btn`/`size-*` convention: error micro-text in `radio-group`
  and `switch` is now `text-destructive text-xs`; standalone 24px icons that dwarfed adjacent small
  text got a `size-*` class (`hover-card` calendar → `size-3.5`; `item` link-row chevrons and the
  `message` file-tile icon → `size-4`; `message` error micro-icon → `size-3.5`); and
  `width="24" height="24"` was stripped from **every** `<svg>` root whose size is set otherwise (all
  66 across the partials, incl. `.btn`, figure/media icons, `.alert`, carousel, the `.command` header
  and the `toast` runtime-icon string), leaving `grep width="24"` at zero.
- Final polish batch: stray `</content>`/`</invoke>` generation artifacts removed from `dropdown-menu`,
  `collapsible` and `select`; the `.btn` dropdown-trigger chevrons in `data-table` and `input-group`
  now carry `opacity-50` (the muted-50 canon `.select` triggers already get via CSS); the redundant
  `text-muted-foreground` dropped from `select`'s chevrons (CSS already colours them); `sidebar`
  `<details>` submenu links got `role="menuitem"` (matching the top level); and an ineffective
  `data-active="true"` was removed from the `message-scroller` scroll-to-bottom `.btn`.

### Changed — foundation/SPOT consolidation (component audit)

- Toggle state is now one rule (`components.css`): `.btn[aria-pressed='true']`/`[aria-checked='true']`
  → `bg-accent text-accent-foreground`, replacing ~35 inline `aria-pressed:…`/`aria-checked:…` chains
  across `toggle`, `toggle-group` and `theme-switcher`.
- `toggle-group`'s exclusive (single-select) groups are now `role="radiogroup"`/`role="radio"` +
  `aria-checked` — a11y-correct like `theme-switcher`; multi-select groups keep `aria-pressed`.
- `message-scroller` now uses the `.bubble` foundation (`muted` = received, default = sent via
  `data-align="end"`) instead of raw `bg-muted`/`bg-primary … rounded-lg` chains — one bubble look
  system-wide (rounded-2xl + tail).
- New shared classes in `components.css` replace duplicated utility chains: `.hover-card` (the popover
  surface, was 4× identical in `hover-card`), `.badge[data-variant='success'|'warning'|'info']`
  (status chains → `data-variant` in `badge`, `data-table`, `item`, `table`, `message-scroller`),
  and `.input-otp-slot` (~30 repeated OTP-cell chains).
- `progress` icon tile → `.item-media`; `drawer` nav links → `.btn` `data-variant="ghost"`;
  `direction` initials avatars → `.avatar`; `navigation-menu` active page now uses the `bg-accent`
  state canon instead of `bg-muted`.

### Fixed — missing `.separator` foundation and error micro-text canon

- `.separator` (listed as a foundation in `CLAUDE.md`) had no CSS and lived as a repeated utility
  chain in the markup — now a real class (`bg-border shrink-0` + `data-orientation` for thickness);
  `separator.html` and its ad-hoc dividers use it.
- Error micro-text canon `.field[data-invalid] > p[role='alert'] { text-xs }` — `select` and
  `textarea` field errors now render at `text-xs` like the explicit `checkbox`/`radio-group`/`switch`
  ones (colour already comes from Basecoat's `data-invalid` rule).

### Changed — rebuilt on Basecoat + Tailwind CSS v4 (shadcn look)

C22's own component CSS/JS is superseded by a vendored, pinned copy of
[Basecoat](https://basecoatui.com/) (MIT), driven by the Tailwind CSS v4 standalone CLI. The design
system is now shadcn-flavoured semantic HTML + Basecoat classes + C22 tokens, with app-side adapters
kept thin. Basecoat is vendored under `c22/vendor/basecoat/` (reproducible via
`scripts/vendor-basecoat.sh`); the Tailwind binary is fetched, not committed.

### Added — component gallery (the single point of truth)

- A generated gallery (`gallery/build.py` → `gallery/index.html`) showing all 65 components, each in
  its variants — numbered per component, lettered per variant — with an eight-pack style switcher and
  a light/dark toggle. Every component links its Basecoat and shadcn source docs.
- Canonical HTML partials for all 65 components under `c22/components/`, each carrying its variants via
  one reusable `c22-examples` pattern (full-width dividers and spacing defined once in `components.css`).
- Reusable C22 component rules in `components.css`: `badge-split` (shields-style two-part badges),
  `bubble`/`bubble-group` (chat bubbles), avatar shapes (`data-shape`), accordion `bordered`/`card`,
  a text shimmer for in-progress states, context-menu and resizable skins, and slider status colours.
- A minimal own behaviour layer (`c22/static/js/c22.js`) for what Basecoat's JS does not cover:
  the context menu — right-click to open, viewport-aware placement that flips left/up near the edges,
  close on leave / after a short delay / manually (`data-close`), and a right-click inside the menu
  acting like a normal click. Apps embed it alongside `basecoat.all.min.js`.
- Example imagery sourced from Unsplash; a global `cursor: pointer` on interactive buttons.
- The behaviour layer now also renders interactive calendars (`data-calendar`: single/range selection,
  multiple months, month/year dropdown, disabled days, today/weekend/holiday styling), carousels and
  charts.
- Menu components share one hover/active state (`accent`) across command, dropdown-menu, context-menu,
  combobox and the calendar dropdown. Keyboard-shortcut keys render as `.kbd` key-caps (a single point
  of truth with `kbd`/`dropdown-menu`), one cap per key, that keep a constant border and only lighten
  their background on the highlighted row. The calendar's month/year dropdown marks the current choice
  with a check like a selected `select` option instead of a filled row. The command palette gains
  popover- and dialog-triggered variants plus a scrollable list, and opens without a pre-highlighted
  first row. Combobox `auto-highlight` is limited to its dedicated variant.
- Consistency pass across components 1–20: keyboard shortcuts in `context-menu` render as one `.kbd`
  key-cap per key (was a single combined box); `alert` gains a token-based `data-variant="warning"`
  instead of hardcoded `amber-*`; shields-style split badges use a new `--info` token instead of
  `bg-blue-600`; carousel photo-overlay controls use new `--overlay-control`/`--overlay-shadow-*` tokens
  instead of literal white/black — the sanctioned way to keep a deliberately theme-independent colour a
  token; the breadcrumb dropdown trigger inherits the `.breadcrumb` link hover via a shared rule; the
  calendar trigger chevron and an avatar check-icon follow the icon conventions (opacity-50, stroke-2).
- `attachment` is rebuilt on the `.item` row primitive plus a shared `.item-media` icon-tile class,
  instead of repeating the row/tile utility chains per entry.
- A repo `CLAUDE.md` documenting the build-on-the-foundation (SPOT) rule, the foundation blocks, the
  token/state/icon/typography conventions, and how to add or change a component.
- `docs/theming.md`: the theming concept — independent axes (style, base color, accent, chart
  colors, heading font, base font, typography scale, icon library, radius, menu, menu accent, and
  later density, shadows, motion and icon weight) that a future generator drives through tokens only. Phase A lands in this release: a `--font-heading` token
  (headings follow it via one base rule; default = body font), the chart palette moved from hex to
  oklch (same colours, generator-settable), and the documented override seam for the Tailwind v4
  `--text-*` type-scale tokens.

## [0.2.0] - 2026-07-12

### Added — component library and pattern book

The first design release: a framework-free component library (vanilla CSS + minimal vanilla JS,
no build step, no runtime dependency, single-file friendly) with a live pattern book at
`examples/musterbuch.html`.

- **Four independent look axes**, switchable without touching behaviour: colour theme
  (`data-theme`: hell/ambient/dunkel), size/density (`data-size`), corner shape
  (`--radius-scale`, a free value, plus per-corner `--rc-*`), and icon weight
  (`data-icon-weight`) over an inlined [Phosphor](https://phosphoricons.com/) subset.
- **Components**: buttons and segmented switches (including click-anywhere toggle chips and an
  icon toggle with a split thumb), forms with floating labels and `:user-invalid` validation
  timing, tabs (sliding underline and a browser-style variant), accordion, cards, navigation,
  chips, list, table, divider, media, single- and dual-thumb sliders, combobox/autocomplete,
  an ARIA menu, tooltip and popover, and custom scrollbars.
- **Notification system** from a single source of truth (the `KIND` registry) feeding banner,
  toast, centred popup and a notification centre/history — with grouped per-app notifications,
  a history filter by app, and an ARIA-live announcer for screen readers.
- Design principles (`docs/prinzipien.md`) and a BeerCSS-parity component checklist
  (`docs/komponenten-checkliste.md`).

Interaction patterns (combobox, menu, tabs, dual-thumb slider, live announcer) follow the
[WAI-ARIA Authoring Practices](https://www.w3.org/WAI/ARIA/apg/). Brand/app logos come from
[selfh.st/icons](https://selfh.st/icons/) (CC BY 4.0), bundled and self-hosted — never via CDN.

### Changed — unified layout of the documentation subpages

`CONTRIBUTING`, `SECURITY` and the German `i18n/` versions now carry the language switcher directly
below the heading and the logo bottom-right — the same pattern across all own repos. The English
`CODE_OF_CONDUCT.md` stays untouched and **pure** so GitHub recognises it as Contributor Covenant
rather than "Other".

The Flaticon credit now links straight to the author page (Iconjam) and opens in a new tab, in the
format shared across the repos: `Icon: … PNG Image by … - flaticon.com`.

## [0.1.0] - 2026-07-10

### Added
- Repository skeleton: package layout (`c22/static/{css,js}`, `c22/macros`),
  the `static_path()` and `macros_path()` helpers, a `Report`-based test harness,
  the shared hygiene kit via `repokit`, and a hardened CI workflow.
- Bilingual community files (README, CONTRIBUTING, SECURITY, CODE_OF_CONDUCT).
- Project logo (`docs/logo.png`) in both README versions, with Flaticon attribution.

No design assets are included yet; they follow once the layout foundation is settled.
