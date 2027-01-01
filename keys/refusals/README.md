<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# refusals

Why a key file, a certificate, or a part of one, is refused.

Every crate that reads them gives one of these reasons, so that a program can say what is wrong, and what to do about it. The two steps that all of them take through DER are here too.

- Package: <https://segments.rs/s/refusals>
- Targets: `//keys/refusals:refusals`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add refusals
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [envelope](https://segments.rs/s/envelope) — encrypts files for the owners of certificates, and opens them
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [pkcs12](https://segments.rs/s/pkcs12) — PKCS#12 (PFX) reading and writing
- [cmp](https://segments.rs/s/cmp) — asking a Ukrainian provider for a key's certificate
- [contents](https://segments.rs/s/contents) — what is found in a key file
- [iit](https://segments.rs/s/iit) — Ukraine's Key-6.dat key files
- [keyinfo](https://segments.rs/s/keyinfo) — a viewer for key files
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [sign](https://segments.rs/s/sign) — a signer for documents, .p7s
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
