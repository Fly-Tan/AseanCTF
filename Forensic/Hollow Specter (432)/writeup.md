# Writeup — Hollow Specter (432)

**Status: NO DATA.** Challenge 432 could not be worked because neither the
local archive nor the public writeup retained any usable material for it.

## 1. Official briefing

> Perimeter intrusion sensors detected anomalous outbound network activity from
> a core production application server, and first responders acquired a
> volatile memory capture of the running host for emergency triage. Investigate
> the provided memory acquisition to determine what transpired on the system and
> recover the incident containment token.

- Category: [ASEAN] Forensic
- Points: 300
- Solves: **0**
- Flag: **UNKNOWN**

This was a memory-forensics task (a volatile memory capture), and it recorded
zero solves at the event.

## 2. Why there is no solution

- The challenge detail API listed no downloadable files, so no attachment was
  retained locally.
- The public reference writeup (b0urbonn) does not contain a chapter for this
  challenge — it was not solved there either.

With zero solves and no artifacts in either source, there is no evidence from
which to reconstruct a legitimate solve. Inventing a path or a flag would be
dishonest and misleading.

## 3. What a solve would have required (methodology only)

For a task of this type, the standard workflow would be:

1. Identify the capture format and profile the memory image (e.g. Volatility —
   `imageinfo`, OS/profile detection).
2. Inspect processes, network connections, and injected code
   (`pslist`, `netscan`, `malfind`).
3. Look for the "incident containment token" in process command lines, injected
   regions, or carved artifacts.

This is general methodology, not a claim about this challenge's actual flag.

## 4. Flag

Not recovered (no solves; no preserved artifacts or writeup).
