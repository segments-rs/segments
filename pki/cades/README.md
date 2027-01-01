<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# cades

Signatures of documents by European and Ukrainian rules: CAdES (ETSI EN 319 122-1, and TS 101 733 before it).

They are signed messages (`cms`) whose attributes say which certificate signed, and in which time stamps and evidence are collected, so that they can still be checked when the certificate has long ended. **`is_right` only says that a stamp has this signature's hash.** Whether the stamp itself is good, `tsp` and `certpath` say.

- Package: <https://segments.rs/s/cades>
- Specs: [RFC 4998](https://qed.re/rfc/#4998), [RFC 5652](https://qed.re/rfc/#5652), [RFC 5940](https://qed.re/rfc/#5940), [ETSI EN 319 122-1](https://qed.re/etsi/#en-319-122-1)
- Targets: `//pki/cades:cades`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add cades
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
- [ocsp](https://segments.rs/s/ocsp) — certificate status questions and answers (RFC 6960)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [tsp](https://segments.rs/s/tsp) — time stamps (RFC 3161)
- [sign](https://segments.rs/s/sign) — a signer for documents, .p7s
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
