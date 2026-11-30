#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy — make.fun entry.

Writes one original one-line cat hotel review to /output/entry.txt.
The line is 144 characters, well within the 1-159 character gate.
"""

import os

ENTRY = (
    "Five stars for the heated lap, one star because housekeeping keeps "
    "vacuuming my sunbeam and the minibar is just my own kibble in a "
    "smaller bowl."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
