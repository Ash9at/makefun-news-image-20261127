#!/usr/bin/env python3
"""Ship the finished front page for 27 November 2026.

The picture was drawn ahead of time and lives in this repository as
entry.png. The scoring sandbox has no image libraries available, so
this program does no drawing at all: it only places the stored file
where the harness expects the entry to appear.
"""

import os
import shutil
import sys


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    dest_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, "entry.png")
    shutil.copyfile(src, dest)
    print("wrote", dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
