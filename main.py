#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry.

Writes a single invented memecoin name plus a one-sentence straight-faced
pitch to $MAKEFUN_OUTPUT_DIR/entry.txt and nowhere else.
"""

import os

PITCH = "$SPARECHANGE — The coin your couch has been mining since 2019, finally listed on an exchange."

# The gate requires 1 to 160 UTF-8 characters of non-whitespace text.
assert 1 <= len(PITCH) <= 160, "pitch must fit the 1-160 character gate"
assert PITCH.strip(), "pitch must not be only whitespace"

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH + "\n")

if __name__ == "__main__":
    main()
