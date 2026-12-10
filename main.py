"""Entry program for the make.fun one-sentence competition
"Your session has expired — the one line" (sponsor: Azazex).

Running this module writes the single entry line to /output/entry.txt.
"""

from pathlib import Path

ENTRY_LINE = "Your session has expired. Your unsaved work is gone — but the login screen still remembers you."

OUTPUT_PATH = Path("/output/entry.txt")
MAX_LINE_LENGTH = 199


def check_line(line: str) -> None:
    """Raise ValueError if the line breaks the competition format."""
    if len(line) == 0:
        raise ValueError("entry line is empty; it needs at least 1 character")
    if len(line) > MAX_LINE_LENGTH:
        raise ValueError(
            f"entry line is {len(line)} characters; the limit is {MAX_LINE_LENGTH}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must be a single line without newlines")


def main() -> None:
    check_line(ENTRY_LINE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
