<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# edit

Changes to a PDF file, in the terms of the format: a longer list, another entry in the file's own dictionary, a new field, and the strings and dates that go in there.

`append` puts them at the end of the file, so what is there already stays as it is. **What a person types can't become a part of the file's own language.** `put_text` writes hexadecimal digits between `<` and `>` and nothing else, whatever the text is.

- Package: <https://segments.rs/s/edit>
- Specs: [ISO 32000-2](https://qed.re/iso/#32000-2)
- Targets: `//pdf/edit:edit`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add edit
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [form](https://segments.rs/s/form) — the pages of a PDF file, and the fields of its form
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [note](https://segments.rs/s/note) — puts a note on a page of a PDF file
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
