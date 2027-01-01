<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# adler32

Adler-32, the checksum at the end of a zlib stream (RFC 1950) and so in every PNG file.

It finds accidents, not attacks: anyone can make another text with the same checksum. [An example](https://segments.rs/learn/algorithms#checksum) shows it in use.

- Package: <https://segments.rs/s/adler32>
- Specs: [RFC 1950](https://qed.re/rfc/1950/)
- Targets: `//codec/adler32:adler32`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add adler32
```

## See also

- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [undeflate](https://segments.rs/s/undeflate) — a DEFLATE and zlib reader for programs with an allowlist (RFC 1950, 1951)
- [xxh64](https://segments.rs/s/xxh64) — the XXH64 checksum, as Zstandard uses it
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [columns](https://segments.rs/s/columns) — columns of a table in memory, also nested
- [deflater](https://segments.rs/s/deflater) — a DEFLATE compressor, in one go or in pieces (RFC 1951)
- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [lzma](https://segments.rs/s/lzma) — an LZMA decoder, whole or in pieces (method 14 of ZIP files)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [path_check](https://segments.rs/s/path_check) — does a path stay in its folder?
- [rsync_sum](https://segments.rs/s/rsync_sum) — rsync weak rolling checksums
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
