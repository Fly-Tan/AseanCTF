# Writeup — Silent Wire (439)

**Vulnerability:** TLS 1.3 hid a **gRPC/HTTP2 covert channel**. The handout
included `sslkeys.log`, so decryption was a configuration change; the real work
was triaging the decrypted flows and reassembling a chunked protobuf stream.

## 1. Decrypt

Loading `sslkeys.log` into the dissector (Wireshark/tshark) decrypted all TLS
sessions. No crypto attack needed — the keylog was handed to us.

## 2. Triage by SNI

With the flows visible, sorting by SNI quickly isolated the anomaly:
`telemetry.crowdsentinel-cloud.com` speaking HTTP/2 gRPC was not normal browsing.
A browser profile does not make gRPC calls to a telemetry host.

## 3. Reassemble the gRPC stream

Dissecting the gRPC messages revealed protobuf chunks with sequence numbers
0–3 and CRC32 checks confirming the intended order. Concatenating the payloads
in sequence produced a zlib stream — the `78 da` magic gave the compression
format away. Decompressing yielded the flag.

## 4. Why it works

A keylog plus SNI triage turns encrypted noise into a short list of interesting
flows. Protobuf chunking with CRCs is just framing; once decrypted, reassembly
and decompression are mechanical.

## 5. Flag

```
AJCCBC{grpc_pr0t0buf_http2_d1ss3ct-6d88331d45745e55d439f183cf09bcf7}
```

**Lesson:** decrypt first, then triage by SNI. The weird flow names itself —
gRPC to a telemetry host is a signal, not browsing.
