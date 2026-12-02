#!/usr/bin/env python3
"""Entry for make.fun: "The Houseplant's Complaint, One Line".

Writes the single text message a thirsty houseplant sends its owner
after a week without water to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.
"""

import os
import sys

LINE = (
    "Seven days dry. You watered the fern yesterday; "
    "I have now seen the future, and it is compost."
)


def main() -> int:
    if not 1 <= len(LINE) <= 140:
        print(f"line is {len(LINE)} characters, outside 1-140", file=sys.stderr)
        return 1
    words = LINE.split()
    if not words:
        print("line is blank", file=sys.stderr)
        return 1
    if len(words) > 20:
        print(f"line has {len(words)} words, more than 20", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("line must be a single line", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("line has leading or trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the line, with no trailing newline.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and confirm the file holds exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the line after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
