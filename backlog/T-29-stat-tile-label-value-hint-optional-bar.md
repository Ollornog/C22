---
type: Task
title: 'Stat tile: label, value, hint, optional bar (DashMyBoard)'
status: erledigt
id: T-29
milestone: M-2
points: 2
created: '2026-12-14'
---
# T-29 — Stat tile: label, value, hint, optional bar (DashMyBoard)

From DashMyBoard M-2 (2026-12-14): a single figure as a tile - label, value in tabular figures, a muted hint, optionally a progress.progress bar. Base: blocks/data-entry/stat-row.html (three values). Gallery shows it light/dark/narrow.

**Done (2026-12-14):** block `c22/blocks/data-entry/stat-tile.html`: `.card[data-size=sm]`, label as heading, value in
tabular figures, muted hint, optional `progress.progress` (value/max, no inline style; the "progress without `style=`"
wish was already met by T-15). Browser check `dmb_bausteine`.
