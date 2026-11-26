"""What the Elevator Would Say — make.fun bounty entry.

Validates the one-line entry (1-120 characters, single line) and writes it
to /output/entry.txt, then reads it back to confirm.
Python 3, standard library only, no network.
"""

import os
import sys

# The entry is validated as-is: no trimming or rewriting, so what is
# written to /output/entry.txt is exactly the line quoted in the README.
ENTRY = "You press every button like it's a piano. Congratulations \u2014 you've just composed the world's slowest song."
MAX_CHARS = 120
OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not ENTRY or not ENTRY.strip():
        print("entry must not be empty", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if len(ENTRY) > MAX_CHARS:
        print(f"entry is {len(ENTRY)} chars, over the {MAX_CHARS} limit", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY + "\n":
        print("read-back mismatch", file=sys.stderr)
        return 1

    print(f"OK: wrote {len(ENTRY)}-character entry to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
