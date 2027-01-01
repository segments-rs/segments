<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# extend

`extend`: adds to a signature what is needed to check it years later, when its certificate has ended: a time stamp over it (B-T), the certificates, lists and answers to judge it by (B-LT), and a time stamp over all of that (B-LTA).

It never uses the network. `--ask-stamp` and `--ask-archive-stamp` write the question for a time stamp authority, and any program can send it. The answer is a file for `--stamp` or `--archive-stamp`.

- Package: <https://segments.rs/s/extend>
- Targets: `//cli/extend:extend`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/extend).

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [formats](https://segments.rs/s/formats) — what kind of signed file this is
- [parts](https://segments.rs/s/parts) — splitting files into their PEM and DER parts
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [pades](https://segments.rs/s/pades) — PAdES signatures in PDF files, all levels (EN 319 142)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [tsp](https://segments.rs/s/tsp) — time stamps (RFC 3161)
- [validate](https://segments.rs/s/validate) — a report for each signature of a document (EN 319 102)
- [xades](https://segments.rs/s/xades) — XAdES signatures in XML, all levels (EN 319 132)
