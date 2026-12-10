#!/usr/bin/env python3
"""The Printer Excuse Open — writes one funny excuse line to /output/entry.txt.

Stdlib only, deterministic, no network.
"""

import os

LINE = (
    "It printed the cover page, then decided the other nineteen pages "
    "could wait until after my deadline."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
