#!/usr/bin/env python3
"""Indonesia in One Line — make.fun program/v1 entry.

Writes a single promotional line for Indonesia to /output/entry.txt.
The line must be UTF-8 text of 1 to 280 characters, not only whitespace.
No network, no input files, no secrets: the text is fixed in this file.
"""

import os
import sys

# One concrete morning a first-time reader can see, taste and stand in:
# sunrise spilling across Mount Bromo's sea of sand, then rendang still
# warm from a Padang kitchen. Specific beats slogans; the flight is framed
# as shorter than the memory it buys.
LINE = (
    "Watch sunrise spill across Mount Bromo's sea of sand, then eat rendang "
    "still warm from a Padang kitchen \u2014 Indonesia is the morning you'll "
    "keep dreaming about, and the flight is shorter than the memory."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    text = LINE.strip()
    if not (1 <= len(text) <= 280):
        print(f"line is {len(text)} characters, must be 1-280", file=sys.stderr)
        return 1
    if not text.strip():
        print("line is only whitespace", file=sys.stderr)
        return 1

    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader collects outputs as another user: leave the file readable.
    os.chmod(OUTPUT_PATH, 0o644)
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
