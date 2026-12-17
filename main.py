#!/usr/bin/env python3
"""Entry for make.fun bounty: One Image: A Friendly Robot Trying to Bake Bread.

Copies the stored picture (entry.jpg, 1024x1024 JPEG) to
$MAKEFUN_OUTPUT_DIR/entry.png, falling back to /output/entry.png.
Stdlib only; no network, no Pillow.
"""

import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.jpg"
MAX_BYTES = 1_048_576  # 1 MiB gate cap


def output_dir() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(raw) if raw else Path("/output")


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Read (width, height) from a JPEG's SOF0/SOF2 segment, stdlib only."""
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("not a JPEG (missing SOI marker)")
    i = 2
    while i + 4 <= len(data):
        if data[i] != 0xFF:
            raise ValueError(f"bad JPEG marker at offset {i}")
        marker = data[i + 1]
        if marker in (0xC0, 0xC2):  # SOF0 / SOF2 carry the frame size
            height = int.from_bytes(data[i + 5 : i + 7], "big")
            width = int.from_bytes(data[i + 7 : i + 9], "big")
            return width, height
        if marker == 0xD9 or marker == 0xDA:  # EOI / SOS before any SOF
            break
        seg_len = int.from_bytes(data[i + 2 : i + 4], "big")
        if seg_len < 2:
            raise ValueError(f"bad JPEG segment length at offset {i}")
        i += 2 + seg_len
    raise ValueError("no JPEG SOF segment found")


def main() -> int:
    if not SOURCE.is_file():
        print(f"missing stored picture: {SOURCE}", file=sys.stderr)
        return 1
    data = SOURCE.read_bytes()
    size = len(data)
    if size == 0 or size > MAX_BYTES:
        print(f"stored picture size {size} outside 1..{MAX_BYTES}", file=sys.stderr)
        return 1
    try:
        width, height = jpeg_dimensions(data)
    except ValueError as exc:
        print(f"stored picture invalid: {exc}", file=sys.stderr)
        return 1
    if (width, height) != (1024, 1024):
        print(f"stored picture is {width}x{height}, gate wants 1024x1024", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / "entry.png"
    dest.write_bytes(data)
    if dest.read_bytes() != data:
        print(f"output {dest} does not match stored picture", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({size} bytes, {width}x{height} JPEG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
