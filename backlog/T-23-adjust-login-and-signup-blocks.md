---
type: Task
title: Adjust login and signup blocks
status: erledigt
id: T-23
milestone: M-3
created: '2026-11-22'
---
# T-23 — Adjust login and signup blocks

Blocks in c22/blocks/login-signup/. Detailed requirements come from the owner. Migrated from the old framework plan (2026-07-20); status not re-verified.

**Done (2026-12-14, owner's yardsticks via the sprint master, no detailed spec):**
- Looked at the real consumer first: TinySesam's sign-in, TOTP, sign-up, login-link and approval pages.
- New `sign-in-methods.html`: password + passkey + provider ("Mit PocketID anmelden") in one card, one-time code (TOTP)
  with `inputmode="numeric"` + `autocomplete="one-time-code"`, approval on another device (state in words + icon,
  the number to compare).
- New `sign-in-states.html`: error (`.alert[role=alert]`, the field `aria-invalid` + `aria-describedby` on the
  message), loading (`aria-busy`, disabled button with a turning icon and a word), locked (warning with lock, fields
  disabled), success (with a way on if the redirect does not happen).
- New `forgot-password.html`: request (hint before the field), sent (never says whether the account exists), new
  password (hidden `autocomplete="username"` so a password manager stores it for the right account).
- `signup.html`: closed (a message instead of the form) and by invitation (e-mail read-only from the invitation).
- `login.html`: the error line got its icon, the passkey button too (a state never by colour alone).
- Show-password button: `hidden` in the markup, c22.js shows it when it wires it — without JavaScript no dead button.
- Hints stand before their field (read before typing, not only after an error).
- Example copy stays German as everywhere in the gallery (repo convention); the gallery chrome is de/en.
- Browser check `anmeldung` (labels, autocomplete, describedby targets, no inline style/script, states with word and
  icon, loading, the toggle with and without JavaScript); mutations: toggle not shown, wrong autocomplete — both red.
