<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ber

ASN.1's Basic Encoding Rules (ITU-T X.690), in which many signature files are written: reads one element in any of BER's forms and writes it as DER.

- Lengths come out in DER's one form, whether they were too long or indefinite. - Strings sent in parts are joined. - A BOOLEAN that is true is FF, and the unused bits of a BIT STRING are 0.

- Package: <https://segments.rs/s/ber>
- Specs: [ITU-T X.690](https://qed.re/itu/#x.690)
- Targets: `//asn1/ber:ber`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ber
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [dump](https://segments.rs/s/dump) — ASN.1 as readable text
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
