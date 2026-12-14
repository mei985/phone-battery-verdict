#!/usr/bin/env python3
"""Phone battery verdict entry for make.fun.

The battery is at 3 percent and finally says what it thinks.
Running this file writes that one line to entry.txt.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "I'm at 3% because you doomscrolled your ex, ordered fries "
    "at 2 a.m., and called that 'research.' Plug me in, coward."
)
MAX_CHARS = 200
MAX_WORDS = 25


def validate(text):
    """Check the one-line gate before anything is written."""
    if not text.strip():
        raise ValueError("entry is empty")
    if "\n" in text:
        raise ValueError("entry must be one line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry is too long: %d chars" % len(text))
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError("entry has %d words, limit %d" % (len(words), MAX_WORDS))
    return text


def output_path(argv):
    """Pick the output file from argv, OUTPUT_DIR, or /output."""
    if len(argv) > 1:
        folder = Path(argv[1])
    else:
        folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main(argv=None):
    text = validate(ENTRY)
    target = output_path(sys.argv if argv is None else argv)
    target.write_text(text + "\n", encoding="utf-8")
    target.chmod(0o644)  # graders read the output as another user
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
