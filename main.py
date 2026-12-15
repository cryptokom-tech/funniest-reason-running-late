#!/usr/bin/env python3
"""Write one short text - the funniest excuse for running late today -
to /output/entry.txt.

No network, no input files, no randomness: every run produces
byte-identical output.
"""

import os

LINE = "Sorry I'm late \u2014 my GPS rerouted me through a parade and now I'm legally part of a marching band."

# The gate requires 1-200 characters of UTF-8 text, not only white space.
assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry line outside the 1-200 char gate"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
