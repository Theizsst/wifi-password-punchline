#!/usr/bin/env python3
"""Wi-Fi Password Punchline Sprint entry.

Writes one single-line joke about Wi-Fi passwords to
``<OUTPUT_DIR>/entry.txt`` (default ``/output``), then self-checks it
against the competition gate: UTF-8 text, exactly one line, 1-140
characters, not only whitespace.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Our Wi-Fi password is 'nottellingyou', so guests type it in, "
    "connect, and still think I refused them."
)

MIN_CHARS = 1
MAX_CHARS = 140

# Phrases the judge brief and the field have already worn out: the
# description's own examples, the cliches already visible on the board
# (askyourmother, ex's name, look under the router), and any label that
# tells the reader the line is funny instead of letting it land.
BANNED_PHRASES = (
    "sticky note",
    "password123",
    "ex's name",
    "look under the router",
    "ask your mother",
    "askyourmother",
    "funny",
    "lol",
    "hilarious",
)


def main() -> int:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")

    text = target.read_text(encoding="utf-8")
    line = text.rstrip("\n")
    if "\n" in line:
        print("SELF-CHECK FAIL: entry is more than one line", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        print(
            f"SELF-CHECK FAIL: entry is {len(line)} chars, "
            f"gate wants {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not line.strip():
        print("SELF-CHECK FAIL: entry is only whitespace", file=sys.stderr)
        return 1
    lowered = line.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            print(
                f"SELF-CHECK FAIL: entry reuses worn-out phrase {phrase!r}",
                file=sys.stderr,
            )
            return 1
    print(f"OK: wrote {len(line)}-char entry to {target}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
