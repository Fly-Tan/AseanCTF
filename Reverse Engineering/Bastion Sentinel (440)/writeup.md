# Writeup — Bastion Sentinel (440)

**Vulnerability:** A stripped ELF validates an activation key through a
table-driven DFA with **no plaintext strings**. Recovering the table reveals the
single accepted key.

## 1. Triage

`incident_triage.txt` specifies the key format:

```
AUTH-XXXX-XXXX-XXXX   (19 chars, segments of decimal digits)
```

The binary prints nothing useful with `strings` and exits unless given the
correct key.

## 2. Recovering the DFA

Disassembly shows a 256-byte state transition table at virtual address `0x3260`,
organised as 256 rows x 8 bytes — a byte-at-a-time DFA over the key characters.
Running the accept/reject transitions backwards (or brute-forcing 4 digits per
segment against the table) yields the unique accepted key:

```
AUTH-7731-9842-8819
```

## 3. Extract the payload

Supplying that key to `bastion_agent` makes it decrypt and print its embedded
payload, the containment token.

## 4. Flag

```
AJCCBC{b4st10n_st4t3_m4ch1n3-4d0fbd3cb08e31d445f5f3a8fa8ba8fb}
```
