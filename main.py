#!/usr/bin/env python3
"""Write entry.txt to the make.fun output directory.

The entry is a single word a grandma would text about AI.
Only the MAKEFUN_OUTPUT_DIR environment variable is read.
"""
import hashlib
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.txt"


def validate(data):
    """Check the entry against the competition gate: 1-30 chars, one word."""
    text = data.decode("utf-8")
    assert text.strip(), "entry must not be only whitespace"
    assert 1 <= len(text) <= 30, "entry must be 1-30 characters"
    assert len(text.split()) == 1, "entry must be exactly one word"
    return text


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = SOURCE.read_bytes()
    validate(data)
    target = out_dir / "entry.txt"
    target.write_bytes(data)
    written = target.read_bytes()
    assert written == data, "output bytes differ from entry.txt"
    assert len(written) == len(data)
    print(f"wrote {target} ({len(written)} bytes, "
          f"sha256 {hashlib.sha256(written).hexdigest()})")


if __name__ == "__main__":
    main()
