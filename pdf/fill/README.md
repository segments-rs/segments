<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# fill

Fills in the form of a PDF file.

**The old file stays as it is, byte for byte,** and what is new comes after it. **Boxes to tick and round buttons** have a picture in the file for each of their states, and only have to say which one counts. **Text and lists** are drawn anew by `look`.

- Package: <https://segments.rs/s/fill>
- Specs: [ISO 32000-2](https://qed.re/iso/#32000-2)
- Targets: `//pdf/fill:fill`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add fill
```

## See also

- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [changes](https://segments.rs/s/changes) — what was changed in a PDF file since it was signed
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [edit](https://segments.rs/s/edit) — notes, fields, strings and dates for PDF files
- [font](https://segments.rs/s/font) — reads TrueType fonts, and puts their letters into PDF files
- [form](https://segments.rs/s/form) — the pages of a PDF file, and the fields of its form
- [look](https://segments.rs/s/look) — draws text in a box of a PDF page
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
