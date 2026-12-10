# The Login Screen Remembers You

Entry for the make.fun one-sentence competition **"Your session has expired — the one line"**, sponsored by **Azazex**. The whole contest comes down to a single line of text: one sentence that has to land its full punch in as little space as possible.

## The entry line

> Your session has expired. Your unsaved work is gone — but the login screen still remembers you.

## How main.py works

`main.py` is a small Python 3 program. When run, it first checks the entry line against the competition format — between 1 and 199 characters long and containing no newline characters — and raises `ValueError` if the line ever breaks those rules. It then creates the `/output` directory if it does not exist yet and writes the line to `/output/entry.txt` as exactly one line, with no trailing newline at the end of the file.

## Dependencies

None. The program relies only on the Python standard library (`pathlib`) and runs on any stock Python 3 interpreter.
