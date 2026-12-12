#!/usr/bin/env python3
"""I Fainted, I Didn't Drop You

A one-line entry for the make.fun competition
"The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping".

Writes a single funny line, in the router's own voice, to
/output/entry.txt.
"""

import os

LINE = (
    "I didn't drop you — I fainted: 47 devices, your neighbour's "
    "microwave, and your 3 a.m. search history was too much to carry."
)


def main() -> None:
    assert "\n" not in LINE
    assert len(LINE) <= 200
    output_dir = "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        # Local fallback when /output is not writable; the grader
        # environment provides a writable /output.
        path = os.path.join(os.getcwd(), "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
