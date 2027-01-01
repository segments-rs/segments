<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# keyinfo

`keyinfo`: says what is in a key file, whatever its kind: PKCS#12 (`.p12`, `.pfx`), IIT's `Key-6.dat`, Java's `.jks`, or keys and certificates in PEM or DER.

With `--convert` it writes the same keys and certificates as a PKCS#12 file. **It never shows a secret:** no private key, no password, and nothing that is made from them but the public key's hash. Without a password it says what kind of file it is and how that is protected.

- Package: <https://segments.rs/s/keyinfo>
- Targets: `//cli/keyinfo:keyinfo`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/keyinfo).

## See also

- [oid](https://segments.rs/s/oid) — object identifier names with their sources
- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [pbes](https://segments.rs/s/pbes) — encryption with a password in key files
- [pkcs12](https://segments.rs/s/pkcs12) — PKCS#12 (PFX) reading and writing
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [contents](https://segments.rs/s/contents) — what is found in a key file
- [envelope](https://segments.rs/s/envelope) — encrypts files for the owners of certificates, and opens them
- [iit](https://segments.rs/s/iit) — Ukraine's Key-6.dat key files
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
