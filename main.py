#!/usr/bin/env python3
"""news-image entry (Python 3.13, standard library only).

The rendered front page lives beside this file as entry.png; the program
copies it to the output directory. The copy is byte-identical on every run,
so the grader's two runs always agree. Run it locally with:

    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

os.makedirs(OUT_DIR, exist_ok=True)
shutil.copyfile(SRC, os.path.join(OUT_DIR, "entry.png"))

# Report the gate's picture limits on stderr, as the kit starter does:
# a whole PNG of at most 1 MiB and at most 1024 by 1024 pixels.
with open(SRC, "rb") as handle:
    header = handle.read(33)
size = os.path.getsize(SRC)
if header[:8] != b"\x89PNG\r\n\x1a\n":
    print("picture: entry.png is not a PNG", file=sys.stderr)
elif size > 1048576:
    print(f"picture cap: entry.png is {size} bytes (max 1048576)",
          file=sys.stderr)
else:
    width, height = struct.unpack(">II", header[16:24])
    if width > 1024 or height > 1024:
        print(f"picture cap: entry.png is {width}x{height} pixels "
              "(max 1024x1024)", file=sys.stderr)
