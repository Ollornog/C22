---
type: Task
title: Widget card with live and error state (DashMyBoard)
status: erledigt
id: T-28
milestone: M-2
points: 3
created: '2026-12-14'
---
# T-28 — Widget card with live and error state (DashMyBoard)

From DashMyBoard M-2 (2026-12-14): a card that holds one widget and shows its state - loading, live (with the time of the last update), stale, error (message, retry) - without colour alone and without inline style.

**Done (2026-12-14):** block `c22/blocks/data-entry/widget-card.html`: `.card[data-state=loading|live|stale|error]`, the
state as a badge in words with an icon in a `role="status"` head, `aria-busy` + `.skeleton` while loading, `.alert` +
retry button on error, `<time datetime>` for the last update. No new CSS, no inline style. Browser check `dmb_bausteine`.
