#!/usr/bin/env python3
"""Entry point for news-image-20261204.

Copies the front page built at build time (entry.png) to the output
directory the grader names. No network, no model calls, no randomness.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAX_BYTES = 1048576
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def fail(msg):
    print("main.py: " + msg, file=sys.stderr)
    return 1


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get(
        "OUTPUT_DIR") or "/output"
    try:
        with open(SRC, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        return fail("cannot read entry.png: %s" % exc)
    if data[:8] != PNG_MAGIC:
        return fail("entry.png is not a PNG file")
    if len(data) > MAX_BYTES:
        return fail("entry.png is %d bytes, over the 1 MiB cap" % len(data))
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    with open(dest, "wb") as fh:
        fh.write(data)
    os.chmod(dest, 0o644)
    print("wrote %s (%d bytes)" % (dest, len(data)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
