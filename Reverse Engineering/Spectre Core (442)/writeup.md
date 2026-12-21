# Writeup — Spectre Core (442)

**Vulnerability:** A custom bytecode VM (`spectre_runner`) executes `firmware.spc`.
Disassembling the firmware reveals an 8-round Feistel-style token check that can
be inverted.

## 1. The VM

Reverse engineering `spectre_runner` reveals an 8-byte instruction format with
opcodes for arithmetic, rotate, load/store and compare. The companion
`firmware.spc` is the VM program.

## 2. Disassemble the check

Disassembling the firmware shows an 8-round Feistel network over the token,
using multiplication by `0x9E3779B9` (the golden-ratio constant) and a rotate-left
by 13, ending with a comparison against a fixed target.

Because Feistel networks are invertible, running the rounds backwards from the
target value recovers the required token:

```
SP3CTR3!
```

## 3. Get the flag

Supplying the token to `spectre_runner` makes the firmware release its
verification token.

## 4. Flag

```
AJCCBC{sp3ctr3_vm_d1s4ss3mbl3r-239e49647dcbff55196a86bd59272d1b}
```
