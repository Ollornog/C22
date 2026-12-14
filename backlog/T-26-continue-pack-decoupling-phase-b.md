---
type: Task
title: Continue pack decoupling, phase B
status: erledigt
id: T-26
milestone: M-3
created: '2026-11-22'
---
# T-26 — Continue pack decoupling, phase B

The first pure token pack is the start (the gallery build composes own packs as a vendor pack plus a token layer). Next step per docs/theming.md: also detach base color and accent from the vendor packs. Migrated from the old framework plan (2026-07-20); status not re-verified.

**Check (2026-12-14, s18-c22):** the step named here is already true. No vendored style pack (`vendor/basecoat/dist/
styles/*.css`) and no form pack (`packs/{vega,nova,maia,lyra,mira,luma,sera,rhea}.css`) sets a colour token: they carry
`--radius`, `--chart-bar-radius`, slider sizes, shadows, stroke, motion, density. Base colour and accent come only from
`base.css` + `tokens.css` and from the brand packs (`spica`, `ankaa`), which ride on the vega form (`@c22-form`).
What phase B still lacks is the free combination: any colour set on any form (e.g. lyra form with spica colours). Way:
split each brand pack by the axes in `c22/axes.py` (base-color, accent, status, chart, menu, menu-accent = colour layer;
the rest = form), build `c22-color-<name>.css` as a pure token layer (scripts/token_file.py can reuse its parser), and
give the gallery a second switch "Farben". That is a visible change of the published gallery (a new switch, a new URL
parameter) — wants an owner's yes before it is built.

**Done (2026-12-14, owner's yes the same day):** colour layers `c22-color-<pack>.css` for the brand packs
(`scripts/token_file.py --colors`, colour axes and `FARB_ZUSATZ` in `c22/axes.py`), loaded after any pack; gallery
switch "Farben/Colours" (`?color=`). Docs: `docs/theming.md#colour-sets`. Tests: `tests/test_token_file.py`,
`tests/test_axes.py` part E, browser check `farbe_und_form`, reference images `lyra+ankaa` and `maia+spica`.
