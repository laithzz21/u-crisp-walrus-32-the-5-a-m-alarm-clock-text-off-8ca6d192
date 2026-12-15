#!/usr/bin/env python3
"""Write the 5 A.M. alarm-clock text entry to entry.txt."""

import os
from pathlib import Path

ENTRY = "5:00. I rang, the sun didn't, and your bed just offered me hush money to say you moved."


def validate(entry):
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.endswith("."):
        raise ValueError("entry must end with a period")
    total = len(entry.encode("ascii")) + 1  # trailing newline
    if not 1 <= total <= 140:
        raise ValueError(f"entry length {total} outside 1-140 incl. newline")
    return total


def output_dir():
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        path = Path(env)
        path.mkdir(parents=True, exist_ok=True)
        return path
    fallback = Path("/output")
    if fallback.is_dir() and os.access(fallback, os.W_OK):
        return fallback
    return Path.cwd()


def main():
    validate(ENTRY)
    data = (ENTRY + "\n").encode("ascii")
    target = output_dir() / "entry.txt"
    target.write_bytes(data)
    if target.read_bytes() != data:
        raise SystemExit("read-back verification failed: bytes differ")
    print(ENTRY)


if __name__ == "__main__":
    main()
