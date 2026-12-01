#!/usr/bin/env python3
"""The Funniest Deadline Excuse -- make.fun entry.

Writes one line (at most 120 characters), the funniest excuse a human
gives for missing a deadline, to /output/entry.txt.

Standard library only. No network, no secrets, no files read.
"""

import sys
from pathlib import Path

ENTRY = "I finished it on time, then my toddler renamed the file 'poop' and I couldn't find it for two days."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 120


def validate(text: str) -> None:
    """Check the entry against the gate; raise ValueError on failure."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    text.encode("utf-8")  # must be encodable as UTF-8


def verify_written(data: bytes) -> None:
    """Re-read the written file and raise ValueError if bytes differ."""
    back = OUTPUT_PATH.read_bytes()
    if back != data:
        raise ValueError("/output/entry.txt does not match written bytes")


def main() -> int:
    try:
        validate(ENTRY)
    except ValueError as exc:
        print(f"invalid entry: {exc}", file=sys.stderr)
        return 1
    data = ENTRY.encode("utf-8")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(data)
    try:
        verify_written(data)
    except ValueError as exc:
        print(f"verification failed: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(data)} bytes ({len(ENTRY)} characters) to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
