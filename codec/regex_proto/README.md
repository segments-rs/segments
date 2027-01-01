<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# regex_proto

Patterns of the `regex` crate as protobuf messages, with no source text in between.

[`to_proto`] writes a pattern as a `regex_pb::Pattern`, a tree of its parts, and [`from_proto`] reads one back. [`to_string_proto`] and [`from_string_proto`] do the same for the source text of a pattern and its dialect, as a `regex_pb::StringPattern`. A message that names no pattern is refused, never misread.

- Package: <https://segments.rs/s/regex_proto>
- Targets: `//codec/regex_proto:regex_proto`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add regex_proto
```

## See also

- [regex](https://segments.rs/s/regex) — dates, short codes and what a match took
- [regex_emit](https://segments.rs/s/regex_emit) — a pattern written for grep and other engines
- [regex_pb](https://segments.rs/s/regex_pb) — a regex through protobuf, as an AST or source bytes
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [base64_mime](https://segments.rs/s/base64_mime) — base64 in mail (RFC 2045)
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
