# Hyperion Aegis - Target Handout

## Incident Background
During containment of a targeted breach against an industrial infrastructure energy grid,
incident responders isolated an uncataloged ELF binary (`hyperion_sentinel`).
Endpoint logs indicate the binary functions as a specialized staging agent designed to
execute stage-2 payloads only when supplied with a cryptographically valid operator token.

Static triage reveals minimal readable strings and an in-memory execution harness.
Reconstruct the validation logic, solve the underlying mathematical constraints,
and recover the activation token to decrypt the secured payload.

## Handout Files
- `hyperion_sentinel`: Stripped 64-bit Linux ELF binary.
- `hashes.sha256`: Cryptographic SHA-256 verification hash.
