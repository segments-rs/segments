<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# byte_search

Finds bytes in bytes, like `find` of a `str`: the first place where a needle stands in a text, or None if it stands nowhere.

The contract says exactly that, so None can be trusted as much as a place. The bytes don't have to be UTF-8. An empty needle stands everywhere, so it is found at 0, also in an empty text.

- Package: <https://segments.rs/s/byte_search>
- Targets: `//codec/search:byte_search`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add byte_search
```

## See also

- [regex](https://segments.rs/s/regex) — dates, short codes and what a match took
- [quoted_string](https://segments.rs/s/quoted_string) — where a quoted string ends
- [repeats](https://segments.rs/s/repeats) — repeats in a piece of data, for Snappy and LZ4
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [changes](https://segments.rs/s/changes) — what was changed in a PDF file since it was signed
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
- [dump](https://segments.rs/s/dump) — ASN.1 as readable text
- [form](https://segments.rs/s/form) — the pages of a PDF file, and the fields of its form
- [look](https://segments.rs/s/look) — draws text in a box of a PDF page
