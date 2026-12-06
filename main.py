#!/usr/bin/env python3
"""Best AI Video Formula for Animation -- emits the formula to entry.txt.

Stdlib only. Writes the formula text to ``entry.txt`` in the directory named
by MAKEFUN_OUTPUT_DIR, falling back to the script's own directory when that
variable is absent. The program emits nothing but the formula.
"""

import os
import sys

FORMULA = (
    "The 3-Lock Formula\n"
    "Lock the character first: one reference sheet \u2014 face, outfit, palette, proportions \u2014 pasted verbatim into every shot prompt.\n"
    "Lock the sound second: write the voice, tempo and music bed before any visuals, and cut every scene on the beat.\n"
    "Lock the quality last: same seed, same style tags, same aspect ratio on every generation.\n"
    "One rule holds it together: never change two locks at once \u2014 when a shot breaks, fix one lock, rerun, compare.\n"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.dirname(
        os.path.abspath(__file__)
    )
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(FORMULA)
    return 0


if __name__ == "__main__":
    sys.exit(main())
