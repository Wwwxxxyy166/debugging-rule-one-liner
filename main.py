#!/usr/bin/env python3
"""Write the entry line for the make.fun bounty.

The program writes exactly one line to /output/entry.txt:
a single debugging rule that helps developers and AI coding
agents find and fix bugs faster.
Output is deterministic UTF-8 with no trailing newline, no network
access and no input files required.
"""

import os

LINE = "Reproduce it first: write the smallest failing test before touching any code, then change one thing at a time until the test goes green."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
