---
type: Task
title: Prose container for rendered Markdown (elements without classes)
status: offen
id: T-27
milestone: M-2
points: 5
created: '2026-12-14'
---
# T-27 — Prose container for rendered Markdown (elements without classes)

From DashMyBoard M-2 (2026-12-14): a Markdown renderer emits plain h1-h4, p, ul/ol, blockquote, pre/code, table, hr, img without utilities. .typeset only sets measure, leading and flow; the look of the elements comes from utilities per element, which a renderer cannot write. Needed: a variant of .typeset that styles the elements by descendant selectors (model: the document column of the workspace). Touches the repo convention 'no .prose wrapper' - the variant extends .typeset instead of adding a class.
