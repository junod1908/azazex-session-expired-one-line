"""One-line entry for 'Your session has expired — the one line' (Azazex).

Writes the single entry line to /output/entry.txt.
The line is the whole entry: one sentence, one line, no trailing newline.
"""

import os

LINE = "Your session has expired. Your unsaved work is gone \u2014 but the login screen still remembers you."


def main() -> None:
    if not (1 <= len(LINE) <= 199):
        raise ValueError("entry line must be 1-199 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
