# Writeup — SCADA Pulse (429)

**Vulnerability:** A stream cipher XORs telemetry with the output of a 64-bit LCG
whose multiplier `a` and increment `c` were thought hidden in eFUSE — but known
plaintext/ciphertext pairs leak them trivially.

## 1. The cipher

`hydrapulse_telemetry.py` implements:

```
X_{n+1} = (a * X_n + c) mod 2^64
keystream = concat( X_i .to_bytes(8,'little') )
ciphertext = plaintext XOR keystream
```

Modulus `m = 2^64` is public; `a` and `c` are the only secrets.

## 2. Known-plaintext recovery

The capture contains routine packets with **both** plaintext and ciphertext, e.g.:

```
packet 0: plaintext {"t":21}  -> ciphertext 0b7d3ee40eb48331
packet 1: plaintext {"p":45}  -> ciphertext 84f572a649713f25
```

XOR gives the raw 64-bit keystream blocks `X_1`, `X_2`, ... directly.

For consecutive LCG outputs:

```
X_2 - X_1 = a * (X_1 - X_0)  (mod 2^64)
```

With three consecutive recovered states we have two linear equations in `a` and
`c` over `Z/2^64`. Solving them (careful with the non-invertible even factors —
use the odd part / lattice or simply solve the linear congruence) yields:

```
a = 6364136223846793005
c = 1442695040888963407
```

## 3. Decrypt the emergency packet

Re-seed the LCG with the recovered parameters, generate the keystream, and XOR
it with the emergency/interesting ciphertext record in the capture. The
plaintext is the incident verification token.

## 4. Flag

```
AJCCBC{lc_prng_st4t3_r3c0v3ry-7d006fe85184fdb00350647e604acd3a}
```
