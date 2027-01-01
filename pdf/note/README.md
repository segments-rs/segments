<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# note

Adds a note to a page of a PDF file: a small icon that says something when it is opened, text in a box, or a marked area.

**The old file stays as it is, byte for byte,** and the note comes after it. **Places are counted as people see the page,** from its lower left corner, also if the file turns or crops it. All lengths are in thousandths of a point, of which 72,000 make an inch.

- Package: <https://segments.rs/s/note>
- Targets: `//pdf/note:note`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add note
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
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
