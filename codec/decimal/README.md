<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# decimal

Fractions as decimal text, without floating point: a fixed number of decimals, as C's `%.3f` writes them, and six significant digits, as `%g` does.

It is proved that the text is the fraction rounded to the nearest decimal, and to the even one at a tie. A fraction is `top / bottom`: 1,234,567 nanoseconds are `1234567 / 1000000` milliseconds. C first rounds such a number to a double, and that can show in the last digit.

- Package: <https://segments.rs/s/decimal>
- Targets: `//codec/decimal:decimal`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add decimal
```

## See also

- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [dump](https://segments.rs/s/dump) — ASN.1 as readable text
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [regex](https://segments.rs/s/regex) — dates, short codes and what a match took
- [rsync_delta](https://segments.rs/s/rsync_delta) — rsync-style delta encode and patch
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [base64_mime](https://segments.rs/s/base64_mime) — base64 in mail (RFC 2045)
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
