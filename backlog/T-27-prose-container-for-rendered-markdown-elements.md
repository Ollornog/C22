---
type: Task
title: Prose container for rendered Markdown (elements without classes)
status: verworfen
id: T-27
milestone: M-2
points: 5
created: '2026-12-14'
---
# T-27 — Prose container for rendered Markdown (elements without classes)

From DashMyBoard M-2 (2026-12-14): a Markdown renderer emits plain h1-h4, p, ul/ol, blockquote, pre/code, table, hr, img without utilities. .typeset only sets measure, leading and flow; the look of the elements comes from utilities per element, which a renderer cannot write. Needed: a variant of .typeset that styles the elements by descendant selectors (model: the document column of the workspace). Touches the repo convention 'no .prose wrapper' - the variant extends .typeset instead of adding a class.

**Note (2026-12-14, s18-c22):** not built in S18. Model in the repo: the document column of the workspace styles plain
elements by descendant selectors (`.workspace-main > section > article > h2 …`). Proposal: a variant on `.typeset`
(e.g. `data-source="markdown"`) that gives h1–h4, p, lists, blockquote, inline code, pre (code-block look), table
(`.table` look), hr, img and links their canon look by descendant selectors, taken from `c22/typeset/prose.html`.
Open point: CLAUDE.md says "no .prose-style wrapper class" — the variant extends `.typeset` rather than adding a class,
but it is a change of that convention and wants an owner's yes.

**Rejected (owner, 2026-12-14):** the rule "no .prose-style wrapper" stays. C22 styles semantic HTML through utilities per
element; a container that styles plain elements by descendant selectors would be the second way the rule excludes.
DashMyBoard styles its rendered Markdown itself (its own concern, like any app's content).
