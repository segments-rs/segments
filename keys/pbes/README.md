<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# pbes

What a password does in key files: it encrypts keys, and it makes a MAC that shows whether a file was changed.

A file names the way with an AlgorithmIdentifier, which `read` takes apart.

- Package: <https://segments.rs/s/pbes>
- Specs: [RFC 7292](https://qed.re/rfc/#7292), [RFC 8018](https://qed.re/rfc/#8018), [RFC 9579](https://qed.re/rfc/#9579)
- Targets: `//keys/pbes:pbes`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add pbes
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [ciphers](https://segments.rs/s/ciphers) — block ciphers by their names, in the usual modes
- [des](https://segments.rs/s/des) — Triple DES decryption for old files
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [kalyna](https://segments.rs/s/kalyna) — the Kalyna cipher (DSTU 7624:2014)
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [padding](https://segments.rs/s/padding) — PKCS#7 padding for block ciphers
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [rc2](https://segments.rs/s/rc2) — RC2 decryption for old files
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
