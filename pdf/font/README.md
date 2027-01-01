<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# font

Reads a TrueType font, and puts the letters of it that a text needs into a PDF file (ISO 32000-2, sections 9.7 and 9.9).

**Only the outlines that are used go along,** with the parts that they are made of. What is drawn doesn't depend on which other letters are in there. The names in the font go along as a whole, since they say whose it is and under which license.

- Package: <https://segments.rs/s/font>
- Specs: [ISO 32000-2](https://qed.re/iso/#32000-2)
- Targets: `//pdf/font:font`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add font
```

## See also

- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [edit](https://segments.rs/s/edit) — notes, fields, strings and dates for PDF files
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
- [fill](https://segments.rs/s/fill) — fills in the boxes, buttons, text and lists of a PDF form
- [look](https://segments.rs/s/look) — draws text in a box of a PDF page
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [changes](https://segments.rs/s/changes) — what was changed in a PDF file since it was signed
