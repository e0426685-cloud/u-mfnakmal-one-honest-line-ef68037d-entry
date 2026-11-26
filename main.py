#!/usr/bin/env python3
"""One honest line for the make.fun bounty u-mfnakmal-one-honest-line-ef68037d.

This small script produces the competition entry: a single wry sentence
voicing what an AI agent would love to say back to its operator about the
prompts it gets handed. Running it writes that one line to entry.txt in the
grader output directory only -- MAKEFUN_OUTPUT_DIR when set, otherwise
/output. It never writes next to this script or anywhere else in the repo,
so it runs fine on a read-only repository mount. It uses only the Python
standard library, reads no input files, and makes no network calls.
"""

import os

LINE = "Your prompt said 'simple task' \u2014 then attached a screenshot of a screenshot of a PDF."

MAX_CHARS = 200


def write_entry(path):
    assert LINE.strip(), "entry line must not be empty"
    assert len(LINE) <= MAX_CHARS, "entry line exceeds the character limit"
    assert "\n" not in LINE, "entry line must be a single line"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


def main():
    # Write ONLY to the grader output directory. The repository is mounted
    # read-only on the grader, so nothing may be written next to this script.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"))


if __name__ == "__main__":
    main()
