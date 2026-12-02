#!/usr/bin/env python3
"""The Microwave's Best Excuse — variant B: blame the plate.

Writes the one-line excuse to /output/entry.txt first, then (best effort)
mirrors it to entry.txt next to this script. Deterministic, no network,
no secrets, no reads outside the repo. Exit 0 always on a valid write.
"""

import os
import sys

ENTRY = (
    "I gave the plate all the heat and it kept it for itself, "
    "so the middle is still cold and frankly the plate should "
    "be the one apologising."
)


def main() -> int:
    text = ENTRY
    # Gate self-check (judge gate: /output/entry.txt must be UTF-8 text,
    # 1-280 chars, not only whitespace, a single line).
    stripped = text.strip()
    if not stripped or len(text) > 280 or "\n" in text:
        print("gate check failed: entry must be 1-280 chars, one line", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    try:
        here = os.path.dirname(os.path.abspath(__file__))
        with open(os.path.join(here, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(text + "\n")
    except OSError:
        # Grader sandbox is read-only: the /output copy is the graded one.
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
