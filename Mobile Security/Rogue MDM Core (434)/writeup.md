# Writeup — Rogue MDM Core (434)

**Vulnerability:** The passcode check was hidden in a **native JNI library**
shipped for multiple ABIs. An invertible S-box/checksum transform with baked-in
comparison values let us recover the accepted passcode statically.

## 1. Recon

`RogueMDM.apk` had a thin Java shell — the real check was in
`libmdmcore.so`, provided for both `arm64` and `x86_64`. Choosing the x86_64
build made the disassembly far friendlier.

## 2. Reversing the native check

The JNI function read the candidate passcode, ran it through a byte-level
**S-box substitution** followed by a chained checksum, and compared the result
against a constant table embedded in the `.so`.

Because the transform is invertible and the comparison values are static, we
can work backwards:

1. Extract the S-box table and the expected checksum bytes from the `.so`.
2. Invert the checksum to get the S-boxed bytes for each position.
3. Invert the S-box to recover the original passcode characters.

This yields the accepted passcode `MDM-ALPHA-SEC-26`. Submitting it to the app
releases the flag.

## 3. Why it works

Moving a check into native code raises the bar slightly but changes nothing
fundamental: an invertible transform plus known comparison values is a
straightforward inversion problem. And shipping an x86_64 build is a gift —
no ARM assembly required.

## 4. Flag

```
AJCCBC{jn1_sbox_ch3ck5um-7e750c1d7798b48ed0d4499c9467acaf}
```

**Lesson:** if they ship an x86_64 library, take it. Static inversion beats
dynamic hooking when the comparison values are constants in the binary.
