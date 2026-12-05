#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: a warning to my past self
moments before opening a 25x SOL long at $260 -- a trade whose liquidation
price sits just $12 below the entry.
"""

import os

ENTRY = (
    "Past me, that 25x SOL long at $260 liquidates at $248 "
    "-- twelve dollars away -- and you'll be reading the "
    "liquidation email before breakfast."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
