#!/usr/bin/env python3
"""Write the fridge-voice dating profile entry."""

import os

ENTRY_TEXT = "He's loyal: the 2019 baking soda, one lonely egg, and expired oat milk are all still in me\u2014swipe right if you want to be kept forever, just not necessarily fed."


def write_entry(out_dir: str | None = None) -> str:
    """Write ENTRY_TEXT to entry.txt and return the path written."""
    if out_dir is None:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY_TEXT)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
