# Writeup — Hyperion Aegis (441)

**Vulnerability:** A staging binary checks an operator token through a JIT blob
obfuscated with XOR + an FNV-1a-style hash constant, expressing eight
mixed-boolean-arithmetic (MBA) constraints. Symbolic execution solves them.

## 1. Staging binary

`hyperion_sentinel` is a stripped 64-bit ELF with minimal readable strings. It
decodes a small blob at virtual address `0x34a0`, XOR-decrypts it with a key
involving the FNV constant `0x690`, and interprets the result as validation code.

## 2. Recover the constraints

Decoding the blob reveals **eight MBA equations** over the bytes of a 32-character
token. MBA expressions (combinations of `xor`, `and`, `or`, `+`, `~`) are designed
to resist direct reading but collapse under symbolic execution.

Using `z3` with one BitVec symbol per token byte and the eight constraints:

```python
s = Solver()
tok = [BitVec(f'c{i}', 8) for i in range(32)]
# add the 8 decoded MBA constraints
assert s.check() == sat
```

yields the unique 32-byte key:

```
HYP3R10N_AEGIS_J1T_MBA_SOLVER_99
```

## 3. Decrypt the payload

Passing that token to the binary makes it decrypt its secured stage-2 payload,
which contains the containment token.

## 4. Flag

```
AJCCBC{hyp3r10n_j1t_c0nstr41nts-cb7ea159e72dfa9a535bd140f02bffe6}
```
