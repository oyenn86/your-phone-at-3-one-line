#!/usr/bin/env python3
"""Deliver one last chaotic sentence before the battery gives up.

Running this file does exactly one job: it stores the entry line,
followed by a newline, in entry.txt inside the output directory
chosen by the environment. Nothing is printed to the entry file
besides that line, and nothing about the line is generated.
"""

import os
import sys
from pathlib import Path


# Kept as two joined pieces purely so the source stays readable
# on a narrow screen; joined together they form the exact entry,
# including the capitalised YOU and the final full stop.
FIRST_HALF = "I'm at 3%, so one last act of chaos: I'll like your ex's "
SECOND_HALF = "2019 post, and YOU can explain it at my funeral."
ENTRY_LINE = FIRST_HALF + SECOND_HALF

LOWEST_ALLOWED = 1
HIGHEST_ALLOWED = 140


def guard_the_length(candidate):
    """Stop early when the sentence breaks the size or shape rules.

    Besides the character budget, the entry has to be a single
    clean line: no line breaks inside it and no stray whitespace
    clinging to either end, since either would change how the
    stored text reads back.
    """
    if candidate != candidate.strip():
        raise ValueError("the entry line has surrounding whitespace")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("the entry line must stay on one line")
    counted = len(candidate)
    if counted < LOWEST_ALLOWED:
        raise ValueError("the entry line must not be empty")
    if counted > HIGHEST_ALLOWED:
        raise ValueError(
            f"the entry line has {counted} characters, "
            f"more than the {HIGHEST_ALLOWED} allowed"
        )
    return counted


def resolve_destination():
    """Use MAKEFUN_OUTPUT_DIR when set, otherwise fall back to /output."""
    from_environment = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    chosen = Path(from_environment) if from_environment else Path("/output")
    return chosen / "entry.txt"


def save_the_entry():
    """Check the line, create the folder if needed, and write the file."""
    guard_the_length(ENTRY_LINE)
    destination = resolve_destination()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    return destination


def run():
    """Entry point that reports success or failure without fuss."""
    try:
        written = save_the_entry()
    except (OSError, ValueError) as error:
        print(f"failed to save the entry: {error}", file=sys.stderr)
        return 1
    print(f"saved {len(ENTRY_LINE)} characters into {written}")
    return 0


if __name__ == "__main__":
    sys.exit(run())
