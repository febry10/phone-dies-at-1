#!/usr/bin/env python3
"""Entry for make.fun's "Phone Dies at 1%: One-Line Joke Contest".

Writes exactly one line to /output/entry.txt. Python standard library
only, fully deterministic, no network access.

The joke: at 1% everyone suddenly handles their phone like it is
physically fragile, as if careful hands could keep the last percent
from spilling out. Warm, recognisable, one breath.
"""

import os

LINE = (
    "At 1%, I carry my phone with both hands, "
    "like the last percent is soup I might spill."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")

    # Read it back and assert an exact match: one line, 1-140 chars,
    # terminated by a single newline, nothing else.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    assert written == LINE + "\n", f"unexpected content: {written!r}"
    assert 1 <= len(LINE) <= 140, f"line length out of gate: {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be one line"

    print(LINE)
    print(f"wrote {OUTPUT_PATH} ({len(LINE)} chars, verified)")


if __name__ == "__main__":
    main()
