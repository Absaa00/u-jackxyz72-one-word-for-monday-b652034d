#!/usr/bin/env python3
"""One Word for Monday — make.fun bounty entry.

The brief asks for a single word to stand in for Monday: no pitch, no
explanation, just the word itself. This program writes exactly that word
to /output/entry.txt.

The word is "Launchday": Monday is the day the week launches. It keeps the
familiar weekday shape (it ends in "day"), and it reframes the dreaded
first day as a beginning with momentum instead of a chore to survive.

Deterministic, standard library only, no network access.
"""

import os
import sys

WORD = "Launchday"


def main() -> int:
    os.makedirs("/output", exist_ok=True)
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(WORD + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# Finisher revision: single-word deterministic output, stdlib only, no network.
