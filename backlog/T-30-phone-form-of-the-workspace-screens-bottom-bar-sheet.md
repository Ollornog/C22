---
type: Task
title: 'Phone form of the workspace: screens, bottom bar, sheet, round plus (UnderDoc)'
status: erledigt
id: T-30
milestone: M-2
points: 3
created: '2026-12-29'
---
# T-30 — Phone form of the workspace: screens, bottom bar, sheet, round plus (UnderDoc)

From UnderDoc T-105 (2026-12-29, variant A of its phone mockups): below md the workspace lays nav2 and nav3 over the
window as narrow columns beside nav1, with entries of 30 to 34px. A phone needs screens instead: nav2, a collection and
the document each fill the width, Back goes one level up, nav1 becomes a bar at the bottom, a long press opens the menu
as a sheet from the bottom, and a round plus above the bar makes something new. Every row is at least 48px high.

**Done (2026-12-29):** `data-form="phone"` on `.workspace` (components.css, opt-in, below md only): `data-screen` picks
nav2, nav3 or the windows for row 2; `.workspace-top` is the head of the screen (Back, an `h2` that cuts off, actions);
`nav.tab-bar` is row 3 of the grid instead of fixed; `.btn[data-fab]` is round at the bottom end of the screen; a
`.context-menu` is a sheet over a dimmed screen; rows, entries of the bar and menu entries 48px; lists keep room below
their end for the plus. Block `blocks/navigation/workspace-phone.html`, browser check `handy_form` (also: a workspace
without the attribute keeps nav1, and from md on nothing applies).
