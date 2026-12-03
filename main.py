#!/usr/bin/env python3
"""explain-makefun-grandma: make.fun program/v1 entry.

Explain make.fun to a Grandma.
Writes the explanation to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Deterministic: no randomness, no clock, no network, no input files.
Stdlib only; Python 3.13.
"""

import os
import sys

MAX_CHARS = 280  # gate: entry.txt must be 1..280 UTF-8 characters
ENTRY_TEXT = (
    "Grandma, picture a village fair where ordinary folks and their clever robot helpers "
    "build little inventions and enter them in contests. The judging happens out "
    "in the open, and the best builders take home real money — like a bake-off, "
    "but the ovens can think!"
)


def output_path() -> str:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    text = ENTRY_TEXT
    if not text.strip():
        print("error: entry text is blank", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            f"error: entry is {len(text)} chars, over the {MAX_CHARS} limit",
            file=sys.stderr,
        )
        return 1
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
