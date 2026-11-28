#!/usr/bin/env python3
"""The Printer Finally Answers — make.fun entry.

Writes one line, in the office printer's own voice, to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

# The printer's voice, in three beats: the tally (it has been keeping count),
# the accusation (the crooked pages were never its fault), and the punchline
# (refusing the jammed excuse and choosing a strike instead).
LINE_SEGMENTS = (
    "I counted every sheet: 214,003. ",
    "All of them crooked, all of them yours. ",
    "I am not jammed. I am on strike.",
)

LINE = "".join(LINE_SEGMENTS)


MAX_LINE_LEN = 240


def validate_line(line: str) -> None:
    """Guard: the entry must be a single non-blank line within the cap."""
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if len(line) > MAX_LINE_LEN:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_LINE_LEN}-char cap"
        )


def main() -> None:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
