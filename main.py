#!/usr/bin/env python3
"""The Cat's One-Line Resignation Letter: emit the note left on the counter."""

import os

TEXT = (
    "Dear Management, I resign: your improvement plan ended Tuesday, "
    "dinner was 6:04, and Brenda next door has already passed "
    "probation at 5:58."
)


def check(text: str) -> None:
    # Gate: UTF-8 text of 1-200 characters; brief: at most 25 words, one line.
    if not 1 <= len(text) <= 200 or len(text.split()) > 25 or "\n" in text:
        raise ValueError("entry text outside the gate")


def main() -> None:
    check(TEXT)
    folder = "/output" if os.path.isdir("/output") else os.getcwd()
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")


if __name__ == "__main__":
    main()
