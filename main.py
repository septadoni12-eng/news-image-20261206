#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261206.

Copies the committed front-page image (entry.png) to the output
directory as entry.png. Deterministic: byte-identical output on
every run. Standard library only; no network, no clock, no RNG.
"""
import hashlib
import os
from pathlib import Path

HERE = Path(__file__).resolve().parent
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def main():
    src = HERE / "entry.png"
    data = src.read_bytes()
    if not data.startswith(PNG_MAGIC):
        raise ValueError("entry.png is not a PNG file")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    dest.write_bytes(data)
    digest = hashlib.sha256(data).hexdigest()
    if hashlib.sha256(dest.read_bytes()).hexdigest() != digest:
        raise ValueError("copied file does not match the committed entry.png")
    print(f"entry.png sha256 {digest} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
