#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You.

One line, 25 words or fewer, in the voice of a battery at 3%: a deadpan
witness to the whole day.  The joke is built from one specific, ordinary
detail -- six hours next to a charger, spent watching a stranger renovate
a kitchen -- and ends on the battery quitting rather than dying.

Deterministic, Python standard library only: writes the line to
/output/entry.txt (override with ENTRY_TXT for local testing).
"""

import os

LINE = (
    "3% left. You had a charger, a cable, and six hours, and chose a "
    "stranger's kitchen renovation. I'm not dying, I'm leaving."
)


def main() -> None:
    assert len(LINE.split()) <= 25, "over the 25-word limit"
    assert 1 <= len(LINE) <= 200, "outside the 1-200 character gate"
    out = os.environ.get("ENTRY_TXT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
