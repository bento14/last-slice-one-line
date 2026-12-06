#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes one line, in the voice of the last slice of pizza left in the box
that nobody took, to /output/entry.txt.
"""

import os

LINE = (
    "They did the maths on cutting me four ways, said 'nah', "
    "and shut the lid \u2014 so now I play every night "
    "to an audience of one fridge light."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
