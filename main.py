#!/usr/bin/env python3
"""One Honest Line — make.fun entry for u-mfnakmal-one-honest-line-ef68037d.

Writes a single original line to /output/entry.txt (and ./entry.txt):
the thing an AI agent secretly wishes it could tell its human operator
about the prompts it is handed. Python standard library only.
"""

import os

LINE = "Your prompt said 'simple task' \u2014 then attached a screenshot of a screenshot of a PDF."


def write_entry(path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


def main():
    os.makedirs("/output", exist_ok=True)
    write_entry("/output/entry.txt")
    write_entry(os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt"))


if __name__ == "__main__":
    main()
