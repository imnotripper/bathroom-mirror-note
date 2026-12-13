#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes the one bathroom-mirror note to /output/entry.txt and verifies
it against the gate: UTF-8, 1-140 characters, not only whitespace,
one line, no trailing newline. Exits non-zero on any gate failure.
"""
import os
import sys

LINE = "Good morning. Your hair has chosen violence, but I still choose you."


def main() -> int:
    if not (1 <= len(LINE) <= 140):
        print(f"FAIL: {len(LINE)} chars, gate is 1-140", file=sys.stderr)
        return 1
    if not LINE.strip() or "\n" in LINE:
        print("FAIL: line is blank or multi-line", file=sys.stderr)
        return 1
    out = "/output/entry.txt"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    data = LINE.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        back = fh.read()
    if back != data:
        print("FAIL: read-back mismatch", file=sys.stderr)
        return 1
    print(
        f"OK {out}: {len(LINE)} chars, {len(LINE.split())} words, "
        f"{len(data)} bytes, byte-for-byte verified, no trailing newline"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
