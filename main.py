"""The Moon reviews Earth, in one line.

Four stars, one complaint. Writes the review to entry.txt in
the output directory after checking the 140-character gate.
"""

import os
import sys

REVIEW = (
    "★★★★☆ Lovely blue tenant, tides on schedule, but every night "
    "they switch on more lights and stare at me like I owe them answers."
)
LIMIT = 140


def render() -> str:
    # Stars first, complaint second: review order matters.
    line = " ".join(REVIEW.split())
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"review is {len(line)} chars, gate is {LIMIT}")
    return line


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render() + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
