# Writeup — Chronos Anomaly (431)

**Vulnerability:** NTFS **timestomping** — the attacker edited the `$STANDARD_INFORMATION`
timestamps of an alternate data stream carrier, but forgot that `$FILE_NAME`
keeps its own copy of the timestamps. The mismatch is the whole clue.

## 1. The trail

`Security.evtx` event ID 4688 (process creation) contained a PowerShell
`EncodedCommand`. Decoding it revealed a script that:

1. Reads the alternate data stream `syspulse.dat` from `diagtrack_cache.dat`.
2. Base64-decodes the stream contents.
3. XORs each byte with an 8-byte little-endian **FILETIME**, repeating.

So the payload is recoverable if — and only if — we pick the correct timestamp.
The event log did not name it directly; it pointed us at the MFT record.

## 2. MFT parsing and the timestamp trick

Parsing `$MFT` requires applying the **update-sequence fixup**: replace the last
two bytes of each 512-byte sector with the values from the fixup array, otherwise
record attributes are corrupt.

For the relevant record we collect every timestamp candidate:

- `$STANDARD_INFORMATION` — Created / Modified / MFT-changed / Accessed
- `$FILE_NAME` — the same four fields

The standard-information times had been altered (timestomped). The `$FILE_NAME`
times from record **153662** were untouched and represented the real write time.
XORing the decoded stream with that FILETIME yielded a clean JSON payload with
the flag — using any of the timestomped values produced garbage.

## 3. Decode

```python
# after MFT fixup + ADS extraction
raw = base64.b64decode(ads_bytes)          # syspulse.dat
key = struct.pack('<Q', filetime_from_FILENAME_record_153662)
plain = bytes(b ^ key[i % 8] for i, b in enumerate(raw))
# strip UTF-8 BOM, json.loads -> flag
```

## 4. Flag

```
AJCCBC{mft_t1m3st0mp_4ds_hunt-faed7d39aa0e6c7222ce39fa48ef7f2f}
```

**Lesson:** when two timestamp attributes disagree, the disagreement is the
signal. Timestompers edit the one everyone reads; the other one survives.
