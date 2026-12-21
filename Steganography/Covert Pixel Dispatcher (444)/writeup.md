# Writeup — Covert Pixel Dispatcher (444)

**Vulnerability:** LSB steganography with a **shuffled pixel order** and a
**dynamic colour channel**. `incident_intel.txt` documents the exact extraction
algorithm used by the carved stager.

## 1. The algorithm (from incident_intel.txt)

1. **Seed:** take the 13-byte IHDR data (right after the `IHDR` marker) and use
   its CRC32 as the PRNG seed.
2. **Permutation:** build `[(x,y) for y in range(h) for x in range(w)]` and
   shuffle it with `random.seed(crc32)` (Mersenne Twister).
3. **Channel steering:** for each coordinate in the shuffled order, the active
   channel is `(x + y) % 3` (0=R, 1=G, 2=B); its LSB carries one payload bit.
4. **Framing:** the first 32 bits (big-endian) are the payload length `L`; the
   next `L*8` bits are the bytes of a **zlib/DEFLATE**-compressed JSON payload.

## 2. Decode

```python
import zlib, struct, random, binascii
from PIL import Image
im = Image.open('profile_avatar.png'); px = im.load()
w,h = im.size
ihdr = <13-byte IHDR data>
random.seed(binascii.crc32(ihdr) & 0xffffffff)
coords = [(x,y) for y in range(h) for x in range(w)]
random.shuffle(coords)
bits = []
for (x,y) in coords:
    c = (x+y) % 3
    bits.append(px[x,y][c] & 1)
data = bits_to_bytes(bits)
L = struct.unpack('>I', data[:4])[0]
payload = zlib.decompress(data[4:4+L])
```

The decompressed JSON's `operator_flag` field is the flag.

## 3. Flag

```
AJCCBC{prng_p1x3l_m4tr1x-aa502a8afd103b526bf8d3f8a8a8f663}
```
