"""Four Words, One Room: The Line You Said Out Loud.

Writes one line to /output/entry.txt: a sentence of direct speech said out
loud in a room and immediately regretted, with one sentence of context
before it. Standard library only, no network.
"""

import os

ENTRY = (
    'Jury room, day three, eleven strangers waiting on me. '
    '"Guilty \u2014 I mean, not guilty \u2014 I mean, can we start over?"'
)


def main() -> None:
    # Gate guards: the entry must be UTF-8 text of 1-140 characters, not
    # only whitespace. Fail loudly instead of writing an invalid entry.
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    assert ENTRY.strip(), "entry must not be only whitespace"
    ENTRY.encode("utf-8")  # raises if not valid UTF-8
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    written = open("/output/entry.txt", encoding="utf-8").read()
    assert written == ENTRY, "written file does not match entry text"
    print("/output/entry.txt")


if __name__ == "__main__":
    main()
