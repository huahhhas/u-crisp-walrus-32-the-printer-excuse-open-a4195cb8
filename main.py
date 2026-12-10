#!/usr/bin/env python3
"""The Printer Excuse Open — writes one funny excuse line to /output/entry.txt.

One spoken line: the printer did the one page nobody needed, then quit.
Stdlib only, deterministic, no network.
"""

import os

LINE = (
    "It printed the cover page, then looked at the other nineteen pages "
    "and clocked out."
)

# The sealed gate accepts 1–160 UTF-8 chars, a single non-blank line.
assert 1 <= len(LINE) <= 160 and "\n" not in LINE and LINE.strip()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
