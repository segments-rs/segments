<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# quoted_string

Where a quoted string ends, when a backslash can hide a quote.

After a backslash the reader moves on by two bytes, and so it can step over the end of the text. In 2017 Cloudflare's HTML parser did, and checked only whether it was exactly at the end: Cloudbleed. This is not that parser, but the same mistake breaks the proof here.

- Package: <https://segments.rs/s/quoted_string>
- Targets: `//codec/quoted:quoted_string`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add quoted_string
```

## See also

- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [changes](https://segments.rs/s/changes) — what was changed in a PDF file since it was signed
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [form](https://segments.rs/s/form) — the pages of a PDF file, and the fields of its form
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [quoted_printable](https://segments.rs/s/quoted_printable) — quoted-printable (RFC 2045)
- [regex](https://segments.rs/s/regex) — dates, short codes and what a match took
- [repeats](https://segments.rs/s/repeats) — repeats in a piece of data, for Snappy and LZ4
- [toml](https://segments.rs/s/toml) — TOML reading and writing (TOML 1.1)
