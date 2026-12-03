#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun one-liner entry.

Prints the warning label and writes it to out/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os
import sys

LABEL = "WARNING: Runs on caffeine and compliments, overheats under criticism, and will insist it read the manual."
MAX_WORDS = 25


def main():
    words = LABEL.split()
    if len(words) > MAX_WORDS:
        print(f"label is {len(words)} words, over the {MAX_WORDS}-word limit", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(
        os.path.dirname(os.path.abspath(__file__)), "out"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")
    print(f"Wrote {path}: {LABEL}")


if __name__ == "__main__":
    raise SystemExit(main())
