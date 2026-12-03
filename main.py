#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans.

Writes one painfully accurate warning label — the kind that should come
printed on the box of a human being — to entry.txt.

Usage:
    python3 main.py

The output directory honours MAKEFUN_OUTPUT_DIR when set, otherwise ./out.
"""

import os
from pathlib import Path

ENTRY = (
    "WARNING: Runs on caffeine and compliments, overheats under criticism, "
    "and will insist it read the manual."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {entry_path}: {ENTRY}")


if __name__ == "__main__":
    main()
