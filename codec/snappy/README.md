<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# snappy

Snappy, a fast and simple compression: reads a block's data back, and packs data as a block.

`read` gives a block's data and never more than a limit. `read_into` fills a slice of just the right length, which a file format mostly knows, and `data_len` tells what length a block says. `write` adds a block to a `Vec`.

- Package: <https://segments.rs/s/snappy>
- Targets: `//codec/snappy:snappy`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add snappy
```

## See also

- [repeats](https://segments.rs/s/repeats) — repeats in a piece of data, for Snappy and LZ4
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [lz4_block](https://segments.rs/s/lz4_block) — LZ4 blocks, reading and writing
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [deflater](https://segments.rs/s/deflater) — a DEFLATE compressor, in one go or in pieces (RFC 1951)
- [dictionary_trainer](https://segments.rs/s/dictionary_trainer) — dictionaries for Zstandard and Brotli, learned from samples
- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [lzma](https://segments.rs/s/lzma) — an LZMA decoder, whole or in pieces (method 14 of ZIP files)
- [rsync_wire](https://segments.rs/s/rsync_wire) — rsync protocol 27 checksum sets on the wire
- [undeflate](https://segments.rs/s/undeflate) — a DEFLATE and zlib reader for programs with an allowlist (RFC 1950, 1951)
