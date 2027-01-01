<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# append

Adds objects to a PDF file (ISO 32000-2, section 7.5.6).

**What is in the file already stays as it is, byte for byte,** so the signatures over it still hold. The new table is of the same kind as the file's newest one, since a file may not go from a stream back to a table in text. `Addition::first` begins a new file in the same way, with nothing before it, and `whole` ends that.

- Package: <https://segments.rs/s/append>
- Specs: [ISO 32000-2](https://qed.re/iso/#32000-2)
- Targets: `//pdf/append:append`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add append
```

## See also

- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [edit](https://segments.rs/s/edit) — notes, fields, strings and dates for PDF files
- [note](https://segments.rs/s/note) — puts a note on a page of a PDF file
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [changes](https://segments.rs/s/changes) — what was changed in a PDF file since it was signed
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
- [decimal](https://segments.rs/s/decimal) — fractions as decimal text, like C's printf, without floats
- [fill](https://segments.rs/s/fill) — fills in the boxes, buttons, text and lists of a PDF form
- [font](https://segments.rs/s/font) — reads TrueType fonts, and puts their letters into PDF files
