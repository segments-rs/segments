<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# appearance

Draws what a signature shows on a page of a PDF file (ISO 32000-2, sections 12.5.5 and 12.7.5.5): lines of text in a box.

`pades::Draft::shown` calls it for a new signature. **It hides nothing.** The box has a thin frame and no background, so what lies under it can still be read.

- Package: <https://segments.rs/s/appearance>
- Specs: [ISO 32000-2](https://qed.re/iso/#32000-2)
- Targets: `//pdf/appearance:appearance`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add appearance
```

## See also

- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [font](https://segments.rs/s/font) — reads TrueType fonts, and puts their letters into PDF files
- [form](https://segments.rs/s/form) — the pages of a PDF file, and the fields of its form
- [look](https://segments.rs/s/look) — draws text in a box of a PDF page
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [edit](https://segments.rs/s/edit) — notes, fields, strings and dates for PDF files
- [fill](https://segments.rs/s/fill) — fills in the boxes, buttons, text and lists of a PDF form
- [note](https://segments.rs/s/note) — puts a note on a page of a PDF file
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [changes](https://segments.rs/s/changes) — what was changed in a PDF file since it was signed
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
