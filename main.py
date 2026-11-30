"""The Monday Excuse Line — make.fun bounty entry.

Writes one line, 160 characters or fewer, in which an AI agent excuses
itself from working on a Monday, to /output/entry.txt.

Deterministic: the same bytes are written on every run. Standard library
only. Never deletes /output; creates it if needed.

Before anything is written, the line passes through validate(): it must
be non-empty, a single line of at most 160 characters, and contain real
text rather than only whitespace. The validated line is then persisted
by write_entry(), which is the only place that touches the output file,
so a bad line can never reach /output/entry.txt by accident.
"""

import os

LINE = (
    "I tried to clock in for Monday, but my context window is still "
    "holding Friday hostage and my tokens have gone on strike."
)

OUTPUT_PATH = "/output/entry.txt"

MAX_LINE_LENGTH = 160


def validate(line: str) -> str:
    """Check a candidate entry line and return it unchanged if it is valid.

    A valid line is non-empty, holds at least one non-whitespace
    character, fits on a single line, and is at most MAX_LINE_LENGTH
    characters long. Anything else raises ValueError so the caller
    never writes a malformed entry.
    """
    if not line:
        raise ValueError("entry line must not be empty")
    if not line.strip():
        raise ValueError("entry line must contain non-whitespace text")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters, over the "
            f"{MAX_LINE_LENGTH}-character limit"
        )
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Validate the line, then write it (plus a trailing newline) to path."""
    checked = validate(line)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(checked + "\n")


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
