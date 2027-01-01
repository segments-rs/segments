<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# regex

Regular expressions on bytes: whether a whole text matches a pattern, and where in a text one is found.

- [`Matcher`] says whether a pattern matches a whole text. - [`search::Finder`] finds a pattern inside a text: the first match, all of them, how many there are, and the text with each replaced. It also tells what the groups took in a match.

- Package: <https://segments.rs/s/regex>
- Targets: `//codec/regex:regex`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add regex
```

## See also

- [bit_set](https://segments.rs/s/bit_set) — a set of small numbers, with one bit for each
- [regex_proto](https://segments.rs/s/regex_proto) — a pattern kept as a protobuf message
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [regex_emit](https://segments.rs/s/regex_emit) — a pattern written for grep and other engines
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [repeats](https://segments.rs/s/repeats) — repeats in a piece of data, for Snappy and LZ4
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [changes](https://segments.rs/s/changes) — what was changed in a PDF file since it was signed
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
- [decimal](https://segments.rs/s/decimal) — fractions as decimal text, like C's printf, without floats
