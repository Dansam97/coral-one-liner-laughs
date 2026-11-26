#!/usr/bin/env python3
"""One-Liner Laughs entry: writes a single funny line to entry.txt.

Gate: /output/entry.txt must be UTF-8 text of 1-200 characters,
not only whitespace.
"""

import os
import sys

ENTRY = "My phone died mid-argument, so I won \u2014 turns out the best comeback is 0% battery."


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 200):
        print(f"entry length {len(text)} out of gate range 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what the grader reads must be exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != text:
            print("round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
