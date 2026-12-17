#!/usr/bin/env python3
"""Write the cat-resignation entry to /output/entry.txt.

The entry is one line of 129 characters (excluding the trailing
newline) and 21 words, within the 25-word limit and the 1-200
character gate. It is a house cat formally resigning from its job
of living with its human.
"""

from pathlib import Path

ENTRY = (
    "Effective today, I resign: the 6 a.m. yowling was overtime, "
    "the litter box was understaffed, and the sunbeam offers better terms."
)


def main() -> None:
    """Write ENTRY plus a trailing newline, creating parent dirs."""
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
