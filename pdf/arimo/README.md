<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# arimo

The font Arimo, for programs that have to draw text in Latin, Greek and Cyrillic letters without looking for a font.

`font::Font` reads it. It is Arimo 1.23, in its regular style, with 1,353 of its letters: Latin and its accents, Greek with single accents, Cyrillic up to U+0513, punctuation, signs of currencies and some of mathematics. Its letters are as wide as those of Helvetica and Arial.

- Package: <https://segments.rs/s/arimo>
- Targets: `//pdf/arimo:arimo`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add arimo
```

## See also

- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
- [font](https://segments.rs/s/font) — reads TrueType fonts, and puts their letters into PDF files
- [look](https://segments.rs/s/look) — draws text in a box of a PDF page
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [regex](https://segments.rs/s/regex) — dates, short codes and what a match took
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [changes](https://segments.rs/s/changes) — what was changed in a PDF file since it was signed
- [decimal](https://segments.rs/s/decimal) — fractions as decimal text, like C's printf, without floats
- [dictionary_trainer](https://segments.rs/s/dictionary_trainer) — dictionaries for Zstandard and Brotli, learned from samples
