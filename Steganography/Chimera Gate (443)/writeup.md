# Writeup — Chimera Gate (443)

**Vulnerability:** A polyglot file — a ZIP archive appended after the PNG's IEND
chunk — hides a report inside an innocent-looking image.

## 1. Detect the appended data

`badge_verification.png` renders normally, but its size is larger than the image
data requires. Inspecting the tail shows bytes after the PNG `IEND` chunk:

```
... IEND [PNG CRC]  PK\x03\x04 ...   <- ZIP local file header
```

## 2. Carve the archive

Splitting at the `PK` signature and unzipping the carved archive yields
`exfil_report.txt`, which contains the containment token.

```python
data = open('badge_verification.png','rb').read()
i = data.index(b'PK\x03\x04')
open('hidden.zip','wb').write(data[i:])
```

## 3. Flag

```
AJCCBC{p0lygl0t_tr41l3r-331c8cea864a8b3fd46202c4b4137a15}
```
