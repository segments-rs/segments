<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# pkcs12

PKCS#12 files (RFC 7292), which are also called PFX and end in `.p12` or `.pfx`: private keys and their certificates, under one password.

`read` takes files with a MAC of the older kind, over SHA-1, SHA-2, SHA-3, GOST 34.311 or Kupyna-256, and with PBMAC1 (RFC 9579); the crate `pbes` lists the ways of encryption. Files in BER are fine too: Windows and Java write them. **A file without a MAC is refused,** since nobody could tell whether its key was exchanged.

- Package: <https://segments.rs/s/pkcs12>
- Specs: [RFC 7292](https://qed.re/rfc/#7292), [RFC 9579](https://qed.re/rfc/#9579)
- Targets: `//keys/pkcs12:pkcs12`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add pkcs12
```

## See also

- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [contents](https://segments.rs/s/contents) — what is found in a key file
- [pbes](https://segments.rs/s/pbes) — encryption with a password in key files
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [keyinfo](https://segments.rs/s/keyinfo) — a viewer for key files
