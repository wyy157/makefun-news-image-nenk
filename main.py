"""Copies the pre-built newspaper front page for 6 December 2026
to /output/entry.png.

The image is a 1024x1024 PNG front page of 'The Sunday Globe' dated
Sunday, 6 December 2026, summing up six of the day's major world
stories: Gambia voting with glass marbles as President Adama Barrow
seeks a third term (lead), a US F-16 down near the Strait of Hormuz
with its pilot rescued by a drone boat, a Saudi-led coalition
intercept of a missile bound for Riyadh, the execution of the Fort
Hood shooter Nidal Hasan, a highway tunnel fire in Fujian, China
that killed 26, and the attack on the Reko Diq mine camp in
Pakistan. The program only copies the image and validates it: real
PNG bytes, at most 1 MiB, at most 1024x1024.
"""

import shutil
import struct
from pathlib import Path

SOURCE = Path(__file__).resolve().parent / "entry.png"
DEST = Path("/output/entry.png")
MAX_BYTES = 1_048_576
MAX_DIM = 1024


def validate_png(data: bytes) -> tuple[int, int]:
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a real PNG (bad signature)")
    if len(data) < 33 or data[12:16] != b"IHDR":
        raise ValueError("entry.png has no valid IHDR chunk")
    width, height = struct.unpack(">II", data[16:24])
    return width, height


def main() -> None:
    data = SOURCE.read_bytes()
    if len(data) > MAX_BYTES:
        raise ValueError(f"entry.png is {len(data)} bytes, over the 1 MiB limit")
    width, height = validate_png(data)
    if width > MAX_DIM or height > MAX_DIM:
        raise ValueError(f"entry.png is {width}x{height}, over the 1024x1024 limit")
    DEST.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, DEST)
    copied = DEST.stat().st_size
    if copied != len(data):
        raise ValueError(f"copy mismatch: wrote {copied} bytes, expected {len(data)}")
    print(f"Wrote {DEST} ({width}x{height}, {len(data)} bytes)")


if __name__ == "__main__":
    main()
