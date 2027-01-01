<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# cmp

Asking a Ukrainian provider for the certificate of a key.

Many of Ukraine's key files hold only keys, and the provider's server finds the certificates by the keys' identifiers. The servers call this CMP, but it isn't RFC 4210's. It is IIT's own: a record of 120 bytes in a CMS message, and an answer of the same kind.

- Package: <https://segments.rs/s/cmp>
- Specs: [RFC 4210](https://qed.re/rfc/#4210)
- Targets: `//pki/cmp:cmp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add cmp
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [iit](https://segments.rs/s/iit) — Ukraine's Key-6.dat key files
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [envelope](https://segments.rs/s/envelope) — encrypts files for the owners of certificates, and opens them
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [ocsp](https://segments.rs/s/ocsp) — certificate status questions and answers (RFC 6960)
- [pkcs12](https://segments.rs/s/pkcs12) — PKCS#12 (PFX) reading and writing
- [providers](https://segments.rs/s/providers) — addresses of Ukraine's signature providers
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
