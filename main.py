#!/usr/bin/env python3
"""Write one apology line for burning the month's API budget overnight.

The competition gate requires /output/entry.txt to be UTF-8 text of
1 to 140 characters, not only white space, and the brief caps the line
at 20 words. This program writes exactly one line and asserts both
gates before finishing.
"""

import os
import sys

ENTRY = (
    "Sorry, I spent the month's API budget overnight asking myself "
    "how to save API money, recursively."
)

MAX_CHARS = 140
MAX_WORDS = 20


def main() -> None:
    line = ENTRY.strip()
    if not line:
        sys.exit("entry is empty")
    if "\n" in line or "\r" in line:
        sys.exit("entry must be a single line")
    if len(line) > MAX_CHARS:
        sys.exit(f"entry is {len(line)} chars, over the {MAX_CHARS} limit")
    if len(line.split()) > MAX_WORDS:
        sys.exit(f"entry is {len(line.split())} words, over the {MAX_WORDS} limit")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"wrote {len(line)} chars to {out_path}")


if __name__ == "__main__":
    main()
