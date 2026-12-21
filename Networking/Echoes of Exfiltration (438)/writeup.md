# Writeup — Echoes of Exfiltration (438)

**Vulnerability:** DNS-based covert exfiltration. Twenty-seven base32 chunks
were encoded in subdomain labels and XORed with a **per-chunk keystream**
derived from a handshake token carried in the SYN label.

## 1. Finding the channel

Filtering DNS traffic for high-entropy subdomains turned up 27 queries to
`telemetry.ns-edge-sync.com`. Each query carried one base32 chunk in its
leftmost label, tagged with a sequence index and session `a7f2`.

## 2. Two layers

Base32-decoding the chunks in sequence order produced 532 bytes — but the
result was still encrypted. Ruling out repeating-key XOR and simple PRNG
streams, the breakthrough was a token in the **SYN label**: `c4f9a12b`.

Each chunk was XORed with the first bytes of `sha256("c4f9a12b:<seq>")`, i.e. a
distinct keystream per chunk indexed by its sequence number:

```python
ks = hashlib.sha256(f"{TOKEN}:{seq}".encode()).digest()
out += bytes(c ^ ks[i] for i, c in enumerate(raw_chunk))
```

## 3. Unpacking

Concatenating the decrypted chunks gave a gzip stream, which decompressed to a
tar archive containing `confidential_report.txt` with the flag.

## 4. Why it works

Per-chunk keystreams derived from a handshake token defeat single-key analysis —
there is no repeating key to detect. But the receiver must know the token, and
it had to travel with the traffic. It did, in the SYN label.

## 5. Flag

```
AJCCBC{dns_subd0m41n_c0v3rt_3xf1l-f346038e59d23622173734bc6312b5f9}
```

**Lesson:** if the receiver can decrypt, the key traveled somehow. Find where —
handshakes and metadata are the usual hiding spots.
