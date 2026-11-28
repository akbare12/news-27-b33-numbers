#!/usr/bin/env python3
"""news-27 b33 — numbers-only front page entry point (STDLIB ONLY).

The picture is rendered at build time by gen.py (Pillow) and committed to
this repository as entry.png. This program only copies that file into the
directory the grader names, so it runs with nothing but the standard
library: no Pillow, no numpy, no network, no temporary files.

Output: os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "out"),
"entry.png"), copied directly with shutil.copyfile so the result keeps the
ordinary readable mode 0644. Only the destination file itself is chmodded;
the output directory and its parents are never touched.
"""
import os
import shutil

SRC_NAME = "entry.png"
DST_MODE = 0o644


def _source_path():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, SRC_NAME)
    if not os.path.isfile(src):
        raise SystemExit("missing %s next to main.py" % src)
    return src


def _dest_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    return os.path.join(out_dir, SRC_NAME)


def main():
    src = _source_path()
    dst = _dest_path()
    shutil.copyfile(src, dst)
    if os.path.getsize(dst) != os.path.getsize(src):
        raise SystemExit("copy mismatch: %s != %s" % (dst, src))
    os.chmod(dst, DST_MODE)
    return dst


if __name__ == "__main__":
    print(main())
