# ASEAN StarQuest CTF 2026 — Writeups & Challenge Archive

Writeups, challenge descriptions, provided source files, and runnable reproductions
for the ASEAN StarQuest CTF 2026 (AJCCBC, 19 December 2026).

## Structure

- One top-level folder per **category**, containing one folder per challenge.
- Each challenge folder holds:
  - `description.md` — the official briefing, ID, category, points, solves, flag.
  - `challenge_file.txt` — the provided/recovered artifacts and authoritative flag.
  - `provided/` — the original downloaded challenge files (verbatim).
  - `community-writeup/` — the matched walkthrough + PoC script from the public
    writeup by Raphael Dale R. Ogbac (b0urbonn).
  - `writeup.md` — our own writeup (present for **all 23 challenge folders**; the
    unsolved/no-data cases are documented honestly rather than invented).
  - `solve.py` — our own working PoC where the reference had none (444 stego
    extraction, 450 LFI reproduction) or at the challenge root.
  - `instance/` — for the 5 live web challenges, a runnable Docker reproduction.
- `community-writeups/` — the complete external reference book (full `WRITEUP.md`,
  the 62-page PDF, all PoC scripts, the PoC index, and images), credited to b0urbonn.
- `Web Exploitation/Naval Struts/instance/` — pre-existing real Struts 2 S2-016 instance.

## Categories

- [Cryptography](Cryptography/)
- [Forensic](Forensic/)
- [Mobile Security](Mobile%20Security/)
- [Networking](Networking/)
- [Reverse Engineering](Reverse%20Engineering/)
- [Steganography](Steganography/)
- [Web Exploitation](Web%20Exploitation/)

## Challenge index

| ID | Category | Challenge | Points | Flag |
| --- | --- | --- | --- | --- |
| 428 | Cryptography | Echo KEM | 300 | `AJCCBC{lll_sh0rt_v3ct0r_lwe_brk-5a5c640312c6ee24db460c9dab89f99a}` |
| 429 | Cryptography | SCADA Pulse | 100 | `AJCCBC{lc_prng_st4t3_r3c0v3ry-7d006fe85184fdb00350647e604acd3a}` |
| 430 | Cryptography | Ticket Sentinel | 200 | `AJCCBC{gcm_f0rb1dd3n_gh4sh_k3y-c0df528bedafd8af5cb5a6e7cb78231b}` |
| 431 | Forensic | Chronos Anomaly | 200 | `AJCCBC{mft_t1m3st0mp_4ds_hunt-faed7d39aa0e6c7222ce39fa48ef7f2f}` |
| 432 | Forensic | Hollow Specter | 300 | not recovered (both sources) |
| 433 | Forensic | Sticky Fingers | 100 | `AJCCBC{usb_sn1ff_sh3llb4g-8e74997a1e763169d9d30fdf08f2f778}` |
| 434 | Mobile Security | Rogue MDM Core | 200 | `AJCCBC{jn1_sbox_ch3ck5um-7e750c1d7798b48ed0d4499c9467acaf}` |
| 435 | Mobile Security | Shadow Courier | 100 | `AJCCBC{d33p_l1nk_dr0pp3r-f7e289bcabf53dbe35d152ada6d386a6}` |
| 436 | Mobile Security | Stealth DRM Guard | 300 | `AJCCBC{fr1da_unh00k_gu4rd-dede786c3f19938f9c9454ad1a8dcba8}` |
| 437 | Networking | Beacon in the Dark | 100 | `AJCCBC{un3ncrypt3d_s3ns0r_chunk_str34m-69513bd5ab12f45abee69696c162b6e9}` |
| 438 | Networking | Echoes of Exfiltration | 200 | `AJCCBC{dns_subd0m41n_c0v3rt_3xf1l-f346038e59d23622173734bc6312b5f9}` |
| 439 | Networking | Silent Wire | 300 | `AJCCBC{grpc_pr0t0buf_http2_d1ss3ct-6d88331d45745e55d439f183cf09bcf7}` |
| 440 | Reverse Engineering | Bastion Sentinel | 100 | `AJCCBC{b4st10n_st4t3_m4ch1n3-4d0fbd3cb08e31d445f5f3a8fa8ba8fb}` |
| 441 | Reverse Engineering | Hyperion Aegis | 300 | `AJCCBC{hyp3r10n_j1t_c0nstr41nts-cb7ea159e72dfa9a535bd140f02bffe6}` |
| 442 | Reverse Engineering | Spectre Core | 200 | `AJCCBC{sp3ctr3_vm_d1s4ss3mbl3r-239e49647dcbff55196a86bd59272d1b}` |
| 443 | Steganography | Chimera Gate | 100 | `AJCCBC{p0lygl0t_tr41l3r-331c8cea864a8b3fd46202c4b4137a15}` |
| 444 | Steganography | Covert Pixel Dispatcher | 200 | `AJCCBC{prng_p1x3l_m4tr1x-aa502a8afd103b526bf8d3f8a8a8f663}` |
| 445 | Steganography | Silent Resonance | 300 | `AJCCBC{ultr4s0n1c_c0v3rt_str34m-7b946b9a3e02bc26d15e3d8e51b28257}` |
| 446 | Web Exploitation | Danny's Secret | 200 | not recovered (unsolved by both sources) |
| 447 | Web Exploitation | Mail Server | 300 | `AJCCBC{sm4rt3rm41l_4uth_byp4ss_cve_2026_23760_cve_2026_24423_rb4sh_pwn3d_wOul96xSpD4P2FA}` |
| 448 | Web Exploitation | Metabase Analytics Server | 200 | `AJCCBC{m3t4b4s3_cve_2026_72898_sqli_cve_2026_59827_h2_rce_4tIq6vZKw99rTm6n}` |
| 450 | Web Exploitation | FindMeMore | 100 | not preserved (flag not recorded in either source) |
| 451 | Web Exploitation | None Shall Pass | 200 | `AJCCBC{apache_mod_proxy_cve_2021_40438_jwt_none_alg_pwn3d_21XSl8GL1ddoBGkR}` |
| 454 | Web Exploitation | Naval Struts | 200 | `AJCCBC{struts2_s2_016_d3cl4ss1f13d_0gnl_rce_v4ult_X6zk4CUjS9c2kt2q}` |

## Runnable instances

The live web services were taken down after the event. Faithful behavioral
reproductions were rebuilt from the saved HTTP snapshots and the documented
vulnerabilities, and are included under each web challenge's `instance/`:

- [Danny's Secret (446)](Web%20Exploitation/Danny's%20Secret%20(446)/instance/) — portal surface + SSTI decoy (flag placeholder).
- [Mail Server (447)](Web%20Exploitation/Mail%20Server%20(447)/instance/) — SmarterMail 9504 force-reset + fake-hub RCE.
- [Metabase Analytics Server (448)](Web%20Exploitation/Metabase%20Analytics%20Server%20(448)/instance/) — SQLi session plant + H2 RCE.
- [FindMeMore (450)](Web%20Exploitation/FindMeMore%20(450)/instance/) — `download.php` LFI (flag placeholder).
- [None Shall Pass (451)](Web%20Exploitation/None%20Shall%20Pass%20(451)/instance/) — mod_proxy SSRF + `alg:none` JWT.
- [Naval Struts (454)](Web%20Exploitation/Naval%20Struts/instance/) — real Struts 2.3.15 S2-016 (pre-existing).

Each instance ships a `Dockerfile`, `docker-compose.yml`, `app.py`, `flag.txt`, and a
`README.md` with build/run and verification commands. Reproductions use the real
flag where one was recovered; 446 and 450 use clearly-labeled placeholders because
no flag was preserved in either source.

## Credits

- Our own solutions/writeups for all 23 challenge folders. The 11 flags solved
  during the automated run have full first-hand solutions; the remaining folders
  have writeups reconstructed from the provided artifacts and the public reference,
  with unsolved/no-data cases (432, 446, 450) explicitly labeled rather than invented.
  Working PoCs we reconstructed: 444 (stego extraction) and 450 (LFI reproduction).
- Complete reference writeup, PoCs, and screenshots by **Raphael Dale R. Ogbac
  (b0urbonn)** — see [community-writeups/](community-writeups/). Reproduced here with
  attribution as a study/reference archive.

## Additional solved challenges (added 2026-12-19)

Three more challenges were solved with confirmed flags but had no folder in the
Web Exploitation category. They have been added with the same per-challenge
structure (`description.md`, `challenge_file.txt`, `writeup.md`, and a matched
`community-writeup/` with the reference walkthrough + PoC):

| Challenge | Category | Flag |
| --- | --- | --- |
| Iron Monolith (452) | Web Exploitation | `AJCCBC{d3stroy_3v1l_c0rp_w1th_p4r1ty_zjG0LrJS5Pd32jI8}` |
| NovaCorp Linked Pivot | Web Exploitation | `AJCCBC{n0v4c0rp_p4th_tr4v3rs4l_l1nk3d_mssql_xp_cmdsh3ll_tCGmaZ7LFEezJxsQ}` |
| The Chemistry Teacher | OSINT / Web Exploitation | `AJCCBC{0s1nt_tr4ck3r_ch3m1st_l0c4t3d_72BqhhrIYFEtxSTl}` |

These are additions only — no existing content was removed or modified. Web
Exploitation is now the full 9/10 set (Danny's Secret 446 remains unsolved);
`Heap Express (453)` had no preserved flag or artifacts and was not added.
