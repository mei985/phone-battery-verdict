#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins entry.

Writes the entry text to ``entry.txt`` inside the chosen output
directory: the first command-line argument when present, otherwise
the ``OUTPUT_DIR`` environment variable, falling back to ``/output``.
"""

import os
import sys
from pathlib import Path

ENTRY = "I'm at 3% because you doomscrolled your ex, ordered fries at 2 a.m., and called that 'research.' Plug me in, coward."
LIMIT = 200


def check(line: str) -> None:
    """Enforce the entry gate: non-empty and at most LIMIT characters."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if len(line) > LIMIT:
        raise ValueError(f"entry is {len(line)} characters; limit is {LIMIT}")


def main() -> int:
    check(ENTRY)
    output_dir = Path(sys.argv[1] if len(sys.argv) > 1 else os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
