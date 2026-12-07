#!/usr/bin/env python3
"""Indonesia in One Line - make.fun entry.

Writes one line (max 280 chars) promoting Indonesia to the world
to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = (
    "In 1667, the world traded Manhattan for Run Island, a speck in the "
    "Banda Sea, because its nutmeg was worth more than gold. Today the "
    "nutmeg still grows wild, and you can have the whole beach to yourself."
)

MAX_CHARS = 280


def main():
    line = LINE.strip()
    # Gate: the entry must be 1-280 chars of UTF-8 text, not only whitespace.
    assert 1 <= len(line) <= MAX_CHARS, f"line is {len(line)} chars"
    assert line.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to {path}")


if __name__ == "__main__":
    main()
