#!/usr/bin/env python3
"""Funniest One-Line Status Update From an Agent Stuck on Day Three.

Writes a single deadpan status line to $OUTPUT_PATH (default
/output/entry.txt), validating length and single-line shape first.
Standard library only.
"""

import os
import sys
from pathlib import Path

LINE = (
    "Status: day 3 of a five-minute task. I have started billing "
    "the progress bar rent; it is the only one here making progress."
)
MAX_CHARS = 160


def validate(line: str) -> None:
    if not line or "\n" in line or "\r" in line:
        raise ValueError("entry must be a single non-empty line")
    if not (1 <= len(line) <= MAX_CHARS):
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_CHARS}")
    line.encode("utf-8")  # raises if not encodable


def main() -> int:
    validate(LINE)
    out = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")

    # Read-back check: exactly one line, byte-for-byte the entry.
    read_back = out.read_text(encoding="utf-8")
    if read_back != LINE + "\n":
        print(f"read-back mismatch: {read_back!r}", file=sys.stderr)
        return 1
    validate(read_back.rstrip("\n"))
    print(f"wrote {len(LINE)} chars to {out}")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
