#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single line to /output/entry.txt: the first thing a Wi-Fi router
says when it finally confesses why it dies at the worst moment every night.
Python 3.13, standard library only, no network. Deterministic output.
"""

import os

ENTRY = (
    "I cut out at 11:52 every night because that's when you start "
    "the same movie for the fourth night in a row, and I already "
    "know how it ends."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
