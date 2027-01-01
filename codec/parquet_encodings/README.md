<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# parquet_encodings

The encodings of values in the pages of Parquet files: plain, dictionary, runs and packed bits, differences, and byte streams.

Each reader adds values to a `Vec` or to `Strings`, and each writer adds bytes to a `Vec`. It is proved that a reader gives what the specification in `specs/` says and refuses everything else, and that what a writer makes reads back as the same values. Integers are in two's complement in `u32` and `u64`, and numbers with a binary point are given by their bits.

- Package: <https://segments.rs/s/parquet_encodings>
- Targets: `//codec/parquet_encodings:parquet_encodings`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add parquet_encodings
```

## See also

- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [dictionary_trainer](https://segments.rs/s/dictionary_trainer) — dictionaries for Zstandard and Brotli, learned from samples
- [edit](https://segments.rs/s/edit) — notes, fields, strings and dates for PDF files
- [rsync_delta](https://segments.rs/s/rsync_delta) — rsync-style delta encode and patch
- [traindict](https://segments.rs/s/traindict) — learns a dictionary from files, for zstd -D and brotli -D
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
