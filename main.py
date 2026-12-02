#!/usr/bin/env python3
"""make.fun bounty entry: Pitch the 1 kg High-Protein Pizza.

Writes one original pitch line to /output/entry.txt.
"""

import os

ENTRY = (
    "One kilo of pizza, 120 grams of protein, zero compromise: a Greek-yoghurt "
    "and egg-white dough, low-fat mozzarella and chicken-breast topping, baked "
    "on a tray until the crust is crisp and the cheese bubbles. It eats like a "
    "proper pizza because it is one \u2014 four fat slices, 30 g of protein each, and gym-day dinner is sorted."
)
MAX_CHARS = 600


def main() -> None:
    line = ENTRY
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, (
        f"entry length {len(line)} outside 1..{MAX_CHARS}"
    )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
