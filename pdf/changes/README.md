<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# changes

What was changed in a PDF file since it was signed.

A signature covers the file as it was then. Whoever adds to the end of the file later can change anything that a reader sees, and the signature still fits. So the question is what the later parts do.

- Package: <https://segments.rs/s/changes>
- Specs: [RFC 3161](https://qed.re/rfc/#3161), [ISO 32000-2](https://qed.re/iso/#32000-2)
- Targets: `//pdf/changes:changes`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add changes
```

## See also

- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [form](https://segments.rs/s/form) — the pages of a PDF file, and the fields of its form
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
- [edit](https://segments.rs/s/edit) — notes, fields, strings and dates for PDF files
- [fill](https://segments.rs/s/fill) — fills in the boxes, buttons, text and lists of a PDF form
- [font](https://segments.rs/s/font) — reads TrueType fonts, and puts their letters into PDF files
