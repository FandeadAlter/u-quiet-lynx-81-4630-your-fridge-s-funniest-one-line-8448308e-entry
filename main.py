#!/usr/bin/env python3
"""Guilt-Laundering Leftovers.

Writes the fridge's one-line complaint to entry.txt in the output
directory ($OUTPUT_DIR, default /output), with no trailing newline.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "You never plan to eat those three bites of pasta; you just check "
    "them into me for four days to launder your guilt before throwing "
    "them out on Thursday."
)


def validate(text: str) -> None:
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > 280:
        raise ValueError("entry must be at most 280 characters")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with terminal punctuation")


def main() -> int:
    validate(ENTRY)
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY, encoding="utf-8")
    os.chmod(output_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
