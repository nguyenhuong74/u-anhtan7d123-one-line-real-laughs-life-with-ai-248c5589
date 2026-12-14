#!/usr/bin/env python3
"""Write one original funny line about daily life with AI assistants."""

import os

LINE = (
    "My assistant helpfully moved 'relax' to tomorrow because today "
    "was fully booked with reminders to relax."
)


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"line must be 1-140 characters, got {len(line)}")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
