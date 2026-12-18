#!/usr/bin/env python3
"""One Line: The Fridge at Midnight — writes the entry line to entry.txt."""

import os
from pathlib import Path

# Joke structure: concrete midnight detail (shredded cheese from the bag),
# an absurd self-image (a raccoon with a mortgage — feral, yet an adult),
# then a closing twist that recasts the pickle jar as a witness to silence.
LINE = (
    "At 1am I opened the fridge, ate shredded cheese straight from the bag "
    "like a raccoon with a mortgage, and whispered, 'We never speak of "
    "this,' to the only witness: the pickle jar."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
