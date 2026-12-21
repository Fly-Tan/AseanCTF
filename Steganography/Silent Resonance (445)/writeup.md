# Writeup — Silent Resonance (445)

**Vulnerability:** An air-gap exfiltration transmitter encodes data as 2-FSK in
the near-ultrasonic band (18.5–20.5 kHz), described in `sensor_telemetry.log`.

## 1. Signal description

The log specifies: 48 kHz / 16-bit mono, two discrete carriers around 19–20 kHz,
with rapid transitions — classic binary frequency-shift keying.

## 2. Demodulate

Reading the WAV with `wave`/`numpy`, band-pass filtering 18.5–20.5 kHz, and
measuring instantaneous frequency in short windows reveals:

```
mark  tone = 20000 Hz
space tone = 19000 Hz
symbol duration = 20 ms = 960 samples   -> 50 baud
```

The narrow-band burst runs from +2.000s to +24.080s. Thresholding the per-symbol
frequency yields a bitstream; grouping into bytes gives an ASCII `SEC_ALERT`
payload containing the verification token.

## 3. Flag

```
AJCCBC{ultr4s0n1c_c0v3rt_str34m-7b946b9a3e02bc26d15e3d8e51b28257}
```
