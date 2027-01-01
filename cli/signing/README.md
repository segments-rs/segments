<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# signing

What `sign` and `tokens` have in common: which certificate signs, what of a document is signed, and the new file.

The two differ only in where the key is. `sign` has it from a file and can open no socket. `tokens` asks a token over a socket.

- Package: <https://segments.rs/s/signing>
- Specs: [RFC 5280](https://qed.re/rfc/#5280)
- Targets: `//cli/signing:signing`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add signing
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [formats](https://segments.rs/s/formats) — what kind of signed file this is
- [parts](https://segments.rs/s/parts) — splitting files into their PEM and DER parts
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [font](https://segments.rs/s/font) — reads TrueType fonts, and puts their letters into PDF files
- [look](https://segments.rs/s/look) — draws text in a box of a PDF page
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [pades](https://segments.rs/s/pades) — PAdES signatures in PDF files, all levels (EN 319 142)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [validate](https://segments.rs/s/validate) — a report for each signature of a document (EN 319 102)
- [xades](https://segments.rs/s/xades) — XAdES signatures in XML, all levels (EN 319 132)
