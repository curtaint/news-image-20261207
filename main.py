#!/usr/bin/env python3
"""news-image-20261207 entry program (Python 3.13 standard library only).

Copies the pre-drawn front page `entry.png` (sitting next to this
file) to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`).

The program reads no environment value except `MAKEFUN_OUTPUT_DIR`,
uses no network, no randomness and no clock, and is deterministic:
two runs write byte-identical output.

Gate checks (reported on stderr, non-zero exit on failure):
- entry.png exists and is a whole PNG (8-byte signature, IHDR present)
- file size at most 1 MiB (1,048,576 bytes)
- image dimensions at most 1024 x 1024 pixels
"""

import os
import struct
import sys

MAX_BYTES = 1048576
MAX_DIM = 1024


def fail(msg):
    print("gate violation: %s" % msg, file=sys.stderr)
    return 1


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    dst = os.path.join(out_dir, "entry.png")

    try:
        with open(src, "rb") as f:
            data = f.read()
    except OSError as e:
        return fail("cannot read entry.png: %s" % e)

    if len(data) > MAX_BYTES:
        return fail("entry.png is %d bytes (> %d)" % (len(data), MAX_BYTES))
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        return fail("entry.png is not a PNG (bad signature)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        return fail("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if width > MAX_DIM or height > MAX_DIM:
        return fail("image is %dx%d (> %dx%d)" % (width, height, MAX_DIM, MAX_DIM))
    if data[-12:] != b"\x00\x00\x00\x00IEND\xaeB`\x82":
        return fail("entry.png does not end with a valid IEND chunk")

    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(dst, "wb") as f:
            f.write(data)
    except OSError as e:
        return fail("cannot write %s: %s" % (dst, e))

    print("wrote %s (%d bytes, %dx%d)" % (dst, len(data), width, height))
    return 0


if __name__ == "__main__":
    sys.exit(main())
