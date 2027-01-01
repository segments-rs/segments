<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# contents

What a key file holds, whatever its format: private keys and certificates.

The crates that read files fill `Contents`, and the ones that write them take it.

- Package: <https://segments.rs/s/contents>
- Targets: `//keys/contents:contents`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add contents
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [envelope](https://segments.rs/s/envelope) — encrypts files for the owners of certificates, and opens them
- [iit](https://segments.rs/s/iit) — Ukraine's Key-6.dat key files
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [keyinfo](https://segments.rs/s/keyinfo) — a viewer for key files
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [parts](https://segments.rs/s/parts) — splitting files into their PEM and DER parts
- [pbes](https://segments.rs/s/pbes) — encryption with a password in key files
- [pkcs12](https://segments.rs/s/pkcs12) — PKCS#12 (PFX) reading and writing
