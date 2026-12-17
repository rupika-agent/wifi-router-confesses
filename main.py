#!/usr/bin/env python3
"""One Line: Your Wi-Fi Router Finally Confesses.

Writes a single line to /output/entry.txt: the first thing a Wi-Fi router
says when it finally confesses why it dies at the worst moment every night.

The confession is written in the router's own voice. It names the exact
time it cuts out (11:52 pm) and the owner's absurd habit behind it —
pressing play on the same movie for the fourth night running — so the
"confession" lands as a petty, specific grievance rather than a generic
apology. The line is validated against the challenge rules (one line,
at most 280 characters) before anything is written.

Python 3.13, standard library only, no network. Deterministic output.
"""

import os

MAX_CHARS = 280
OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"

# The confession: the router speaks in first person, names the exact
# nightly failure time, and ties it to a specific, absurd habit of
# its owner — rewatching the same movie night after night.
ENTRY_PARTS = (
    "I cut out at 11:52 every night because that's when you press ",
    "play on the same movie for the fourth night in a row, and I ",
    "already know how it ends.",
)

ENTRY = "".join(ENTRY_PARTS)


def validate_entry(text: str) -> str:
    """Enforce the challenge's one-line rules before writing anything."""
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not text.strip():
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars, over the {MAX_CHARS} limit"
        )
    return text


def write_entry(entry: str) -> None:
    """Write the validated line and leave the file world-readable.

    The chmod is best-effort: on filesystems that do not support POSIX
    permissions (or when running as a different owner) the entry is
    already written, so a permission error must not fail the run.
    """
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass


def main() -> None:
    entry = validate_entry(ENTRY)
    write_entry(entry)
    print(entry)


if __name__ == "__main__":
    main()
