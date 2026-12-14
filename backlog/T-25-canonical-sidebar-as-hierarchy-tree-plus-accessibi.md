---
type: Task
title: Canonical sidebar as hierarchy tree plus accessibility review
status: erledigt
id: T-25
milestone: M-3
created: '2026-11-22'
---
# T-25 — Canonical sidebar as hierarchy tree plus accessibility review

A summary row that navigates and expands at the same time (an app solves it with htmx and a capture guard). Document it as a pattern in the sidebar component and review accessibility. Migrated from the old framework plan (2026-07-20); status not re-verified.

**Done (2026-12-14):** pattern `li[data-tree]` in `c22/components/sidebar.html` (example "Hierarchiebaum"), rules in
`components.css`, open-on-follow in `c22.js`, row in CLAUDE.md.

Accessibility review (the reason the pattern is two controls):
- A link inside `summary` is a nested interactive element: `summary` is exposed as a disclosure button, screen readers
  announce the button and may not reach the link, and a click does two things at once. The app solution (htmx on the
  summary with a capture guard) has exactly this problem.
- The WAI-ARIA disclosure navigation pattern with top-level links uses a link plus a separate disclosure button. Here
  the button is the native `summary`: expanded state, Enter/Space and focus come from the browser, without JavaScript.
- The arrow carries its name (`aria-label="Unterpunkte von …"`); Tab goes link, arrow, next entry. The open page keeps
  `aria-current="page"` on its link. Checked in Chrome's accessibility tree by the browser suite (`sidebar_baum`).
- Not done: a full `role="tree"` with arrow-key navigation. A sidebar is navigation, not a tree widget; the disclosure
  pattern is the lighter and recommended one.
