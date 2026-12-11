#!/usr/bin/env python3
"""It Works on My Machine: One Line Excuse.

Writes one line -- the excuse that comes right after "it works on my
machine" -- to /output/entry.txt.
"""

import os

# Final: em-dash beat before the kicker so the double-click lands
# as the punchline in a single read; everything else unchanged.
LINE = "because my laptop's cache still thinks it's Tuesday's rehearsal \u2014 and the client double-clicked at 10:03 a.m."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
