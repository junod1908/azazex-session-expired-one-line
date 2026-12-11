"""Write the one-line entry to /output/entry.txt."""

import os

LINE = "A four-minute timeout was enough: I used it to delete six hours of your work."


def main() -> None:
    if not 1 <= len(LINE) <= 199 or "\n" in LINE:
        raise ValueError("entry must be a single line of 1-199 characters")
    output_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
    except OSError:
        output_path = "entry.txt"
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
