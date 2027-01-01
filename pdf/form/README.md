<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# form

The pages of a PDF file, and the fields of its form, which are where its signatures are (ISO 32000-2, sections 7.7.3 and 12.7).

Pages and fields hang in trees, and a file may say anything about those. Whatever is in two places of one, or lies too deep, is refused. A field that the same list names again is taken once.

- Package: <https://segments.rs/s/form>
- Specs: [ISO 32000-2](https://qed.re/iso/#32000-2)
- Targets: `//pdf/form:form`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add form
```

## See also

- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [fill](https://segments.rs/s/fill) — fills in the boxes, buttons, text and lists of a PDF form
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [changes](https://segments.rs/s/changes) — what was changed in a PDF file since it was signed
- [edit](https://segments.rs/s/edit) — notes, fields, strings and dates for PDF files
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
- [font](https://segments.rs/s/font) — reads TrueType fonts, and puts their letters into PDF files
