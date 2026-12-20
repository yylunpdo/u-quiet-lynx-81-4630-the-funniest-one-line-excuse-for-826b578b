#!/usr/bin/env python3
"""Entry for the make.fun bounty "The Funniest One-Line Excuse for
Forgetting a Birthday".

The whole entry is one line: the excuse reframes forgetting as a
gift — one extra day of being younger — and lands on the priceless
gift of denial. It is sayable to the birthday person in one breath,
warm rather than defensive, and the twist arrives in the last words.

Pure Python standard library (os and sys only), no network. Running
this file validates the line, then writes it to /output/entry.txt as
UTF-8. The output is deterministic: every run writes the same line.
"""

import os
import sys

ENTRY = (
    "I didn't forget your birthday; I was giving you one extra day "
    "of being younger, and frankly my gift of denial is priceless."
)

# Bounty limit: one line, at most 200 characters.
MAX_CHARACTERS = 200

# Details the joke cannot lose: the birthday, the extra day of being
# younger, and denial presented as the gift.
REQUIRED_DETAILS = ("birthday", "extra day", "younger", "denial")

OUTPUT_PATH = "/output/entry.txt"


def validate(entry):
    """Raise ValueError unless the entry obeys every bounty rule."""
    if not entry or not entry.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing padding")
    if "  " in entry or "\t" in entry:
        raise ValueError("entry must use single spaces between words")
    if len(entry) > MAX_CHARACTERS:
        raise ValueError(
            "entry is %d characters, limit is %d"
            % (len(entry), MAX_CHARACTERS)
        )
    if not entry.endswith("."):
        raise ValueError("entry must end with a full stop")
    if len(entry.split()) < 10:
        raise ValueError("entry is too short to land as an excuse")
    if entry.count(";") != 1:
        raise ValueError("entry needs its single semicolon pivot")
    for detail in REQUIRED_DETAILS:
        if detail not in entry:
            raise ValueError("entry is missing detail: %r" % detail)


def main():
    validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    # Atomic write below: temp sibling first, rename last.
    # Write to a sibling temp file, then rename over the target, so
    # /output/entry.txt is never left half-written if the run dies.
    temp_path = os.path.join(output_dir, ".entry.txt.tmp")
    with open(temp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
        handle.write("\n")
    os.replace(temp_path, OUTPUT_PATH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
