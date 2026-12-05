#!/usr/bin/env python3
"""One Line to Your Past Self Before That Trade.

Writes exactly one line to /output/entry.txt: the warning I wish I could
send back to myself moments before that one leveraged long.

The line is addressed directly to past-me, names the exact trade (a 20x
SOL long at $238, placed at 2am), and names the exact outcome (liquidated
by breakfast) - specific enough that it might actually have stopped it.
"""

import os

LINE = (
    "Hey, past me - put the phone down: that 20x SOL long at $238 "
    "at 2am liquidates you by breakfast, and 'just this once' was "
    "never a strategy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
