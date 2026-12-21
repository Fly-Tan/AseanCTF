#!/usr/bin/env python3
"""
Covert Pixel Dispatcher (444) — working extraction PoC.

Reconstructs the extraction routine documented in incident_intel.txt:
  1. seed  = CRC32 of the 13-byte IHDR chunk data
  2. order = row-major coords permuted with random.seed(seed)
  3. bit   = LSB of channel (x + y) % 3 at each coord (R=0, G=1, B=2)
  4. first 32 bits = big-endian length L; next L*8 bits = zlib payload

Usage:
  python3 solve.py [profile_avatar.png]

Requires: pillow
"""
import sys
import zlib
import struct
import random
import binascii

try:
    from PIL import Image
except ImportError:
    sys.exit("pillow required: pip install pillow")


def ihdr_data(path):
    """Return the 13 bytes of IHDR chunk data (after the 4-byte 'IHDR' marker)."""
    with open(path, "rb") as fh:
        raw = fh.read()
    offset = raw.index(b"IHDR")
    return raw[offset + 4: offset + 17]


def bits_to_bytes(bits):
    return bytes(
        int("".join(str(b) for b in bits[i:i + 8]), 2)
        for i in range(0, len(bits) - 7, 8)
    )


def extract(path):
    im = Image.open(path).convert("RGB")
    px = im.load()
    w, h = im.size

    seed = binascii.crc32(ihdr_data(path)) & 0xFFFFFFFF
    random.seed(seed)
    coords = [(x, y) for y in range(h) for x in range(w)]
    random.shuffle(coords)

    bits = [px[x, y][(x + y) % 3] & 1 for (x, y) in coords]
    data = bits_to_bytes(bits)

    length = struct.unpack(">I", data[:4])[0]
    payload = zlib.decompress(data[4:4 + length])
    return payload


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "profile_avatar.png"
    payload = extract(path)
    text = payload.decode("utf-8", "replace")
    print(text)
    import re
    m = re.search(r"AJCCBC\{[^}]+\}", text)
    if m:
        print("\nFLAG:", m.group(0))


if __name__ == "__main__":
    main()
