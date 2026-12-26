#!/usr/bin/env python3
"""Draw Your Wisp Open Golf Card — Hana Ich.

Ships the finished golf card as entry.png beside this file and writes
it to /output/entry.png, after checking the competition gate: a whole
PNG, at most 1024x1024 pixels and at most 1 MiB.
"""
import binascii
import os
import struct
import sys

MAX_BYTES = 1_048_576
MAX_SIDE = 1024
SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png(data):
    """Return (width, height) if data passes the gate, else raise."""
    if len(data) > MAX_BYTES:
        raise ValueError("entry.png is %d bytes, over the 1 MiB gate" % len(data))
    if not data.startswith(SIGNATURE):
        raise ValueError("entry.png does not start with the PNG signature")
    if data[12:16] != b"IHDR":
        raise ValueError("entry.png is missing its IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if not (0 < width <= MAX_SIDE and 0 < height <= MAX_SIDE):
        raise ValueError("entry.png is %dx%d, over the 1024 gate" % (width, height))
    # Walk every chunk: lengths must stay inside the file, each CRC
    # must match, and the image data and end marker must both appear.
    pos = len(SIGNATURE)
    seen_idat = False
    seen_iend = False
    while pos + 12 <= len(data):
        (length,) = struct.unpack(">I", data[pos:pos + 4])
        kind = data[pos + 4:pos + 8]
        end = pos + 8 + length
        if end + 4 > len(data):
            raise ValueError("entry.png chunk %r runs past end of file" % kind)
        (crc,) = struct.unpack(">I", data[end:end + 4])
        if binascii.crc32(data[pos + 4:end]) & 0xFFFFFFFF != crc:
            raise ValueError("entry.png chunk %r fails its CRC" % kind)
        seen_idat = seen_idat or kind == b"IDAT"
        seen_iend = seen_iend or kind == b"IEND"
        pos = end + 4
        if seen_iend:
            break
    if not seen_idat:
        raise ValueError("entry.png has no IDAT image data")
    if not seen_iend:
        raise ValueError("entry.png is truncated (no IEND chunk)")
    return width, height


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.png")
    with open(source, "rb") as fh:
        data = fh.read()
    width, height = check_png(data)

    dest = source
    try:
        os.makedirs("/output", exist_ok=True)
        target = "/output/entry.png"
        tmp = target + ".tmp"
        with open(tmp, "wb") as fh:
            fh.write(data)
        os.replace(tmp, target)
        dest = target
    except OSError:
        # No writable /output (local run): the validated card already
        # sits beside main.py, so there is nothing more to write.
        pass
    print("wrote %s: %dx%d, %d bytes" % (dest, width, height, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
