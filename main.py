#!/usr/bin/env python3
"""Write one bathroom-mirror note to /output/entry.txt."""

import os

NOTE = (
    "Morning, gorgeous — you look great, the mirror's lying about "
    "the hair, and whoever used my toothbrush owes me coffee."
)


def check(note: str) -> str:
    """Enforce the gate: one line of 1-140 non-blank characters."""
    line = " ".join(note.split())
    if not 1 <= len(line) <= 140:
        raise ValueError(f"note is {len(line)} characters, gate is 1-140")
    return line


def main() -> None:
    note = check(NOTE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(note + "\n")


if __name__ == "__main__":
    main()
