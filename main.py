#!/usr/bin/env python3
"""Write one guilty alarm-clock excuse to the grader output file."""

import os
import sys

LINE = (
    "I hit my own snooze at 4:12, dreamed I was already on vacation, "
    "and woke at 7:40 to your airline texting 'gate closed' "
    "\u2014 we both missed Bali."
)


def output_dir():
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return "/output"


def main():
    if not 1 <= len(LINE) <= 160:
        raise ValueError("entry line must be 1-160 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry must be a single line")
    if "http://" in LINE or "https://" in LINE or "www." in LINE:
        raise ValueError("entry must not contain a link")
    if LINE != LINE.strip():
        raise ValueError("entry must not carry surrounding whitespace")
    target_dir = output_dir()
    try:
        os.makedirs(target_dir, exist_ok=True)
    except OSError:
        target_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output"
        )
        os.makedirs(target_dir, exist_ok=True)
    path = os.path.join(target_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    print(path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
