#!/usr/bin/env python3
"""One Word for Monday — writes the replacement day name to /output/entry.txt.

Candidate words considered (10+): Lunday, Moonday, Munday, Startday,
Primday, Newday, Dawnday, Firstday, Launchday, Workday, Weekday,
Briskday, Freshday, Oneday, Solay.

Chosen word: Lunday. Monday comes from the Moon's day, and Lunday keeps
that moon root in the same two-syllable shape (LUN-day, like MON-day),
ends in -day so it slides into any sentence where Monday would go
("See you on Lunday"), and reads brisk rather than gloomy — a name
you could actually print on a calendar.
"""

import os
from pathlib import Path

WORD = "Lunday"

OUTPUT_PATH = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(WORD, encoding="utf-8")


if __name__ == "__main__":
    main()
