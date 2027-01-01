<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# pades

The signatures and time stamps in a PDF file, as European and Ukrainian rules have them (PAdES, ETSI EN 319 142).

**A signature in a PDF covers the file as it was then.** `Covered` is that part, and every byte of it was signed, but for the one string that is the signature's own value. A signature that leaves out anything else isn't judged at all, and `others` says so.

- Package: <https://segments.rs/s/pades>
- Specs: [ISO 32000-2](https://qed.re/iso/#32000-2), [RFC 3161](https://qed.re/rfc/#3161), [RFC 6960](https://qed.re/rfc/#6960)
- Targets: `//pki/pades:pades`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add pades
```

## See also

- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [changes](https://segments.rs/s/changes) — what was changed in a PDF file since it was signed
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [edit](https://segments.rs/s/edit) — notes, fields, strings and dates for PDF files
- [form](https://segments.rs/s/form) — the pages of a PDF file, and the fields of its form
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [regimes](https://segments.rs/s/regimes) — under which countries' laws a signature counts, and as what
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [tsp](https://segments.rs/s/tsp) — time stamps (RFC 3161)
- [validate](https://segments.rs/s/validate) — a report for each signature of a document (EN 319 102)
