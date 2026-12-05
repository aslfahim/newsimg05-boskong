#!/usr/bin/env python3
"""Entry point for make.fun news-image-20261205 (@boskong).

Standard library only. Copies the pre-rendered entry.png shipped in this
repository into $MAKEFUN_OUTPUT_DIR/entry.png, after verifying it is a
whole PNG within the competition limits (at most 1024x1024, at most 1 MiB).
The output folder is never deleted. No network, no kit files are read.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def read_png_size(data):
    """Return (width, height) parsed from the PNG IHDR chunk."""
    if len(data) < 33 or data[:8] != PNG_MAGIC:
        raise ValueError("not a PNG file")
    length, ctype = struct.unpack(">I4s", data[8:16])
    if ctype != b"IHDR" or length != 13:
        raise ValueError("missing IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    # The file must be whole: its last 12 bytes are the IEND chunk.
    if len(data) < 12 or data[-12:] != struct.pack(">I4s", 0, b"IEND") + \
            struct.pack(">I", 0xAE426082):
        raise ValueError("PNG is truncated (no IEND chunk)")
    return width, height


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    with open(SRC, "rb") as fh:
        data = fh.read()
    width, height = read_png_size(data)
    if width > MAX_DIM or height > MAX_DIM:
        print("image too large: %dx%d" % (width, height), file=sys.stderr)
        return 1
    if len(data) > MAX_BYTES:
        print("image too big: %d bytes" % len(data), file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)
    print("wrote %s (%dx%d, %d bytes)" % (dest, width, height, len(data)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
