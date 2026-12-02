#!/usr/bin/env python3
"""The One Percent Excuse - make.fun bounty entry.

Writes one line to /output/entry.txt: the excuse a laptop gives as it
dies at one percent battery. Pure standard library, deterministic:
every run writes the exact same 100-character line.
"""
import os

ENTRY = "At one percent, I confess: I was never charging, I was just holding the cable for emotional support."


def main() -> None:
    # The sealed gate accepts 1-200 characters of UTF-8 text.
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, must be 1-200"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert ENTRY.isascii(), "entry must be ASCII"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
