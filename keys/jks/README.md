<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# jks

Java's own keystores, `.jks`: private keys and certificates in a format that only Java's programs write.

PrivatBank gives its customers' keys in them, and Java itself has written PKCS#12 since version 9. The bank's files differ from Java's in two ways, which are fine here: they call a certificate `X509` instead of `X.509`, and there are zeros after a key. **The format is weak.**

- Package: <https://segments.rs/s/jks>
- Targets: `//keys/jks:jks`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add jks
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [contents](https://segments.rs/s/contents) — what is found in a key file
- [pbes](https://segments.rs/s/pbes) — encryption with a password in key files
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [iit](https://segments.rs/s/iit) — Ukraine's Key-6.dat key files
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [parts](https://segments.rs/s/parts) — splitting files into their PEM and DER parts
- [pkcs12](https://segments.rs/s/pkcs12) — PKCS#12 (PFX) reading and writing
- [tsp](https://segments.rs/s/tsp) — time stamps (RFC 3161)
