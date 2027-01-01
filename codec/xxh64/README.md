<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# xxh64

XXH64, the fast checksum of Zstandard frames, for data that is in memory or comes in pieces.

`xxh64` takes all of the data at once. A `Hasher` takes it piece by piece and gives the same number: Both are proved equal to the algorithm's steps, which are written down in `specs/Lib.antt`. The algorithm is Yann Collet's, from [xxHash](https://github.com/Cyan4973/xxHash).

- Package: <https://segments.rs/s/xxh64>
- Targets: `//codec/xxh64:xxh64`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add xxh64
```

## See also

- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [columns](https://segments.rs/s/columns) — columns of a table in memory, also nested
- [deflater](https://segments.rs/s/deflater) — a DEFLATE compressor, in one go or in pieces (RFC 1951)
- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [lzma](https://segments.rs/s/lzma) — an LZMA decoder, whole or in pieces (method 14 of ZIP files)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [rsync_sum](https://segments.rs/s/rsync_sum) — rsync weak rolling checksums
- [snappy](https://segments.rs/s/snappy) — Snappy blocks, reading and writing
- [undeflate](https://segments.rs/s/undeflate) — a DEFLATE and zlib reader for programs with an allowlist (RFC 1950, 1951)
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
