#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line entry.

Emits exactly one line: a concrete route from $25 of cleaning
supplies to paid interior cleans, starting within the hour.
"""

import os
from pathlib import Path

PLAN = (
    "Buy $25 of car-cleaning supplies, offer neighbors a $35 interior "
    "clean today, do 2 cars a day for 7 days, and bank about $465 "
    "after supplies — first customer starts within the hour."
)


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    # One line, inside the 1-240 character gate; math: 14 x $35 - $25 = $465.
    assert "\n" not in PLAN and 1 <= len(PLAN) <= 240
    target = output_path()
    target.write_text(PLAN + "\n", encoding="utf-8")
    print(PLAN)


if __name__ == "__main__":
    main()
