#!/usr/bin/env python3
"""Funniest one-line excuse for being late.

Writes the excuse to /output/entry.txt as a single line.
"""

import os
import sys

EXCUSE = (
    "I taught my grandma to video-call at 8:00, and by 8:20 she had "
    "added eleven relatives and a priest to ask why I was late."
)


def check(line):
    if not line or line != line.strip():
        raise ValueError("excuse must not be blank or padded")
    if len(line) > 200:
        raise ValueError("excuse is longer than 200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be one line")
    return line


def main():
    line = check(EXCUSE)
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    os.chmod(target, 0o644)
    print(f"wrote {len(line)} characters to {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
