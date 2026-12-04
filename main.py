#!/usr/bin/env python3
"""news-image-20261205 entrypoint.

Writes one image summing up the world's news of Saturday 5 December 2026
to /output/entry.png. The image is baked into this repo as entry.png
(built programmatically with Pillow: 40 dated stories, world map, timeline,
explicit date check); this script only copies it to the output path.
Stdlib-only, no network, no extra dependencies at grading time.
"""
import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DST = "/output/entry.png"


def main():
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    shutil.copyfile(SRC, DST)
    with open(DST, "rb") as f:
        magic = f.read(8)
    if magic != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("output is not a PNG file")
    print(f"wrote {DST} ({os.path.getsize(DST)} bytes)")


if __name__ == "__main__":
    sys.exit(main())
