#!/usr/bin/env python3
"""The Funniest Gym Excuse — make.fun entry.

Writes a single original one-line excuse for skipping the gym
to /output/entry.txt (the path the kit's harness requires).

Gate (from competition.yaml): the file must be UTF-8 text of
1 to 200 characters, not only white space, exactly one line.
"""

import os

ENTRY = (
    "Can't make the gym today \u2014 I threw my back out carrying "
    "all twelve grocery bags in one trip, so I already did legs."
)

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise SystemExit("entry is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"entry is {len(line)} chars, over the 200-char gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    # Round-trip check: what landed on disk is exactly the one line.
    with open(OUTPUT_PATH, encoding="utf-8") as fh:
        written = fh.read()
    assert written == line + "\n", "round-trip mismatch"
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
