#!/usr/bin/env python3
"""The World in One Day — 28 November 2026.

Writes the entry image to /output/entry.png. The image itself is a
newspaper front page summing up Saturday 28 November 2026's world
news: the school blast in Kunar, the Victorian election landslide,
Taiwan's local elections, the Riyadh missile interception and the
MSF deaths in Gaza, the Ukraine drone night, and the Shakahola
cult verdict. It is drawn by build_image.py (kept in this repo) and
shipped here as entry.png; this program only copies it, so it runs
with the Python standard library alone and writes the same bytes
on every run.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print("missing entry.png next to main.py", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print("wrote", dst, os.path.getsize(dst), "bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
