<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# lz4_block

LZ4 blocks: reads a block's data back, and packs data as a block.

A block doesn't say how long its data is, so `read` has to be told, as Parquet and other formats that keep blocks do. `write` adds a block to a `Vec`. What a block stands for is written down in `specs/Format.antt`.

- Package: <https://segments.rs/s/lz4_block>
- Targets: `//codec/lz4_block:lz4_block`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add lz4_block
```

## See also

- [repeats](https://segments.rs/s/repeats) — repeats in a piece of data, for Snappy and LZ4
- [snappy](https://segments.rs/s/snappy) — Snappy blocks, reading and writing
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [deflate64](https://segments.rs/s/deflate64) — a Deflate64 decoder, whole or in pieces (method 9 of ZIP files)
- [deflater](https://segments.rs/s/deflater) — a DEFLATE compressor, in one go or in pieces (RFC 1951)
- [dictionary_trainer](https://segments.rs/s/dictionary_trainer) — dictionaries for Zstandard and Brotli, learned from samples
- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [lzma](https://segments.rs/s/lzma) — an LZMA decoder, whole or in pieces (method 14 of ZIP files)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
