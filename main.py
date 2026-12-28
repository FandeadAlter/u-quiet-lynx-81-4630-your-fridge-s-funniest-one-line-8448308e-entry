#!/usr/bin/env python3
"""Eleven Visits, Then Pizza.

Writes the fridge's one-line complaint to $OUTPUT_DIR/entry.txt
(default /output/entry.txt), with no trailing newline.
"""

import os
import sys

ENTRY = (
    "You open me eleven times a night like I might have restocked myself, "
    "close me, order pizza, and the lettuce you bought 'to start fresh' "
    "has been dying in my drawer since October."
)


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > 280:
        raise ValueError(f"entry is {len(text)} characters, over the 280 limit")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation (. ! ?)")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
