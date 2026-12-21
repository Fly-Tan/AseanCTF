# ASEAN StarQuest CTF 2026 — Solved Writeups & Challenge Archive

Writeups, challenge descriptions, and provided files for the challenges we
solved at the **AJCCBC ASEAN StarQuest CTF 2026** (19 December 2026). Only
challenges with a confirmed flag are included here (25 solved).

## Structure

One top-level folder per **category**, with one folder per solved challenge:

```
<Category>/
└── <Challenge Name (ID)>/
    ├── description.md      # official briefing, ID, category, points, flag
    ├── challenge_file.txt  # provided / recovered artifacts and the flag
    ├── writeup.md          # our solution walkthrough
    ├── provided/           # the original provided challenge files, verbatim
    ├── community-writeup/  # matched walkthrough + PoC from the public reference
    └── instance/           # (web challenges) runnable Docker reproduction
```

## Categories

- [Cryptography](Cryptography/)
- [Forensic](Forensic/)
- [Mobile Security](Mobile%20Security/)
- [Networking](Networking/)
- [Reverse Engineering](Reverse%20Engineering/)
- [Steganography](Steganography/)
- [Web Exploitation](Web%20Exploitation/)

## Solved challenges (25)

| ID | Category | Challenge | Points | Flag |
| --- | --- | --- | --- | --- |
| 428 | Cryptography | Echo KEM | 300 | `AJCCBC{lll_sh0rt_v3ct0r_lwe_brk-5a5c640312c6ee24db460c9dab89f99a}` |
| 429 | Cryptography | SCADA Pulse | 100 | `AJCCBC{lc_prng_st4t3_r3c0v3ry-7d006fe85184fdb00350647e604acd3a}` |
| 430 | Cryptography | Ticket Sentinel | 200 | `AJCCBC{gcm_f0rb1dd3n_gh4sh_k3y-c0df528bedafd8af5cb5a6e7cb78231b}` |
| 431 | Forensic | Chronos Anomaly | 200 | `AJCCBC{mft_t1m3st0mp_4ds_hunt-faed7d39aa0e6c7222ce39fa48ef7f2f}` |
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
| 447 | Web Exploitation | Mail Server | 300 | `AJCCBC{sm4rt3rm41l_4uth_byp4ss_cve_2026_23760_cve_2026_24423_rb4sh_pwn3d_wOul96xSpD4P2FA}` |
| 448 | Web Exploitation | Metabase Analytics Server | 200 | `AJCCBC{m3t4b4s3_cve_2026_72898_sqli_cve_2026_59827_h2_rce_4tIq6vZKw99rTm6n}` |
| 450 | Web Exploitation | FindMeMore | 100 | `AJCCBC{php_upload_progress_session_rce_cve_2026_109619_Rn2YBAlU26c09Z33}` |
| 451 | Web Exploitation | None Shall Pass | 200 | `AJCCBC{apache_mod_proxy_cve_2021_40438_jwt_none_alg_pwn3d_21XSl8GL1ddoBGkR}` |
| 452 | Web Exploitation | Iron Monolith rock band | 200 | `AJCCBC{d3stroy_3v1l_c0rp_w1th_p4r1ty_zjG0LrJS5Pd32jI8}` |
| 454 | Web Exploitation | Naval Struts | 200 | `AJCCBC{struts2_s2_016_d3cl4ss1f13d_0gnl_rce_v4ult_X6zk4CUjS9c2kt2q}` |
| 455 | Web Exploitation | NovaCorp Linked Pivot | 200 | `AJCCBC{n0v4c0rp_p4th_tr4v3rs4l_l1nk3d_mssql_xp_cmdsh3ll_tCGmaZ7LFEezJxsQ}` |
| 456 | Web Exploitation | The Chemistry Teacher | 300 | `AJCCBC{0s1nt_tr4ck3r_ch3m1st_l0c4t3d_72BqhhrIYFEtxSTl}` |

### Notes on provenance

- **431 / 433** — solved and accepted on the platform; the exact submitted
  flag strings were reconstructed from the surviving writeups. The provided
  archives (`chronos_anomaly.zip`, `sticky-fingers.zip`) are included verbatim.
- **450 / 456** — the flag was recovered from the public reference writeup
  (450 was solved first-hand but the exact string was not retained locally;
  456 part 1 was verified first-hand and the full flag confirmed in the public
  reference).
- Challenges without a confirmed flag (432 Hollow Specter, 446 Danny's Secret,
  453 Heap Express) are intentionally not included.

## Runnable instances

The live web services were taken down after the event. Behavioral
reproductions are included under each web challenge's `instance/`:

- [Mail Server (447)](Web%20Exploitation/Mail%20Server%20(447)/instance/)
- [Metabase Analytics Server (448)](Web%20Exploitation/Metabase%20Analytics%20Server%20(448)/instance/)
- [FindMeMore (450)](Web%20Exploitation/FindMeMore%20(450)/instance/)
- [None Shall Pass (451)](Web%20Exploitation/None%20Shall%20Pass%20(451)/instance/)
- [Naval Struts (454)](Web%20Exploitation/Naval%20Struts%20(454)/instance/)

Each ships a `Dockerfile`, `docker-compose.yml`, `app.py`, and `flag.txt` with
the verified flag.

## Credits

- Our solutions/writeups for the 25 challenges above; working PoCs we
  reconstructed include the 428 lattice solve, 444 stego extraction, 450 LFI
  reproduction, and the web challenge `instance/` reproductions.
- Complete reference writeup, PoCs, and screenshots by **Raphael Dale R. Ogbac
  (b0urbonn)** — see [community-writeups/](community-writeups/). Reproduced with
  attribution as a study/reference archive.
