# SPDX-License-Identifier: MIT
"""Write the entry picture: Santa's reindeer caught napping on Christmas Eve.

The picture was generated for this bounty and ships beside this file as
picture.jpg (1024x768 JPEG). The program copies it to /output/entry.png,
which the gate accepts as a whole JPEG under 1 MiB and 1024x1024.
"""
import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "picture.jpg")
    if not os.path.isfile(src):
        raise FileNotFoundError(f"missing entry picture: {src}")
    size = os.path.getsize(src)
    if size >= 1024 * 1024:
        raise ValueError(f"picture.jpg must be under 1 MiB, got {size} bytes")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")


if __name__ == "__main__":
    main()
