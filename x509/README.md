<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# x509

X.509 certificates (RFC 5280), as far as a TLS client needs them to check a server: the signed part, the signature, issuer and subject, validity, the public key, basicConstraints and subjectAltName.

A certificate with a critical extension this crate doesn't know is refused, as RFC 5280 section 4.2 requires, and so is one with an extension that stands twice, or whose signed part names another signature algorithm than the one outside it. Elements are read by `asn1/der`, in their one DER form only, and every position is proved to be in the certificate, so no input can make the parser index out of bounds or overflow. A chain is good when it leads from the leaf, through certificates the server sent, to a pinned root's key: GTS Root R1 or R2 (RSA), or R3 or R4 (ECDSA P-384).

- Package: <https://segments.rs/s/x509>
- Specs: [RFC 5280](https://qed.re/rfc/#5280), [ITU-T X.690](https://qed.re/itu/#x.690), [RFC 8446](https://qed.re/rfc/#8446)
- Targets: `//x509:x509`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add x509
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [readable](https://segments.rs/s/readable) — readable constants, made when a crate is built
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [p384](https://segments.rs/s/p384) — P-384 ECDSA and ECDH
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [oid](https://segments.rs/s/oid) — object identifier names with their sources
- [revocation](https://segments.rs/s/revocation) — whether a certificate was taken back
