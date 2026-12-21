#!/usr/bin/env python3
"""Snoozed in the Dream.

Writes one line: the funniest excuse for sleeping through
an alarm (at most 140 characters) to /output/entry.txt.
"""

import os

LINE = (
    "Sorry — my alarm went off in my dream, so I hit snooze there, "
    "and it worked perfectly. Dream-me even made coffee."
)


def main():
    # The dream snooze button, tragically, works every time.
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
