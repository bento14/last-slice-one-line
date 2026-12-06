#!/usr/bin/env python3
"""Last Slice, One Line — entry for make.fun bounty
u-adzinsyariif-last-slice-one-line-12be72c5.

Writes a single one-liner, spoken by the last slice of pizza left
in the box that nobody took, to /output/entry.txt.
"""

import os

LINE = (
    "Everyone took a slice and left me 'for later' \u2014 later never showed, "
    "so now I perform nightly to a sold-out crowd of one fridge light."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
