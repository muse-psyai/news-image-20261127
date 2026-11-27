#!/usr/bin/env python3
"""make.fun entry: news-image-20261127.

Writes the pre-drawn front page (entry.png, shipped in this repository)
to the output directory as entry.png. Deterministic: the same bytes on
every run, no network, no clock, no randomness, standard library only.
The image itself was drawn by build_image.py, also shipped here.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(SRC, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()
