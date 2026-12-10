#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes the letter to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Stdlib only, no arguments, exit 0.
"""

import os
import sys

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the coin you sold at a loss because a stranger's tweet "
    "scared you? You didn't lose money to the market \u2014 you paid a "
    "stranger for your own fear.\n"
    "\n"
    "New rule: before you sell, write down why in one sentence. If the "
    "sentence mentions a price, a tweet, or a feeling, don't sell. If it "
    "mentions the thing itself breaking, sell.\n"
    "\n"
    "The market charges tuition either way. Pay it once, learn it forever."
)

MIN_CHARS = 1
MAX_CHARS = 500


def validate(text):
    """Enforce the bounty gate: the letter must be 1-500 characters."""
    n = len(text)
    if not (MIN_CHARS <= n <= MAX_CHARS):
        raise ValueError(
            "letter is %d characters, outside the %d-%d gate" % (n, MIN_CHARS, MAX_CHARS)
        )
    if text != text.strip():
        raise ValueError("letter must not start or end with whitespace")
    return n


def main():
    validate(LETTER)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LETTER)
    # Read the file back and confirm it is exactly the validated letter:
    # a grader must see the same bytes we checked, not a near copy.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LETTER:
        raise ValueError("written file differs from the validated letter")
    validate(written)
    print("wrote %s (%d characters)" % (path, len(LETTER)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
