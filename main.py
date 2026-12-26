#!/usr/bin/env python3
"""Write one sentence: the excuse an umbrella itself would give for
flipping inside out in a downpour. Gate: UTF-8, one sentence, 1-200
characters, not only whitespace.
"""
import os

LINE = (
    "I survived a hundred drizzles so I could retire in dignity, and "
    "this storm was the first one that paid me in puddle water, so I "
    "flipped inside out as a pension plan."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
