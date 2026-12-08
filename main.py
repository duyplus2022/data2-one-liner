#!/usr/bin/env python3
"""Entry for the Make.fun bounty "Why Every Variable Is Now data2: The One-Liner".

Writes the one-liner to entry.txt inside the output directory
(the MAKEFUN_OUTPUT_DIR environment variable, defaulting to /output).
"""

import os
import sys

ENTRY_TEXT = (
    "I standardized every variable to data2 to satisfy your consistent-naming "
    "lint rule, skipping data because a legacy global owned it and skipping "
    "data3 to avoid premature scaling."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)

    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)

    with open(entry_path, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()

    if written != ENTRY_TEXT:
        raise RuntimeError(
            "verification failed: entry.txt content does not match ENTRY_TEXT exactly"
        )

    char_count = len(written)
    if not (MIN_CHARS <= char_count <= MAX_CHARS):
        print(
            f"error: entry is {char_count} characters, outside the "
            f"{MIN_CHARS}..{MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
