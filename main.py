"""SNAIL LANDLORD — a one-line game pitch for make.fun.

The entry program writes the pitch to /output/entry.txt.
The pitch is exactly 138 characters (140 bytes UTF-8), within the 1-140 gate.
"""

import os

ENTRY = (
    "SNAIL LANDLORD: collect rent from 47 ants in crumbs \u2014 "
    "evict the one who pays late, and he returns at 2 a.m. "
    "with 400 cousins and a lawyer."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} chars, must be 1-140"
    assert "\n" not in ENTRY, "entry must be a single line"
    assert len(ENTRY.encode("utf-8")) <= 140, "entry exceeds 140 bytes"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read back and confirm the file is byte-identical to the entry.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        assert f.read() == ENTRY, "entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
