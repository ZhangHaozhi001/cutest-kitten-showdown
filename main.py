#!/usr/bin/env python3
"""Cutest Kitten Picture Showdown — entry program.

Writes the AI-generated kitten picture shipped with this repository to
/output/entry.png, then checks it against the competition gate:
a whole PNG or JPEG, at most 1,048,576 bytes and 1024 by 1024 pixels.

Standard library only. No network access. Python 3.13.
"""

import os
import shutil
import struct
import sys

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "asset", "entry.jpg")
OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.png")

MAX_BYTES = 1_048_576
MAX_DIMENSION = 1024


def read_jpeg_dimensions(path):
    """Return (width, height) of a JPEG file, or None if it cannot be read."""
    with open(path, "rb") as fh:
        data = fh.read(2)
        if data != b"\xff\xd8":
            return None
        while True:
            marker = fh.read(2)
            if len(marker) < 2 or marker[0] != 0xFF:
                return None
            code = marker[1]
            if code in (0xD8, 0xD9) or 0xD0 <= code <= 0xD7:
                continue
            length_bytes = fh.read(2)
            if len(length_bytes) < 2:
                return None
            length = struct.unpack(">H", length_bytes)[0]
            if code in (0xC0, 0xC1, 0xC2):
                payload = fh.read(5)
                if len(payload) < 5:
                    return None
                height, width = struct.unpack(">HH", payload[1:5])
                return width, height
            fh.seek(length - 2, 1)


def read_png_dimensions(path):
    """Return (width, height) of a PNG file, or None if it cannot be read."""
    with open(path, "rb") as fh:
        header = fh.read(24)
        if len(header) < 24 or header[:8] != b"\x89PNG\r\n\x1a\n":
            return None
        if header[12:16] != b"IHDR":
            return None
        width, height = struct.unpack(">II", header[16:24])
        return width, height


def check_image(path):
    """Validate one image file against the competition gate.

    Returns (kind, width, height, size) on success, or raises
    ValueError with a specific reason on failure.
    """
    size = os.path.getsize(path)
    if size == 0:
        raise ValueError(f"{path} is empty")
    if size > MAX_BYTES:
        raise ValueError(
            f"{path} is {size} bytes, over the {MAX_BYTES} byte limit"
        )

    with open(path, "rb") as fh:
        magic = fh.read(8)
    if magic[:2] == b"\xff\xd8":
        dimensions = read_jpeg_dimensions(path)
        kind = "JPEG"
    elif magic[:8] == b"\x89PNG\r\n\x1a\n":
        dimensions = read_png_dimensions(path)
        kind = "PNG"
    else:
        raise ValueError(f"{path} is neither a PNG nor a JPEG")

    if dimensions is None:
        raise ValueError(f"could not read the dimensions of {path}")

    width, height = dimensions
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        raise ValueError(
            f"image is {width}x{height}, over the "
            f"{MAX_DIMENSION}x{MAX_DIMENSION} limit"
        )
    if width <= 0 or height <= 0:
        raise ValueError(f"image has invalid dimensions {width}x{height}")
    return kind, width, height, size


def main():
    if not os.path.isfile(ASSET):
        print(f"error: bundled image not found: {ASSET}", file=sys.stderr)
        return 1

    # Validate the bundled asset before copying, so a damaged asset
    # fails here with a clear message instead of producing a bad entry.
    try:
        asset_kind, asset_w, asset_h, asset_size = check_image(ASSET)
    except ValueError as exc:
        print(f"error: bundled image failed the gate: {exc}", file=sys.stderr)
        return 1

    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create {OUTPUT_DIR}: {exc}", file=sys.stderr)
        return 1
    if not os.path.isdir(OUTPUT_DIR):
        print(f"error: {OUTPUT_DIR} is not a directory", file=sys.stderr)
        return 1

    shutil.copyfile(ASSET, OUTPUT_PATH)

    # The copy must be byte-identical to the asset; re-check the output
    # itself so the file the judge sees is the one that passed the gate.
    if os.path.getsize(OUTPUT_PATH) != asset_size:
        print("error: output size differs from the bundled image", file=sys.stderr)
        return 1
    try:
        kind, width, height, size = check_image(OUTPUT_PATH)
    except ValueError as exc:
        print(f"error: output failed the gate: {exc}", file=sys.stderr)
        return 1

    print(f"wrote {OUTPUT_PATH}: {kind} {width}x{height}, {size} bytes")
    print(
        f"gate: PASS ({kind}, {width}x{height} <= "
        f"{MAX_DIMENSION}x{MAX_DIMENSION}, {size} <= {MAX_BYTES} bytes)"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
