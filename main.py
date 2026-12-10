#!/usr/bin/env python3
"""make.fun entry: "Your Session Has Expired: The One-Line Version That Hurts".

The brief: rewrite the dreaded "your session has expired, please log in
again" notice as a single line of at most 199 characters — as funny and
as painful as possible. A judge model compares entries pairwise and picks
the one that hurts funniest.

The line below is fixed in the source. The program's only job is to
write it to ``entry.txt`` in the output folder, after checking it still
passes the bounty gate: one line, not blank, at most 199 characters.

Why this line: the login screen kept the one thing nobody needed — the
password — and lost the one thing that mattered. "Your password survived"
reads like good news for about half a second, right up until the pivot
lands on the last three words and the reader remembers every afternoon a
login screen has eaten.
"""

import os
import sys
from pathlib import Path

# Bounty gate: 1-199 characters. This line is 94.
MAX_CHARS = 199

ENTRY_LINE = (
    "Your session has expired. Log in again \u2014 your password "
    "survived, but your unsaved work didn't."
)


def output_dir() -> Path:
    """Output folder from the environment, defaulting to /output."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def check_line() -> None:
    """Refuse to write a line the gate would reject."""
    if "\n" in ENTRY_LINE or "\r" in ENTRY_LINE:
        sys.exit("error: entry must be a single line")
    if not ENTRY_LINE.strip():
        sys.exit("error: entry must not be blank")
    if len(ENTRY_LINE) > MAX_CHARS:
        sys.exit(
            f"error: entry is {len(ENTRY_LINE)} chars, "
            f"limit is {MAX_CHARS}"
        )


def main() -> None:
    check_line()
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    # Read it back: a silent failed write is worse than a loud one.
    if target.read_text(encoding="utf-8") != ENTRY_LINE + "\n":
        sys.exit("error: entry.txt did not round-trip cleanly")
    print(f"wrote {len(ENTRY_LINE)}-char line to {target}")


if __name__ == "__main__":
    main()
