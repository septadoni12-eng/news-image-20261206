#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261206.

Copies the committed front-page image (entry.png) to the output
directory as entry.png. Deterministic: byte-identical output on
every run. Standard library only; no network, no clock, no RNG.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(HERE / "entry.png", out_dir / "entry.png")


if __name__ == "__main__":
    main()
