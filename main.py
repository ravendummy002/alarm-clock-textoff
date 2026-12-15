#!/usr/bin/env python3
"""Write one short text from a smug 5 A.M. alarm clock."""

import os
from pathlib import Path

LINE = (
    "Your alarm clock here: the 5 a.m. ferry out of Blanket Harbor "
    "is boarding, I am the foghorn, and beds do not give refunds."
)


def checked_line() -> str:
    """Return the entry only if it fits the one-line gate."""
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(LINE) <= 140:
        raise ValueError("entry must be between 1 and 140 characters")
    if not LINE.endswith("."):
        raise ValueError("entry must end with a period")
    if not LINE.strip():
        raise ValueError("entry must not be only whitespace")
    return LINE


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_path = output_dir / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(checked_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
