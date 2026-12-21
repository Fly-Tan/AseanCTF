# Writeup — Sticky Fingers (433)

**Vulnerability:** Deleting a file does not erase the **ShellBag** entry that
records the folder once having been opened in Explorer. The flag token survived
in that diary even though the document itself was gone.

## 1. The artifact set

The handout contained a registry-hive bundle plus a device log:

- `SYSTEM`, `SOFTWARE` hives
- `NTUSER.DAT`, `UsrClass.dat` (user hives)
- `setupapi.dev.log` (USB device history)

The `setupapi.dev.log` and USB registry keys pointed at removable-media activity.
A reference to `Q3_Executive_Compensation_Plan.docx` in the hives gave us the
thread to pull.

## 2. ShellBag analysis

ShellBags live in `UsrClass.dat` under
`Local Settings\Software\Microsoft\Windows\Shell\Bags` and record folder paths
that a user browsed. Parsing them recovers full paths — including of folders
that no longer exist.

Searching the parsed ShellBag entries for the document reference revealed a
remembered path whose directory name embedded the token. That token is the flag.

## 3. Why it works

The attacker removed the document, but Explorer's MRU/ShellBag bookkeeping kept
a pointer to the folder that held it. ShellBags are written when a folder is
opened and are not cleaned up when the folder is deleted — a classic forensic
artifact for "file was here" even after removal.

## 4. Flag

```
AJCCBC{usb_sn1ff_sh3llb4g-8e74997a1e763169d9d30fdf08f2f778}
```

**Lesson:** deletion removes the file, not the diary entry that recorded
opening it. Check the diary (ShellBags, MRUs, jump lists).
