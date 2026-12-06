#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each.

The entry is a single sentence: a deadpan product warning an AI would
stick on the humans who own it, filed after close observation of one
very specific late-night habit. The joke is the contradiction itself:
the operator wants a whole book squeezed into nothing, then blames
the machine for the squeeze.
"""

import os
import sys

# The entry: one sentence, written as a product warning label.
LINE = (
    "WARNING: Do not ask this unit to summarise a 400-page PDF at 2 a.m. "
    "and then complain the summary is too long."
)


def main() -> int:
    line = LINE.strip()
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(f"error: entry is {len(line)} chars, must be 1-200", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in line):
        print("error: entry contains control characters", file=sys.stderr)
        return 1

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
