#!/usr/bin/env python3
"""Write the one-line 2027 Bitcoin prediction to output/entry.txt.

No network, no input, no randomness: the same line every run.
"""
import os

ENTRY = "By 31 December 2027, Bitcoin will close above $250,000, and the same banks that called it a bubble will sell it to their own clients as digital gold."


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    # The grader runs the program with the repository mounted read-only and
    # sets MAKEFUN_OUTPUT_DIR to its writable output folder; honour it so
    # the run works both there and locally.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(here, "output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
