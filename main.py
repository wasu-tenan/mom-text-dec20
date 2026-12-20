"""Mom Just Learned to Text: The One-Liner.

Writes the entry line to entry.txt in the output directory.

The joke, beat by beat:
- "KEVIN ITS MOM" -- she introduces herself, as if the phone would not
  otherwise know, and the caps lock has been on since Tuesday.
- "I DENTED DADS TRUCK AT COSTCO, $400, DO NOT TELL HIM" -- a genuine
  confession with a place, a vehicle, and an exact repair bill.
- "WAIT WHY ARE AUNT LINDA AND PASTOR DAVE HERE??" -- the reveal: the
  secret meant for Kevin alone went to the whole family group chat,
  pastor included, and she notices one message too late.
"""

import os

ENTRY_LINE = (
    "KEVIN ITS MOM, I DENTED DADS TRUCK AT COSTCO, $400, DO NOT TELL HIM. "
    "WAIT WHY ARE AUNT LINDA AND PASTOR DAVE HERE??"
)

MAX_CHARS = 120


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def validate(line):
    """Check the gate rules: one line, 1 to 120 characters, not blank."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, cap is {MAX_CHARS}")
    return line


def main():
    validate(ENTRY_LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_LINE)


if __name__ == "__main__":
    main()
