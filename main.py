#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""The text an alarm clock sends after the fifth snooze.

One line, built from three concrete morning details stacked in order:
the blanket that won custody, the cold floor waiting outside it, and
the 9 a.m. meeting already composing its follow-up. The clock is not
shouting; it is reporting, deadpan, like a colleague who has given up.
"""

import os

# Gate: /output/entry.txt, UTF-8, 1..139 characters, one line.
MAX_CHARS = 139

TEXT = (
    "Fifth snooze: the blanket has custody, the cold floor is waiting "
    "outside, and your 9 a.m. is already typing 'per my last email.'"
)


# The three specific details the joke is built on; if a future edit
# drops one, the line goes generic, so the check below refuses it.
DETAILS = ("blanket has custody", "cold floor", "9 a.m.")


def entry_line():
    """Return the line after checking it against the gate."""
    line = TEXT.strip()
    for detail in DETAILS:
        if detail not in line:
            raise ValueError(f"missing morning detail: {detail}")
    if "\n" in line or "\r" in line:
        raise ValueError("the text must stay on a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"{len(line)} characters breaks the 1..{MAX_CHARS} gate")
    return line


def main():
    folder = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry_line() + "\n")
    print(f"wrote {path} ({len(entry_line())} chars)")


if __name__ == "__main__":
    main()
