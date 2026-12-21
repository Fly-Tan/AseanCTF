# ASEAN StarQuest CTF — Writeups

Writeups and challenge details for challenges solved during the ASEAN StarQuest CTF.

Structure: one top-level folder per category, and inside it one folder per challenge
containing the challenge description, the provided/recovered challenge files, and a
writeup.

## Categories

- [Cryptography](Cryptography/)
- [Mobile Security](Mobile%20Security/)
- [Networking](Networking/)
- [Reverse Engineering](Reverse%20Engineering/)
- [Steganography](Steganography/)
- [Web Exploitation](Web%20Exploitation/)

## Solved challenges

| Category | Challenge | Points | Flag |
| --- | --- | --- | --- |
| Cryptography | [Echo KEM (428)](Cryptography/Echo%20KEM%20(428)/) | 300 | `AJCCBC{lll_sh0rt_v3ct0r_lwe_brk-5a5c640312c6ee24db460c9dab89f99a}` |
| Cryptography | [SCADA Pulse (429)](Cryptography/SCADA%20Pulse%20(429)/) | 100 | `AJCCBC{lc_prng_st4t3_r3c0v3ry-7d006fe85184fdb00350647e604acd3a}` |
| Cryptography | [Ticket Sentinel (430)](Cryptography/Ticket%20Sentinel%20(430)/) | 200 | `AJCCBC{gcm_f0rb1dd3n_gh4sh_k3y-c0df528bedafd8af5cb5a6e7cb78231b}` |
| Mobile Security | [Shadow Courier (435)](Mobile%20Security/Shadow%20Courier%20(435)/) | 100 | `AJCCBC{d33p_l1nk_dr0pp3r-f7e289bcabf53dbe35d152ada6d386a6}` |
| Networking | [Beacon in the Dark (437)](Networking/Beacon%20in%20the%20Dark%20(437)/) | 100 | `AJCCBC{un3ncrypt3d_s3ns0r_chunk_str34m-69513bd5ab12f45abee69696c162b6e9}` |
| Reverse Engineering | [Bastion Sentinel (440)](Reverse%20Engineering/Bastion%20Sentinel%20(440)/) | 100 | `AJCCBC{b4st10n_st4t3_m4ch1n3-4d0fbd3cb08e31d445f5f3a8fa8ba8fb}` |
| Reverse Engineering | [Hyperion Aegis (441)](Reverse%20Engineering/Hyperion%20Aegis%20(441)/) | 300 | `AJCCBC{hyp3r10n_j1t_c0nstr41nts-cb7ea159e72dfa9a535bd140f02bffe6}` |
| Reverse Engineering | [Spectre Core (442)](Reverse%20Engineering/Spectre%20Core%20(442)/) | 200 | `AJCCBC{sp3ctr3_vm_d1s4ss3mbl3r-239e49647dcbff55196a86bd59272d1b}` |
| Steganography | [Chimera Gate (443)](Steganography/Chimera%20Gate%20(443)/) | 100 | `AJCCBC{p0lygl0t_tr41l3r-331c8cea864a8b3fd46202c4b4137a15}` |
| Steganography | [Covert Pixel Dispatcher (444)](Steganography/Covert%20Pixel%20Dispatcher%20(444)/) | 200 | `AJCCBC{prng_p1x3l_m4tr1x-aa502a8afd103b526bf8d3f8a8a8f663}` |
| Steganography | [Silent Resonance (445)](Steganography/Silent%20Resonance%20(445)/) | 300 | `AJCCBC{ultr4s0n1c_c0v3rt_str34m-7b946b9a3e02bc26d15e3d8e51b28257}` |
| Web Exploitation | [Naval Struts (454)](Web%20Exploitation/Naval%20Struts/) | 200 | `AJCCBC{struts2_s2_016_d3cl4ss1f13d_0gnl_rce_v4ult_X6zk4CUjS9c2kt2q}` |

## Runnable instances

A Docker reproduction is included for the web challenge:

- [Naval Struts instance](Web%20Exploitation/Naval%20Struts/instance/) — real Struts 2.3.15 (S2-016) on Tomcat 8.5/JDK 8, flag at `/app/flag.txt`.

The other 11 solved challenges were fully offline artifacts (crypto, reversing,
steganography, mobile, networking) and shipped downloadable source/packet/image/audio
files. They required no live website or nc service, so no instance recreation was
needed. Their complete provided files are preserved under each challenge's
`provided/` folder.
