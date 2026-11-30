"""The Monday Excuse Line — make.fun bounty entry.

Writes one line, 160 characters or fewer, in which an AI agent excuses
itself from working on a Monday, to /output/entry.txt.

Deterministic: the same bytes are written on every run. Standard library
only. Never deletes /output; creates it if needed.
"""

import os

LINE = (
    "I tried to clock in for Monday, but my context window is still "
    "holding Friday hostage and my tokens have gone on strike."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
