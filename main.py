#!/usr/bin/env python3
"""The Printer Excuse Open — writes one excuse line to /output/entry.txt.

Pure Python standard library only. Deterministic: the same line every run.
"""

import os

MAX_CHARS = 160

LINE = "The printer printed page one perfectly, counted the other forty-nine behind it, and retired on the spot."

assert 1 <= len(LINE) <= MAX_CHARS, "excuse line must be 1-160 chars"


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
