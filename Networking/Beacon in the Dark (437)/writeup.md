# Writeup — Beacon in the Dark (437)

**Vulnerability:** A custom UDP protocol (BMSP) fragments a plaintext runbook
into unencrypted 20-byte chunks that are reassembled by a sequence field.

## 1. Traffic

The capture shows UDP datagrams on port 9200 from a controller to a workstation.
Payloads use a custom "BMSP" framing with a message-type byte. Type `0x03` messages
carry text shards; each has a 16-bit **sequence number** and a 20-byte payload.

## 2. Reassembly

Filtering type-0x03 frames and sorting by the header sequence field (100..152,
65 shards) reconstructs the text. Some shards are duplicated/corrupted and must
be skipped by tracking the expected sequence. The reassembled text is an
"EMERGENCY CONTROLLER RUNBOOK" containing:

```
EMERGENCY CONTROLLER OVERRIDE TOKEN: AJCCBC{...}
```

## 3. Flag

```
AJCCBC{un3ncrypt3d_s3ns0r_chunk_str34m-69513bd5ab12f45abee69696c162b6e9}
```

> Note: the token is transmitted in cleartext — the only "challenge" is finding
> the right framing and ordering.
