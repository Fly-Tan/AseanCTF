# ASEAN StarQuest CTF 2026 — Writeups & Challenge Archive

Writeups, challenge descriptions, provided source files, and runnable
reproductions for the ASEAN StarQuest CTF 2026 (AJCCBC, 19 December 2026).

All challenges are kept in the archive. Challenges with a confirmed flag are
marked **Solved**; those without one are kept in place and marked **Unsolved** —
their folders, provided files, and reproduction instances remain intact.

## Structure

- One top-level folder per **category**, containing one folder per challenge.
- Each challenge folder holds:
  - `description.md` — official briefing, ID, category, points, solves, flag.
  - `challenge_file.txt` — provided/recovered artifacts and the flag (if known).
  - `writeup.md` — our solution walkthrough (or an honest "unsolved" note).
  - `provided/` — original downloaded challenge files (verbatim).
  - `community-writeup/` — matched walkthrough + PoC from the public reference
    by Raphael Dale R. Ogbac (b0urbonn).
  - `instance/` — for the web challenges, a runnable Docker reproduction. Each
    `instance/` folder lives **inside its own challenge folder** (e.g.
    `Web Exploitation/Mail Server (447)/instance/`); there is no separate
    top-level instances directory.
- `community-writeups/` — the complete external reference book (full
  `WRITEUP.md`, the 62-page PDF, all PoC scripts, the PoC index, and images),
  credited to b0urbonn.

## Categories

- [Cryptography](Cryptography/)
- [Forensic](Forensic/)
- [Mobile Security](Mobile%20Security/)
- [Networking](Networking/)
- [Reverse Engineering](Reverse%20Engineering/)
- [Steganography](Steganography/)
- [Web Exploitation](Web%20Exploitation/)

## Challenge index (27)

Status **Solved** = confirmed flag; **Unsolved** = kept in the archive but no
flag was recovered from either source.

| ID | Category | Challenge | Points | Status | Flag |
| --- | --- | --- | --- | --- | --- |
| 428 | Cryptography | Echo KEM | 300 | Solved | `AJCCBC{lll_sh0rt_v3ct0r_lwe_brk-5a5c640312c6ee24db460c9dab89f99a}` |
| 429 | Cryptography | SCADA Pulse | 100 | Solved | `AJCCBC{lc_prng_st4t3_r3c0v3ry-7d006fe85184fdb00350647e604acd3a}` |
| 430 | Cryptography | Ticket Sentinel | 200 | Solved | `AJCCBC{gcm_f0rb1dd3n_gh4sh_k3y-c0df528bedafd8af5cb5a6e7cb78231b}` |
| 431 | Forensic | Chronos Anomaly | 200 | Solved | `AJCCBC{mft_t1m3st0mp_4ds_hunt-faed7d39aa0e6c7222ce39fa48ef7f2f}` |
| 432 | Forensic | Hollow Specter | 300 | Unsolved | not recovered (both sources) |
| 433 | Forensic | Sticky Fingers | 100 | Solved | `AJCCBC{usb_sn1ff_sh3llb4g-8e74997a1e763169d9d30fdf08f2f778}` |
| 434 | Mobile Security | Rogue MDM Core | 200 | Solved | `AJCCBC{jn1_sbox_ch3ck5um-7e750c1d7798b48ed0d4499c9467acaf}` |
| 435 | Mobile Security | Shadow Courier | 100 | Solved | `AJCCBC{d33p_l1nk_dr0pp3r-f7e289bcabf53dbe35d152ada6d386a6}` |
| 436 | Mobile Security | Stealth DRM Guard | 300 | Solved | `AJCCBC{fr1da_unh00k_gu4rd-dede786c3f19938f9c9454ad1a8dcba8}` |
| 437 | Networking | Beacon in the Dark | 100 | Solved | `AJCCBC{un3ncrypt3d_s3ns0r_chunk_str34m-69513bd5ab12f45abee69696c162b6e9}` |
| 438 | Networking | Echoes of Exfiltration | 200 | Solved | `AJCCBC{dns_subd0m41n_c0v3rt_3xf1l-f346038e59d23622173734bc6312b5f9}` |
| 439 | Networking | Silent Wire | 300 | Solved | `AJCCBC{grpc_pr0t0buf_http2_d1ss3ct-6d88331d45745e55d439f183cf09bcf7}` |
| 440 | Reverse Engineering | Bastion Sentinel | 100 | Solved | `AJCCBC{b4st10n_st4t3_m4ch1n3-4d0fbd3cb08e31d445f5f3a8fa8ba8fb}` |
| 441 | Reverse Engineering | Hyperion Aegis | 300 | Solved | `AJCCBC{hyp3r10n_j1t_c0nstr41nts-cb7ea159e72dfa9a535bd140f02bffe6}` |
| 442 | Reverse Engineering | Spectre Core | 200 | Solved | `AJCCBC{sp3ctr3_vm_d1s4ss3mbl3r-239e49647dcbff55196a86bd59272d1b}` |
| 443 | Steganography | Chimera Gate | 100 | Solved | `AJCCBC{p0lygl0t_tr41l3r-331c8cea864a8b3fd46202c4b4137a15}` |
| 444 | Steganography | Covert Pixel Dispatcher | 200 | Solved | `AJCCBC{prng_p1x3l_m4tr1x-aa502a8afd103b526bf8d3f8a8a8f663}` |
| 445 | Steganography | Silent Resonance | 300 | Solved | `AJCCBC{ultr4s0n1c_c0v3rt_str34m-7b946b9a3e02bc26d15e3d8e51b28257}` |
| 446 | Web Exploitation | Danny's Secret | 200 | Unsolved | not recovered (unsolved by both sources) |
| 447 | Web Exploitation | Mail Server | 300 | Solved | `AJCCBC{sm4rt3rm41l_4uth_byp4ss_cve_2026_23760_cve_2026_24423_rb4sh_pwn3d_wOul96xSpD4P2FA}` |
| 448 | Web Exploitation | Metabase Analytics Server | 200 | Solved | `AJCCBC{m3t4b4s3_cve_2026_72898_sqli_cve_2026_59827_h2_rce_4tIq6vZKw99rTm6n}` |
| 450 | Web Exploitation | FindMeMore | 100 | Solved | `AJCCBC{php_upload_progress_session_rce_cve_2026_109619_Rn2YBAlU26c09Z33}` |
| 451 | Web Exploitation | None Shall Pass | 200 | Solved | `AJCCBC{apache_mod_proxy_cve_2021_40438_jwt_none_alg_pwn3d_21XSl8GL1ddoBGkR}` |
| 452 | Web Exploitation | Iron Monolith rock band | 200 | Solved | `AJCCBC{d3stroy_3v1l_c0rp_w1th_p4r1ty_zjG0LrJS5Pd32jI8}` |
| 454 | Web Exploitation | Naval Struts | 200 | Solved | `AJCCBC{struts2_s2_016_d3cl4ss1f13d_0gnl_rce_v4ult_X6zk4CUjS9c2kt2q}` |
| 455 | Web Exploitation | NovaCorp Linked Pivot | 200 | Solved | `AJCCBC{n0v4c0rp_p4th_tr4v3rs4l_l1nk3d_mssql_xp_cmdsh3ll_tCGmaZ7LFEezJxsQ}` |
| 456 | Web Exploitation | The Chemistry Teacher | 300 | Solved | `AJCCBC{0s1nt_tr4ck3r_ch3m1st_l0c4t3d_72BqhhrIYFEtxSTl}` |

25 solved + 2 unsolved (432, 446) = 27 challenge folders. Challenge **453 Heap
Express** has no folder: it had no preserved flag or artifacts in either source,
and appears only as a reference POC under `community-writeups/`.

### Notes on provenance

- **431 / 433** — solved and accepted on the platform; the exact submitted
  flag strings were reconstructed from the surviving writeups. The provided
  archives (`chronos_anomaly.zip`, `sticky-fingers.zip`) are included verbatim.
- **450 / 456** — the flag was recovered from the public reference writeup
  (450 was solved first-hand but the exact string was not retained locally;
  456 part 1 was verified first-hand and the full flag confirmed in the public
  reference).
- **432 / 446** — kept in the archive as **Unsolved**: no flag was recovered
  from either source. Their folders, descriptions, provided files, and
  reproduction instances are preserved. 446's `instance/flag.txt` is an
  explicitly-labeled placeholder, not a real flag.

## Runnable instances

> **Important:** the instances below are **source definitions** (a `Dockerfile`,
> `docker-compose.yml`, `app.py`, `flag.txt`, and `README.md`) stored in each
> challenge's `instance/` folder. They are **not currently running** — there
> are no live containers or images on this host. Build and run them yourself
> with the commands in each `instance/README.md`. The original CTF services
> were taken down after the event.

Each reproduction lives inside its own challenge folder:

- [Danny's Secret (446)](Web%20Exploitation/Danny's%20Secret%20(446)/instance/) — portal surface + SSTI decoy (unsolved; placeholder flag).
- [Mail Server (447)](Web%20Exploitation/Mail%20Server%20(447)/instance/) — SmarterMail 9504 force-reset + fake-hub RCE.
- [Metabase Analytics Server (448)](Web%20Exploitation/Metabase%20Analytics%20Server%20(448)/instance/) — SQLi session plant + H2 RCE.
- [FindMeMore (450)](Web%20Exploitation/FindMeMore%20(450)/instance/) — LFI / `session.upload_progress` RCE.
- [None Shall Pass (451)](Web%20Exploitation/None%20Shall%20Pass%20(451)/instance/) — mod_proxy SSRF + `alg:none` JWT.
- [Naval Struts (454)](Web%20Exploitation/Naval%20Struts%20(454)/instance/) — real Struts 2.3.15 S2-016 (pre-existing).

Solved instances ship the verified flag; 446 (unsolved) uses a clearly-labeled
placeholder.

## Credits

- Our solutions/writeups for the solved challenges; working PoCs we
  reconstructed include the 428 lattice solve, 444 stego extraction, 450 LFI
  reproduction, and the web challenge `instance/` reproductions.
- Complete reference writeup, PoCs, and screenshots by **Raphael Dale R. Ogbac
  (b0urbonn)** — see [community-writeups/](community-writeups/). Reproduced with
  attribution as a study/reference archive.
