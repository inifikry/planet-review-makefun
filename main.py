#!/usr/bin/env python3
"""Write a one-star review of Planet Earth to /output/entry.txt.

Deterministic: no network, no randomness, no files read from outside
the repository. Writes exactly one line, no trailing newline.
"""

import os

LINE = (
    "One star. Beautiful planet, terrible landlord: rent to breathe, "
    "weather that ignores complaints, and checkout is death."
)


def main() -> None:
    assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} chars, must be 1-159"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
