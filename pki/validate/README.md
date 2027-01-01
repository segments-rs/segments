<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# validate

One report for each signature of a document: whether the document was changed since, who signed it, when that was and how it is known, and whether the signer's certificate is good.

The rules are those of ETSI EN 319 102-1. **There is no single "valid".** A program has to say what it needs, and `all_passed` is false for a message that nobody signed.

- Package: <https://segments.rs/s/validate>
- Specs: [RFC 5280](https://qed.re/rfc/#5280)
- Targets: `//pki/validate:validate`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add validate
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [ocsp](https://segments.rs/s/ocsp) — certificate status questions and answers (RFC 6960)
- [ofd](https://segments.rs/s/ofd) — signatures and seals in OFD files (GB/T 33190), China's format for documents
- [revocation](https://segments.rs/s/revocation) — whether a certificate was taken back
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [tsp](https://segments.rs/s/tsp) — time stamps (RFC 3161)
- [xades](https://segments.rs/s/xades) — XAdES signatures in XML, all levels (EN 319 132)
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
