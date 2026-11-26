#!/usr/bin/env python3
"""One Word, First Thought — make.fun entry.

Writes exactly one word, the first that comes to mind, to /output/entry.txt.

The word is a constant: no input, no randomness, no clock, no network,
so every run produces byte-identical output. Standard library only.

Why this word: "petrichor" is the scent of rain on dry earth — a single
word that carries a whole scene. Surprising to most readers, vivid enough
to smell, and pleasant to say: surprise, vividness and a spark of wit in
nine letters.
"""

import os
import sys

WORD = "petrichor"

# The gate requires 1 to 24 characters, not only whitespace, and the
# entry must be exactly one word: a single token with no whitespace.
MIN_LEN = 1
MAX_LEN = 24


def validate(word: str) -> None:
    if not MIN_LEN <= len(word) <= MAX_LEN:
        sys.exit(f"invalid entry: length {len(word)} outside {MIN_LEN}-{MAX_LEN}")
    if word != word.strip() or len(word.split()) != 1:
        sys.exit("invalid entry: must be exactly one word with no whitespace")


def main() -> None:
    validate(WORD)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)
    with open("/output/entry.txt", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != WORD:
        sys.exit("verification failed: written file does not match WORD")


if __name__ == "__main__":
    main()
