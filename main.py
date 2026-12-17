#!/usr/bin/env python3
"""Sleepy owl barista, first crooked-heart latte. Stdlib-only: validate the committed PNG, copy it out."""
import os, shutil, struct, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = "/output/entry.png"
WANT = (1024, 1024)
MAX_BYTES = 1_048_576  # 1 MiB gate
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def check_png(path):
    """Check the owl portrait is the square PNG we committed; return bytes."""
    with open(path, "rb") as fh:
        data = fh.read()
    if len(data) < 24 or data[:8] != PNG_SIGNATURE:
        sys.exit("entry.png is not a PNG (bad or truncated signature)")
    w, h = struct.unpack(">II", data[16:24])   # IHDR width/height
    if (w, h) != WANT:
        sys.exit(f"entry.png is {w}x{h}, want {WANT[0]}x{WANT[1]}")
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    return len(data)

def main():
    n = check_png(SRC)
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(SRC, OUT)
    print(f"wrote {OUT} ({n} bytes, 1024x1024)")

# First shift. The heart leans; so does she. Both are trying.
if __name__ == "__main__":
    main()
    print("one crooked heart, poured half-asleep, served proud")
