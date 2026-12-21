# Writeup — Echo KEM (428)

**Vulnerability:** The Echo-LWE KEM reuses a **public, hardware-biased secret** and leaks
enough structure in its public samples to recover the private key with a lattice attack.

## 1. Scheme parameters

`echo_kem.py` defines an LWE-style KEM:

| Parameter | Value | Meaning |
| --- | --- | --- |
| `Q` | 12289 | modulus |
| `N` | 32 | secret dimension |
| `M` | 40 | number of public samples |
| `L` | 128 | shared-secret bits |
| `BIAS` | 40 | hardware DC bias applied to every secret coefficient |

Key generation picks `s = rng.choice([-1,0,1], size=N) + BIAS`, so every secret
coefficient lies in `{39, 40, 41}` — a tiny set centred on the public constant `BIAS`.
The error vector is `e in {-2,-1,0,1,2}^M`, and the public key is `b = (A*s + e) mod Q`.

## 2. The flaw

The bias is a **public constant**. Substituting `s = BIAS*1 + d` with `d in {-1,0,1}^N`:

```
b - BIAS * (A · 1)  =  A·d + e   (mod Q)
```

The left side is fully computable from the public key. We now have a standard
*primal LWE* instance with a ternary secret `d` and a small error `e`, which is
well within reach of lattice reduction because `N=32` is small.

## 3. Lattice recovery of the error

Build the primal lattice basis (Kannan embedding):

```
[ Q·I_M   0      0 ]   <- M rows
[ A^T     I_N    0 ]   <- N rows
[ b'      0      W ]   <- target row, b' = b - BIAS·(A·1)
```

Running LLL / Babai CVP on this basis yields a short vector revealing the
small error `e` exactly. With `e` known, the system `A·d = b' - e (mod Q)` is
solved directly for the ternary `d`, hence `s = BIAS + d`.

## 4. Decapsulation and flag

With the private `s`, decapsulation is deterministic:

```python
v = (c2 - C1·s) mod Q
bits = [ 1 if abs(val - Q//2) < Q//4 else 0 for val in v ]
shared_secret = bits_to_bytes(bits)          # 16 bytes
aes_key = hashlib.sha256(shared_secret).digest()
flag = decrypt_flag(aes_key, encrypted_flag) # AES-256-CTR
```

Decrypting `encrypted_flag` with the recovered key gives the flag.

## 5. Flag

```
AJCCBC{lll_sh0rt_v3ct0r_lwe_brk-5a5c640312c6ee24db460c9dab89f99a}
```
