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

WORD = "petrichor"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
