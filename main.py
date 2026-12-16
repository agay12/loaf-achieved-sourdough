#!/usr/bin/env python3
"""make.fun loaf-achieved entry: write the picture to /output/entry.png.

The picture (entry.png, held in this repository) shows a tiny, earnest kitchen
robot dusted in flour proudly hoisting a hilariously lopsided sourdough loaf
overhead on a wooden board. This program copies the picture to the output
directory unchanged, so both runs write the same bytes with no network and no
randomness.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


MAX_BYTES = 1048576  # the gate: /output/entry.png must be at most 1 MiB


def main() -> None:
    size = os.path.getsize(SRC)
    if size > MAX_BYTES:
        raise SystemExit(f"entry.png is {size} bytes, over the 1 MiB gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
