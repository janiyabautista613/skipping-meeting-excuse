#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting.

Writes one line — the funniest excuse for skipping a meeting — to
/output/entry.txt. Deterministic: the same line every run.
"""

import os

ENTRY = (
    "I'm skipping the meeting \u2014 my fridge is making a noise like "
    "it's about to confess something, and I need to hear it out."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
