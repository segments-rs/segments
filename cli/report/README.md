<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# report

What was found about the signatures of a document, for other programs: in JSON, and as the report of ETSI TS 119 102-2 in XML.

- **There is no single "valid".** Integrity, validity and by whose law it counts stand apart, in both. - **Whatever a file says about itself is somebody else's text,** so characters that hide or turn other text around are written as their numbers here too.

- Package: <https://segments.rs/s/report>
- Specs: [RFC 4151](https://qed.re/rfc/#4151)
- Targets: `//cli/report:report`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add report
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
- [ofd](https://segments.rs/s/ofd) — signatures and seals in OFD files (GB/T 33190), China's format for documents
- [qualified](https://segments.rs/s/qualified) — whether a certificate was a qualified one, by a trusted list (TS 119 615)
- [regimes](https://segments.rs/s/regimes) — under which countries' laws a signature counts, and as what
- [revocation](https://segments.rs/s/revocation) — whether a certificate was taken back
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [validate](https://segments.rs/s/validate) — a report for each signature of a document (EN 319 102)
- [xades](https://segments.rs/s/xades) — XAdES signatures in XML, all levels (EN 319 132)
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
