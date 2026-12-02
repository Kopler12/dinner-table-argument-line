#!/usr/bin/env python3
"""The Dinner Table Argument Line.

Writes one sharp, funny sentence stating an unpopular food opinion
to /output/entry.txt — the line most likely to start an argument
over dinner.
"""

import os

LINE = "Anyone who salts their food before tasting it has already found the cook guilty without a trial."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
