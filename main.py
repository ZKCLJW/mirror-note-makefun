#!/usr/bin/env python3
"""Write the bathroom-mirror note this entry exists to leave behind.

The whole competition is one line somebody would tape to the glass for
the person they live with, so the program is deliberately tiny: it
holds that line, checks it stays inside the 140-character gate, and
drops it where the harness looks for it.
"""

import os
from pathlib import Path

# Warm first, teasing second, and a small errand at the end so the
# note feels like it came from a real shared morning rather than a
# greeting card. The toothpaste detail is the mirror-specific bit:
# it only makes sense read while looking at your own chin.
NOTE = (
    "Morning, gorgeous — toothpaste on your chin, coffee's on, "
    "and you still owe me a kiss at the door."
)


def output_path() -> Path:
    """Where the harness expects the entry text.

    Locally MAKEFUN_OUTPUT_DIR can point at a scratch folder so a
    test run never needs permission to write at the filesystem root.
    """
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(folder) / "entry.txt"


def main() -> None:
    if not 1 <= len(NOTE) <= 140:
        raise ValueError(f"note is {len(NOTE)} characters, gate is 1-140")
    if "\n" in NOTE:
        raise ValueError("a mirror note is one line, not a paragraph")
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(NOTE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
