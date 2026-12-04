#!/usr/bin/env python3
"""One Line Only: The Late-for-Work Excuse Contest — entry program.

Writes the single late-for-work excuse line to /output/entry.txt
(the harness path the make.fun grader reads).
"""

import os

ENTRY_LINE = "I'm late — my houseplants staged an intervention about my mornings and blocked the door until I promised to change."

MIN_CHARS = 1
MAX_CHARS = 120

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def validate_line(line: str) -> str:
    """Return the entry line if it passes the competition gates."""
    assert MIN_CHARS <= len(line) <= MAX_CHARS, "entry must be 1-120 characters"
    assert line and not line.isspace(), "entry must not be only whitespace"
    assert "\n" not in line, "entry must be a single line"
    return line


def main() -> None:
    line = validate_line(ENTRY_LINE.strip())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
