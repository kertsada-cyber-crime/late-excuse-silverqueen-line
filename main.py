#!/usr/bin/env python3
"""Write one funny one-line excuse for being late to /output/entry.txt."""

import os

LINE = "I left on time, but my keys hid in yesterday's jeans and I spent ten minutes negotiating with my own pockets."


def main():
    # Gate: exactly one line, 1-140 chars, UTF-8, not only whitespace.
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
