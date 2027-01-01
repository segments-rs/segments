<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# look

Turns text into the commands that draw it in a box of a PDF page: how large, where each line begins and where it breaks.

**Latin letters,** those of Windows-1252, are drawn in Helvetica. Every program that shows PDF files has that font or one of the same widths, so nothing has to go along in the file. `encode` spells them with one byte each, for `line`, `lines`, `cells` and `choices`.

- Package: <https://segments.rs/s/look>
- Specs: [ISO 32000-2](https://qed.re/iso/#32000-2)
- Targets: `//pdf/look:look`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add look
```

## See also

- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [edit](https://segments.rs/s/edit) — notes, fields, strings and dates for PDF files
- [font](https://segments.rs/s/font) — reads TrueType fonts, and puts their letters into PDF files
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
- [fill](https://segments.rs/s/fill) — fills in the boxes, buttons, text and lists of a PDF form
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [changes](https://segments.rs/s/changes) — what was changed in a PDF file since it was signed
- [dump](https://segments.rs/s/dump) — ASN.1 as readable text
