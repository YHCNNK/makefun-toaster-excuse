#!/usr/bin/env python3
"""A toaster, caught red-handed, explains itself in one line."""

import os

# The dial was yours. The shower was yours. The evidence is mine.
EXCUSE = (
    "Sorry — you set me to 5, left for a 'quick' shower, "
    "and came back 20 minutes later expecting golden. "
    "I delivered evidence."
)

ENTRY_PATH = "/output/entry.txt"


def file_the_confession(text):
    """Best-effort: leave a copy in /output, never crash if we can't."""
    try:
        parent = os.path.dirname(ENTRY_PATH)
        if parent:
            os.makedirs(parent, exist_ok=True)
        with open(ENTRY_PATH, "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        # No writable /output (local run, sandbox, whatever) —
        # the excuse still stands, so stay quiet and carry on.
        pass


def main():
    print(EXCUSE)
    file_the_confession(EXCUSE)


if __name__ == "__main__":
    main()

# The toaster did not ruin breakfast; it merely documented your optimism about time.
# Setting 5 is a promise; a twenty-minute shower is a plot twist.
