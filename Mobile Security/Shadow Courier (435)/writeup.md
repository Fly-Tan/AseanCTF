# Writeup — Shadow Courier (435)

**Vulnerability:** An Android dropper embeds a deep link with a hard-coded auth
token and a symmetric key derived from public constants — the encrypted vault is
recoverable entirely offline.

## 1. Static analysis

`androguard` DEX analysis of `DeepLinkDropper.apk` reveals a deep link:

```
cyberauth://stage2/unlock?auth_token=CYBER-MASTER-2026&action=decrypt
```

The token `CYBER-MASTER-2026` and the APK's package context are combined to
derive the AES key:

```
key = SHA256("CYBER-MASTER-2026:AJCCBC_SEC_VAULT_2026")[:16]   # 16 bytes
iv  = first 16 bytes of vault.enc
```

## 2. Decrypt the vault

The APK bundles `vault.enc` (AES-CBC). Decrypting with the derived key/IV:

```python
from Crypto.Cipher import AES
cipher = AES.new(key, AES.MODE_CBC, iv)
data = unpad(cipher.decrypt(ciphertext), 16)
```

The plaintext is a JSON object whose `access_token` field is the flag.

## 3. Flag

```
AJCCBC{d33p_l1nk_dr0pp3r-f7e289bcabf53dbe35d152ada6d386a6}
```
