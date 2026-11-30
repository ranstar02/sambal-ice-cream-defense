#!/usr/bin/env python3
"""sambal-ice-cream-defense — a one-line defense of a weird food combo.

Entry for make.fun's "Defend Your Weirdest Food Combo in One Line" bounty:
the program writes a single 145-character line to /output/entry.txt.
The line defends sambal on vanilla ice cream — cold vanilla swallowing
chili heat until fire tastes like dessert.

Standard library only. No network, no secrets, no eval.
"""

import os

ENTRY = (
    "Sambal on vanilla ice cream works — the cold swallows the chili’s punch, "
    "the cream carries its smoky heat, and suddenly fire tastes like dessert."
)

OUTPUT_PATH = "/output/entry.txt"
FALLBACK_PATH = "./output/entry.txt"


def write_entry() -> str:
    """Validate the line, write it, and verify the round-trip."""
    assert 1 <= len(ENTRY) <= 199, f"line must be 1-199 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "line must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"

    path = OUTPUT_PATH
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        path = FALLBACK_PATH
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)

    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "round-trip mismatch"
    return path


def main() -> None:
    path = write_entry()
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")
    print(f"written to: {path}")


if __name__ == "__main__":
    main()
