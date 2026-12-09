#!/usr/bin/env python3
"""Write the single-sentence noodle upgrade entry to /output/entry.txt."""

import os

ENTRY = (
    "Stir a spoonful of chili crisp and a jammy soft-boiled egg into the "
    "noodles, then top with sliced scallions for heat, richness, and crunch."
)


def main():
    # Gate: entry must be 1-180 characters of plain text.
    assert 1 <= len(ENTRY) <= 180, f"entry is {len(ENTRY)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
