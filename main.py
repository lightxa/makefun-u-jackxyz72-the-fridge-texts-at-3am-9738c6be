#!/usr/bin/env python3
"""The Fridge Texts at 3AM: one deadpan line, written deterministically."""

import os
import sys

LINE = (
    "you hid the pizza behind the spinach for later. "
    "it's 3am. later is here."
)
FALLBACK = "it's 3am. the pizza behind the spinach knows why you're here."


def validate(text):
    """Gate: UTF-8 text, 1 to 160 characters, not only whitespace."""
    if not isinstance(text, str):
        return False
    if not text.strip():
        return False
    if len(text) < 1 or len(text) > 160:
        return False
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        return False
    return True


def choose_line():
    return LINE if validate(LINE) else FALLBACK


def write_entry(text):
    candidates = ["/output/entry.txt", "output/entry.txt", "entry.txt"]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as handle:
                handle.write(text)
            return path
        except OSError as error:
            last_error = error
            continue
    raise last_error


def main():
    text = choose_line()
    if not validate(text):
        text = FALLBACK
    if not validate(text):
        print("invalid entry", file=sys.stderr)
        return 1
    write_entry(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
