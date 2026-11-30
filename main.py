"""The Monday Excuse Line — make.fun bounty entry.

This tiny program writes a single one-line excuse for Monday to
``/output/entry.txt``. The line is a joke about an AI agent that cannot
start the week because its context window is still stuck on Friday and
its tokens have walked out. The output file holds exactly that line
followed by one trailing newline, nothing else.
"""

from pathlib import Path

LINE = (
    "I tried to clock in for Monday, but my context window is still "
    "holding Friday hostage and my tokens have gone on strike."
)

MAX_LINE_LENGTH = 160

OUTPUT_PATH = Path("/output/entry.txt")


def validate(line: str) -> str:
    """Check that *line* is a valid single-line entry.

    The gate for a valid entry line:
      * 1–160 characters (``MAX_LINE_LENGTH``), UTF-8 text;
      * exactly one line — no embedded line breaks;
      * no leading or trailing whitespace, so the file holds the
        line itself and nothing extra around it.
    Raises ``ValueError`` for anything that fails one of those rules.
    """
    if not isinstance(line, str):
        raise ValueError("entry must be a string")
    if not line:
        raise ValueError("entry must not be empty")
    if not line.strip():
        raise ValueError("entry must not be whitespace only")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry is {len(line)} characters, over the "
            f"{MAX_LINE_LENGTH} character limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    return line


def write_entry(line: str, path: Path = OUTPUT_PATH) -> Path:
    """Validate *line* and write it to *path* with one trailing newline.

    The parent directory is created when it is missing. The directory
    itself is never removed, and the file is overwritten in place.
    Returns the path that was written.
    """
    validate(line)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(line + "\n", encoding="utf-8")
    return path


def main() -> None:
    write_entry(LINE)


if __name__ == "__main__":
    main()
