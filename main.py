#!/usr/bin/env python3
"""Write one short text - the funniest excuse for running late today -
to /output/entry.txt.

No network, no input files, no randomness: every run produces
byte-identical output.
"""

import os

LINE = "Sorry I'm late \u2014 my GPS rerouted me through a parade and now I'm legally part of a marching band."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
