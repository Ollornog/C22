---
type: Task
title: Close the chart engine gaps
status: erledigt
id: T-24
milestone: M-3
created: '2026-11-22'
---
# T-24 — Close the chart engine gaps

In wireChart (c22/static/js/c22.js): horizontal bars, stacked areas, full pie. The limits are documented honestly in the file headers of the bar, area and donut chart blocks. Migrated from the old framework plan (2026-07-20); status not re-verified.

**Done (2026-12-14):** `orientation: "horizontal"` for `bar`/`bars`/`stacked` (`chartBarsHorizontal` in `c22.js`),
`area: "stacked"` for `line`/`smooth`, `area: true` fills every series. The full pie already existed (`type: "pie"`,
`inner: 0`). Gallery: bar and area chart tabs; browser checks in `tests/test_visual.py` (`verhalten`).
