#!/usr/bin/env python3
"""The Printer Finally Answers — make.fun entry.

Writes one line, in the office printer's own voice, to /output/entry.txt.
Standard library only, no network, deterministic.
"""

import os

LINE = (
    "I counted every sheet: 214,003. "
    "All of them crooked, all of them yours. "
    "I am not jammed. I am on strike."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
