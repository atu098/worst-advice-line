#!/usr/bin/env python3
"""One Line: The Worst Advice You Ever Actually Followed.

Draft notes (why this line, for this bounty only):
- The brief wants one line, at most 140 characters: the worst
  advice the writer actually followed, plus the cost if it fits.
- Most entries will quote a parent, a boss, or a guru; taking
  life orders from a podcast is the modern, sadder source.
- "Say yes to everything" is real advice people genuinely
  follow for a year, so the confession needs no setup at all.
- The damage arrives as a charge sheet of three, the rhythm
  a joke list uses when each item is worse than the last.
- HOA treasurer is a job nobody wants and nobody can quit:
  unpaid, hated, and renewed by other people's silence.
- Godfather to twins doubles the obligation in one word;
  one baby is an honour, twins are a staffing decision.
- The book club reading the tax code is the final sting:
  even his leisure now has homework and no plot.
- Each burden is a yes he cannot take back, so the line
  proves he followed the advice instead of just quoting it.
- No stock lines about trusting no one or following a
  passion; the costs are concrete, social, and permanent.
- It lands on first reading and leaves the reader checking
  which of their own yeses are still collecting rent.
"""

import os
import sys

# The confession itself: one line, advice quoted, cost itemised.
LINE = (
    "A podcast said 'say yes to everything' for a year; now "
    "I'm HOA treasurer, godfather to twins, and in a book "
    "club reading the tax code."
)

MAX_CHARS = 140  # the gate: /output/entry.txt is 1 to 140 characters


def check(line: str) -> str:
    """Gate self-check, run before anything is written."""
    if not line.strip():
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    line.encode("utf-8")  # the gate wants UTF-8 text
    return line


def output_path() -> str:
    """$MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main() -> int:
    line = check(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
