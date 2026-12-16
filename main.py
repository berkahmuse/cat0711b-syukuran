#!/usr/bin/env python3
"""One-line text entry: writes the final line to $OUTPUT_DIR/entry.txt.

Defaults to /output when OUTPUT_DIR is not set. Deterministic: no clock,
no randomness, no network.
"""
import os
import sys
from pathlib import Path

ENTRY = (
    "ur 12 hair ties are under the fridge. breakfast first, or one "
    "slides deeper. i don't make the rules (i absolutely do)"
)


def entry_text() -> str:
    """The ransom line itself; validation and writing stay in main()."""
    return ENTRY


def main() -> int:
    if not 1 <= len(entry_text()) <= 120:
        print(f"entry length {len(ENTRY)} outside 1-120", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
