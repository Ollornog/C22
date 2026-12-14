"""scripts/build-gallery.sh: a failed Tailwind build fails the script, offline against a fake binary.

Why: the script judged Tailwind only by the word "Error" in its output. A missing tools/tailwindcss left a shell
message without that word ("not found" in a German shell: "nicht gefunden"), the loop went on and the script ended with
"10 Pack-CSS gebaut" (2026-11-17). Now a missing or non-executable binary stops the script first with a clear message,
and the exit code of Tailwind decides; the word "Error" stays a second net. This suite runs a copy of the script in a
throw-away tree with a fake gallery/build.py and a fake binary, so it needs neither Tailwind nor the network.
"""
from __future__ import annotations

import os
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKRIPT = ROOT / "scripts" / "build-gallery.sh"
PACKS = ROOT / "c22" / "static" / "css" / "packs"

fehler = 0


def pruef(ok: bool, text: str) -> None:
    global fehler
    print(f"  {'✓' if ok else '✗'} {text}")
    if not ok:
        fehler += 1


def main() -> int:
    with tempfile.TemporaryDirectory() as t:
        repo = Path(t) / "repo"
        (repo / "scripts").mkdir(parents=True)
        shutil.copy(SKRIPT, repo / "scripts" / "build-gallery.sh")
        shutil.copy(ROOT / "scripts" / "token_file.py", repo / "scripts" / "token_file.py")
        (repo / "c22").mkdir()
        for name in ("__init__.py", "axes.py"):   # the colour layers read the axis register
            shutil.copy(ROOT / "c22" / name, repo / "c22" / name)
        (repo / "gallery").mkdir()
        (repo / "gallery" / "build.py").write_text("print('pages')\n", encoding="utf-8")
        shutil.copytree(PACKS, repo / "c22" / "static" / "css" / "packs")
        (repo / "tools").mkdir()
        binary = repo / "tools" / "tailwindcss"
        css = repo / "c22" / "static" / "css"

        def fake(text: str, rc: int, executable: bool = True) -> None:
            # Writes the -o target, prints TEXT and ends with RC, as Tailwind would.
            binary.write_text('#!/bin/sh\nwhile [ "$1" != "-o" ]; do shift; done\n'
                              f'echo "/* built */" > "$2"\necho "{text}"\nexit {rc}\n', encoding="utf-8")
            mode = binary.stat().st_mode
            binary.chmod(mode | stat.S_IEXEC if executable else mode & ~(stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH))

        def lauf() -> subprocess.CompletedProcess:
            for alt in css.glob("c22-*.css"):
                alt.unlink()
            env = {**os.environ, "LC_ALL": "C"}
            return subprocess.run(["bash", str(repo / "scripts" / "build-gallery.sh")], env=env,
                                  capture_output=True, text=True)

        r = lauf()
        pruef(r.returncode != 0 and "tools/tailwindcss" in r.stderr and "fetch-tailwind" in r.stderr
              and "gebaut" not in r.stdout,
              "binary missing: fails, names tools/tailwindcss and scripts/fetch-tailwind.sh, reports nothing built")
        fake("", 0, executable=False)
        r = lauf()
        pruef(r.returncode != 0 and "tools/tailwindcss" in r.stderr and "gebaut" not in r.stdout,
              "binary not executable: fails with the same message")
        fake("Can't resolve './missing.css'", 1)
        r = lauf()
        pruef(r.returncode != 0 and "Exit 1" in r.stderr and "gebaut" not in r.stdout,
              "Tailwind ends with 1 and prints no 'Error': the exit code fails the script")
        fake("Error: Cannot apply unknown utility class", 0)
        r = lauf()
        pruef(r.returncode != 0 and "gebaut" not in r.stdout,
              "Tailwind prints 'Error' but ends with 0 (older versions): still fails")
        fake("", 0)
        r = lauf()
        gebaut = sorted(p.name for p in css.glob("c22-*.css") if not p.name.startswith(("c22-tokens-", "c22-color-")))
        packs = sorted(p.stem for p in PACKS.glob("*.css"))
        pruef(r.returncode == 0 and "Pack-CSS" in r.stdout and len(gebaut) == len(packs),
              f"Tailwind ends with 0 and says nothing wrong: succeeds, one CSS per pack ({len(gebaut)})")
        tokens = sorted(p.name for p in css.glob("c22-tokens-*.css"))
        pruef(tokens == sorted(f"c22-tokens-{p}.css" for p in packs),
              f"next to every pack its pure token file (T-21): {len(tokens)} of {len(packs)}")
        farben = sorted(p.name for p in css.glob("c22-color-*.css"))
        pruef(farben == ["c22-color-ankaa.css", "c22-color-spica.css"],
              f"a colour layer for every brand pack (T-26): {farben}")
    print(f"\n  {'ok' if not fehler else f'{fehler} failed'}")
    return 1 if fehler else 0


if __name__ == "__main__":
    sys.exit(main())
