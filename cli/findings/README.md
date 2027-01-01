<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# findings

Everything that there is to say about the signatures in a file: who signed it, when, whether that holds, and by whose law.

`verify` writes this to a terminal, and a service can send it to whoever uploaded the file. - **It takes every way to write a signature** that `formats` knows: signed messages (`.p7s`, `.p7m`), PDF, XML, JSON, containers (`.asice`) and China's OFD. - **It does no IO.**

- Package: <https://segments.rs/s/findings>
- Specs: [ETSI EN 319 162-1](https://qed.re/etsi/#en-319-162-1)
- Targets: `//cli/findings:findings`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add findings
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [formats](https://segments.rs/s/formats) — what kind of signed file this is
- [parts](https://segments.rs/s/parts) — splitting files into their PEM and DER parts
- [report](https://segments.rs/s/report) — reports about signatures, as JSON and as ETSI's XML (TS 119 102-2)
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [ofd](https://segments.rs/s/ofd) — signatures and seals in OFD files (GB/T 33190), China's format for documents
- [pades](https://segments.rs/s/pades) — PAdES signatures in PDF files, all levels (EN 319 142)
- [qualified](https://segments.rs/s/qualified) — whether a certificate was a qualified one, by a trusted list (TS 119 615)
- [regimes](https://segments.rs/s/regimes) — under which countries' laws a signature counts, and as what
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [tsl](https://segments.rs/s/tsl) — trusted lists of the EU and other countries (TS 119 612)
- [tsp](https://segments.rs/s/tsp) — time stamps (RFC 3161)
- [validate](https://segments.rs/s/validate) — a report for each signature of a document (EN 319 102)
- [xades](https://segments.rs/s/xades) — XAdES signatures in XML, all levels (EN 319 132)
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [lists](https://segments.rs/s/lists) — which official lists of authorities to believe, and the newest of each
