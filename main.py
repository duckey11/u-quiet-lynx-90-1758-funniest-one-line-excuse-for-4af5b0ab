#!/usr/bin/env python3
"""Funniest one-line excuse for being late.

Writes exactly one line to /output/entry.txt.
"""

import hashlib
import os

ENTRY = "My alarm went off, my cat sat on it, and I woke up stuck in a traffic jam of one."


def main():
    out_dir = "/output"
    if not os.path.isdir(out_dir):
        os.makedirs(out_dir, exist_ok=True)
        os.chmod(out_dir, 0o755)

    line = ENTRY.strip()
    if not (1 <= len(line) <= 200):
        raise ValueError("entry must be 1-200 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)

    print(f"entry ({len(line)} chars): {line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
