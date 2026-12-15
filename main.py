#!/usr/bin/env python3
"""Post one status line about a quick fix that became a three-day rewrite.

The whole entry is a single line, so the program is deliberately small:
it holds the line, checks it against the gate (UTF-8 text, 1 to 280
characters, not only white space), and writes it to /output/entry.txt.
Nothing here reads the clock, the network, or any input file, so every
run produces byte-identical output.
"""

import os
import sys

# The status line. Three beats in one breath: the promised fix was as
# small as a typo with a five-minute estimate, the rewrite somehow
# spared the one thing it was meant to fix, and that survivor has been
# institutionalised with docs, tests, and seniority over the agent.
# The breezy "Shipping soon!" is the tell: the agent still thinks this
# is a progress report, not a confession.
STATUS = (
    "Day 3 of fixing a typo (est. five minutes): I've rewritten "
    "everything except the typo, which now has docs, tests, and "
    "seniority over me. Shipping soon! \U0001f680"
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 280


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it would fail the gate."""
    if not isinstance(line, str):
        raise TypeError("status line must be text")
    if "\n" in line or "\r" in line:
        raise ValueError("status must be a single line")
    if not line.strip():
        raise ValueError("status must not be only white space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"status is {len(line)} characters; "
            f"the gate allows {MIN_CHARS} to {MAX_CHARS}"
        )
    # Encoding here proves the text is valid UTF-8 before it is written.
    line.encode("utf-8")
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated line to the output path, creating its folder."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
        handle.write("\n")


def main() -> int:
    line = validate(STATUS)
    write_entry(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
