<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# pwfile

`pwfile`: opens and makes files that are encrypted with a password, in the format of `openssl enc -pbkdf2`: the word `Salted__`, 8 bytes of salt, and the text in CBC.

PBKDF2 makes the key and CBC's first block out of the password. It makes files with AES-256 only. It opens those with AES of any strength, and old ones with Triple DES and RC2.

- Package: <https://segments.rs/s/pwfile>
- Targets: `//cli/pwfile:pwfile`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/pwfile).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [des](https://segments.rs/s/des) — Triple DES decryption for old files
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [rc2](https://segments.rs/s/rc2) — RC2 decryption for old files
- [envelope](https://segments.rs/s/envelope) — encrypts files for the owners of certificates, and opens them
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [bazelfile](https://segments.rs/s/bazelfile) — reads and edits Bazel's files for seg
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
