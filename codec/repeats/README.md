<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# repeats

Repeats in a piece of data, as the fast compressions have them: a copy of bytes that stand before, which may overlap itself, and the search for one.

`//codec/snappy` and `//codec/lz4_block` are made of these.

- Package: <https://segments.rs/s/repeats>
- Targets: `//codec/repeats:repeats`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add repeats
```

## See also

- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [regex](https://segments.rs/s/regex) — dates, short codes and what a match took
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [changes](https://segments.rs/s/changes) — what was changed in a PDF file since it was signed
- [form](https://segments.rs/s/form) — the pages of a PDF file, and the fields of its form
- [oid](https://segments.rs/s/oid) — object identifier names with their sources
- [quoted_string](https://segments.rs/s/quoted_string) — where a quoted string ends
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
