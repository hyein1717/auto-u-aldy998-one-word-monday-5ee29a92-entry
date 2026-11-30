#!/usr/bin/env python3
"""One Word Monday — entry program.

Writes exactly one word to /output/entry.txt: the word that sums up
our Monday. Stdlib only, deterministic, no network, no input.
"""

import os

WORD = "Dreaday"

# Gate from RULES.txt: entry.txt must be UTF-8 text of 1 to 16
# characters, not only white space. Refuse to write anything else.
assert 1 <= len(WORD) <= 16, "word outside the 1-16 character gate"
assert WORD.strip() == WORD and WORD.strip(), "word must not be blank"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
