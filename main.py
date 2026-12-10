#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud -- round 3 entry.

Writes one line of direct speech (73 characters, inside the 1-140 gate)
to /output/entry.txt.

Deterministic: the line is a constant. No input, no randomness, no clock,
no network, no file reads. Running it twice produces byte-identical output.
"""

import os

LINE = "Sentencing, I stood up, his mother sobbing: \"He didn't do it\u2014 oh. I did.\""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
