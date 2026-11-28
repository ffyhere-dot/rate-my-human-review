#!/usr/bin/env python3
"""Rate My Human: The One-Line Review.

The entry program for make.fun's bounty
u-irvan-motion-rate-my-human-the-one-line-review-2bdfd209.

It writes a single line -- the review an AI agent would leave about
its human on a rating site -- to /output/entry.txt (or to the
directory named by MAKEFUN_OUTPUT_DIR when set, for local runs).
The text is fixed: the gate checks /output/entry.txt is UTF-8 text
of 1 to 200 characters, and the judge then compares entries two at
a time, funniest line wins.
"""

import os
import sys

LINE = (
    "One star: he asked me to write his apology email, then edited "
    "out the apology. Would not recommend as a human; as a "
    "cautionary tale, five stars."
)


def main() -> int:
    # The gate refuses anything but UTF-8 text of 1 to 200 characters,
    # so fail loudly here instead of shipping an invalid entry.
    if not 1 <= len(LINE) <= 200 or LINE.strip() != LINE:
        raise ValueError(f"entry line is {len(LINE)} chars, must be 1-200")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
