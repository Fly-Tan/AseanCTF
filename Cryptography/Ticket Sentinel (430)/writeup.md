# Writeup — Ticket Sentinel (430)

**Vulnerability:** AES-128-GCM is used with a **reused nonce** for two different
plaintexts. The GF(2^128) GHASH authentication key `H` can be recovered from the
two tags, enabling a fully forged ticket for the privileged command.

## 1. Nonce reuse

`intercepted_tickets.json` gives two tickets under the same nonce
`7e05f72a42592d7b6d61736a`, with known plaintexts and ciphertexts. XORing
plaintext with ciphertext yields the raw AES-CTR keystream — identical for both
tickets. This already lets us encrypt any same-length plaintext.

## 2. Recover the GHASH subkey H

In GCM, `tag = E_K(J0) XOR GHASH(H, ct)`, where `GHASH` is a polynomial in `H`
over GF(2^128). Because the two tickets share `E_K(J0)`:

```
tag1 XOR tag2 = GHASH(H, ct1) XOR GHASH(H, ct2)
```

This is a polynomial equation in `H`. Since `H` is a root of `x^(2^128) + x`
over GF(2), computing `gcd(polynomial, x^(2^128)+x)` isolates the linear factor.
The degree-6 gcd gives:

```
H = 0x5599a99531b8bc5a00d2fdfe9bdb523c
```

Then `T0 = tag XOR GHASH(H, ct)` recovers the constant `E_K(J0)`.

`gf2p128.py` supplies the field arithmetic (`gf_mult`, `gf_inv`, reduction
polynomial `0xe1000...`) used for the GHASH computation.

## 3. Forge the admin ticket

The `TARGET_COMMAND` in `dispatch_service.py` is:

```
{"action":"vault_export","scope":"master_credentials","admin":1}
```

Encrypt it with the reused keystream (64-byte CTR stream) and compute a valid
GHASH tag:

```
ct   = 9ab86c2c...7853c29   (64 bytes)
tag  = ce67d86ae03ccb7e2735d6fecea77a52
```

`sha256(ct + tag)` matches `VERIFICATION_DIGEST`, so `verify_ticket()` accepts it.

## 4. Open the vault

The service decrypts its vault with:

```
vault_stream = sha256(tag + b":vault_release_token")
flag = vault_bytes XOR repeated(vault_stream)
```

XORing `ENCRYPTED_VAULT_HEX` with that keystream reveals the flag.

## 5. Flag

```
AJCCBC{gcm_f0rb1dd3n_gh4sh_k3y-c0df528bedafd8af5cb5a6e7cb78231b}
```
