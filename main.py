#!/usr/bin/env python3
"""Sum up Saturday 5 December 2026's world news in one image.

Writes the entry image to /output/entry.png (or $MAKEFUN_OUTPUT_DIR,
or $ENTRY_OUTPUT for local testing). No network access, no clock,
no randomness: the image is the one this repository holds at
output/entry.png, drawn by the agent that built this entry with
Pillow from the news text embedded in the original drawing program,
and this program copies its bytes unchanged, so every run writes
the identical file.

Run:  python3 main.py
Needs: Python 3.13 standard library only (no Pillow, no other
dependency), so it runs in the grader's plain python image.
"""

import os
import shutil

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(BASE, "output", "entry.png")

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
OUT = os.environ.get("ENTRY_OUTPUT") or os.path.join(OUT_DIR, "entry.png")


def main():
    os.makedirs(os.path.dirname(OUT) or ".", exist_ok=True)
    shutil.copyfile(SRC, OUT)
    os.chmod(OUT, 0o644)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
