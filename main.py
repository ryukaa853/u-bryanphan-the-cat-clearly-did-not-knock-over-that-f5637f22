#!/usr/bin/env python3
"""The Cat Clearly Did Not Knock Over That Mug.

Writes the entry picture (1024x1024 PNG, under 1 MiB) to
$MAKEFUN_OUTPUT_DIR/entry.png, defaulting to /output/entry.png.

The artwork was generated for this bounty with an image model from a
brief written for it: a large fluffy orange-and-white house cat sits
perfectly calm and upright on a wooden kitchen table, head turned
sharply away with huge wide innocent eyes glancing sideways, ears
neutral and mouth in a tiny prim line, as if it has never been near
anything. Beside it a bright red coffee mug lies knocked over on its
side, dark coffee spilled in a glossy puddle across the table, and a
trail of small coffee pawprints leads from the puddle straight to the
cat's one coffee-stained front paw. One visual gag, readable at a
glance: the evidence points at the cat, and the cat is looking the
other way.

The generated picture is shipped as innocent-cat.png (palette-optimised
to stay under the 1 MiB gate) and copied byte-for-byte, so every run
writes identical output. No network, no randomness.
"""
import os
import shutil
import sys


def find_asset():
    """Locate innocent-cat.png beside this file, else in the cwd."""
    here = os.path.dirname(os.path.abspath(__file__))
    for base in (here, os.getcwd()):
        asset = os.path.join(base, "innocent-cat.png")
        if os.path.exists(asset):
            return asset
    raise FileNotFoundError("innocent-cat.png not found beside main.py")


def main():
    asset = find_asset()
    # Gate guard: the shipped picture must stay a PNG under 1 MiB.
    with open(asset, "rb") as fh:
        head = fh.read(8)
    if head != b"\x89PNG\r\n\x1a\n" or os.path.getsize(asset) > 1048576:
        raise ValueError("innocent-cat.png fails the PNG / 1 MiB gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(asset, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    sys.exit(main())
