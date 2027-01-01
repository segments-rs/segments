<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# revocation

Whether a certificate was taken back, from the revocation lists and OCSP answers that a program has (RFC 5280 section 6.3, RFC 6960).

It never fetches any: `certificate::points` has the addresses, and `ocsp::request` the question. **There are three answers, not two.** `Unknown` means that nothing at hand says anything, and why: the list is too old, or its signature is wrong, or it is about other certificates.

- Package: <https://segments.rs/s/revocation>
- Specs: [RFC 3161](https://qed.re/rfc/#3161), [RFC 5280](https://qed.re/rfc/#5280), [RFC 6960](https://qed.re/rfc/#6960), [RFC 9608](https://qed.re/rfc/#9608)
- Targets: `//pki/revocation:revocation`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add revocation
```

## See also

- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
- [ocsp](https://segments.rs/s/ocsp) — certificate status questions and answers (RFC 6960)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [trustlists](https://segments.rs/s/trustlists) — checks countries' official lists and keeps the newest good ones
- [x509](https://segments.rs/s/x509) — X.509 certificate checking (RFC 5280)
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
