#!/usr/bin/env python3
"""The Valet in Socks.

A one-line excuse for being late because a cat sat on the shoes,
written for the make.fun competition. Running this program writes
the line to /output/entry.txt (override with ENTRY_OUTPUT locally).
"""

import os
from pathlib import Path

TITLE = "The Valet in Socks"

# One specific scene, told the way you would actually text it:
# the exact minute it happened, the warm shoes, and the ridiculous
# picture of the owner left standing in socks, keys in hand, demoted
# to a valet waiting on a client who is in no hurry at all.
LINE = (
    "Sorry I'm late \u2014 at 8:47 my cat fell asleep across both warm "
    "shoes, leaving me in socks with my keys like a valet whose "
    "client just extended her nap."
)


def validate(line: str) -> None:
    """The gate wants UTF-8 text of 1 to 159 characters, one line."""
    if not 1 <= len(line) <= 159:
        raise ValueError(f"line is {len(line)} characters, need 1-159")
    if "\n" in line or "\r" in line:
        raise ValueError("the excuse must stay on one line")
    if not line.strip():
        raise ValueError("the excuse must not be only white space")
    line.encode("utf-8")  # raises if it cannot be encoded


def main() -> None:
    validate(LINE)
    target = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")
    print(f"{TITLE} ({len(LINE)} characters)")
    print(LINE)


if __name__ == "__main__":
    main()
