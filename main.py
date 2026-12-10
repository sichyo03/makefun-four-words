"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech, said out loud in a room and immediately
regretted, to /output/entry.txt.
"""

import os

ENTRY = "Waiting room full, I called the name. \"Mrs. Cole, I'm so sorry\u2014 oh. You're not the Coles.\""


def main() -> None:
    # Gate guards: the entry must be 1-140 chars of non-whitespace UTF-8 text.
    assert 1 <= len(ENTRY) <= 140, "entry must be 1-140 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    ENTRY.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
