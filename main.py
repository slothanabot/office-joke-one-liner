#!/usr/bin/env python3
"""One-Line Office Joke Laugh-Off — make.fun entry (program/v1).

Writes exactly one original one-line office joke to entry.txt.

The joke turns the corporate mantra "bring your whole self to work"
inside out: if the whole self is welcome, then burnout — the part of
the self the office actually created — shows up as an employee too,
complete with badge, desk and parking space.

Pure Python 3 standard library. No network, no files read outside the
repository, fully deterministic: every run writes byte-identical output.
"""

import os
from pathlib import Path

JOKE = (
    "HR told me to bring my whole self to work, so my burnout now has "
    "a badge, a desk, and a parking space."
)


def choose_output_dir() -> Path:
    """Honour $MAKEFUN_OUTPUT_DIR, fall back to /output, then ./out."""
    requested = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if requested:
        return Path(requested)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("./out")


def main() -> None:
    if not 1 <= len(JOKE) <= 200:
        raise ValueError("joke must be 1-200 characters")
    if "\n" in JOKE or "\r" in JOKE:
        raise ValueError("joke must be a single line")
    target = choose_output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(JOKE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
