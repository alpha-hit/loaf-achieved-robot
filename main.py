#!/usr/bin/env python3
"""Loaf Achieved -- one picture for the make.fun bounty
"Loaf Achieved: A Flour-Dusted Robot's First Sourdough".

The brief: ONE picture of a tiny, earnest kitchen robot that has
clearly lost a fight with a bag of flour -- apron and face dusted
white, one glowing eye squinting with pride, both arms hoisting a
hilariously lopsided sourdough loaf that leans like it might slide
off the board. The robot's hopeful face and the sagging loaf are the
centre of the joke, the kitchen stays warm and inviting, and the
picture reads at a glance. A pairwise image judge, briefed as a warm
3D animated film concept artist, ranks character charm first,
comedic timing second, visual clarity third.

Three original composition concepts were drafted before generating:

  A. "Trophy lift" (CHOSEN). Dead-centre frontal robot hoisting the
     board overhead like a championship trophy, loaf sagging and
     drooping over the board's edge, one glowing amber eye wide and
     hopeful, the other squinting shut with pride, a white flour
     handprint smeared on one cheek, gingham apron dusted white, a
     torn flour bag slumped defeated at its feet, round kitchen
     window glowing behind it like a halo. Face and loaf share the
     centre, the joke lands in one glance at thumbnail size, and
     every element of the brief is visible without hunting.
  B. "Countertop presentation". Rejected: the loaf fills the
     foreground on the counter and the robot peeks over it from
     behind. The bread becomes the subject and the face -- where
     the charm lives -- shrinks to a background detail; the arms
     stop hoisting, so the proud-effort comedy disappears.
  C. "Victorious over the flour bag". Rejected: robot standing with
     one foot on the torn flour bag, loaf tucked under one arm.
     Two jokes compete, the loaf is no longer hoisted by both arms
     as the brief asks, and the sagging-lean gag gets lost at the
     edge of the frame.

The chosen picture ships in this repository as loaf.png (1600x1600).
This program is the entrypoint the grader runs: pure Python standard
library, no network, no randomness. It validates the shipped PNG
(signature, IHDR dimensions, pinned byte size and SHA-256, so a
corrupted or swapped asset fails loudly instead of being judged),
then copies it byte-for-byte to the output directory as entry.png --
the exact file name the image judge compares -- and prints the path.
Two runs therefore produce identical output, as the deterministic-run
check requires.

Output: $MAKEFUN_OUTPUT_DIR/entry.png when that variable is set
(the grader runs from a read-only directory and points it at
/output), otherwise ./entry.png. The copy is chmodded 0644.

Usage:
    python3 main.py [--out PATH]
"""

import argparse
import hashlib
import os
import struct
import sys

# The shipped picture, pinned so the judged bytes are the reviewed
# bytes: 1600x1600 PNG, 2,538,255 bytes.
ASSET_NAME = "loaf.png"
OUT_NAME = "entry.png"
EXPECTED_WIDTH = 1600
EXPECTED_HEIGHT = 1600
EXPECTED_BYTES = 2538255
EXPECTED_SHA256 = (
    "b07c84bc0dc25886a7ab8aaad8f64fa4de62b539ea32682ed92aa1d2ff11a582"
)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def asset_path():
    """Locate loaf.png beside this file (the grader mounts the whole
    repository read-only at /bot, so the asset sits next to main.py
    regardless of the working directory)."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, ASSET_NAME)


def read_asset(path):
    """Read the shipped picture and verify it is exactly the reviewed
    PNG: signature first, then IHDR dimensions, then size and hash."""
    with open(path, "rb") as handle:
        data = handle.read()
    if not data.startswith(PNG_SIGNATURE):
        raise ValueError(f"{path} is not a PNG file")
    if len(data) < 24 or data[12:16] != b"IHDR":
        raise ValueError(f"{path} has no IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"{path} is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    if len(data) != EXPECTED_BYTES:
        raise ValueError(
            f"{path} is {len(data)} bytes, expected {EXPECTED_BYTES}"
        )
    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"{path} sha256 {digest} != pinned asset")
    return data


def output_path(explicit):
    """Where entry.png goes: an explicit --out wins, then the
    grader's $MAKEFUN_OUTPUT_DIR, then the current directory."""
    if explicit:
        return explicit
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, OUT_NAME)
    return OUT_NAME


def write_entry(data, dest):
    """Write the picture byte-for-byte, creating the output
    directory if needed, and make the result world-readable."""
    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    with open(dest, "wb") as handle:
        handle.write(data)
    os.chmod(dest, 0o644)
    # Read the copy back: the judged file must be the pinned picture,
    # not a truncated write on a full or flaky output mount.
    with open(dest, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        raise ValueError(f"{dest} does not match the pinned picture")
    return dest


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the Loaf Achieved picture as entry.png."
    )
    parser.add_argument(
        "--out",
        default=None,
        help="output path (default: $MAKEFUN_OUTPUT_DIR/entry.png "
        "or ./entry.png)",
    )
    args = parser.parse_args(argv)

    data = read_asset(asset_path())
    dest = write_entry(data, output_path(args.out))
    print(dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
