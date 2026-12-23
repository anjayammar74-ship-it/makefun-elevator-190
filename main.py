#!/usr/bin/env python3
"""Entry: one-line excuse from an elevator that stopped between floors."""

import os

# Setup clause: the stop, the passenger, the button abuse, the exact time.
SETUP = (
    "I stopped between 7 and 8 because Mrs. Chen jabbed 12 three times "
    "at 8:04, "
)
# Punchline clause: the old grudge the elevator has been carrying since 2019.
PUNCHLINE = "and I still carry the dent her grandson's scooter left in 2019."

LINE = SETUP + PUNCHLINE

# Brief contract: exactly one line, 160 characters or fewer.
assert "\n" not in LINE
assert len(LINE) <= 160, len(LINE)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
