# Writeup — Stealth DRM Guard (436)

**Vulnerability:** A **two-stage loader** — a tiny visible dex decrypts an
encrypted `assets/stage2.bin` at runtime using a key derived in a native
library. Reading the derivation statically reaches the same plaintext as
runtime hooking, but without running the app.

## 1. Recognize the loader

`StealthDRM.apk` contained:

- a small visible dex (the loader UI),
- `assets/stage2.bin` (encrypted),
- `libdrmguard.so` (the key material).

The loader UI was a decoy; the interesting code was in stage 2.

## 2. Static decryption

Rather than hooking `libdrmguard.so` at runtime, we reversed the **ChaCha20 key
derivation** in the native library and extracted the derived key and nonce.
With those, `stage2.bin` decrypts offline:

```python
from cryptography.hazmat.primitives.ciphers.aead import ChaCha20Poly1305
# key, nonce recovered from libdrmguard.so
stage2 = ChaCha20Poly1305(key).decrypt(nonce, ct, None)
```

Stage 2 is a second dex. Its `LicenseManager` class held a set of token
equations; solving them gave the license key, which decrypted the license
ciphertext and revealed the flag.

## 3. Why it works

An encrypted second stage only moves the secret one layer deeper. The
derivation ships in the binary, so static reversal reaches the same plaintext
a runtime hook would — just more reliably and repeatably.

## 4. Flag

```
AJCCBC{fr1da_unh00k_gu4rd-dede786c3f19938f9c9454ad1a8dcba8}
```

**Lesson:** loader pattern means: find the derivation, decrypt the stage, read
the real code. You rarely need to run the app at all.
