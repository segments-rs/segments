<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# brotli

Brotli, the format of `.br` files and of web pages on their way (RFC 7932): read a stream's data back, in memory or in pieces, and write data as a stream.

`read` gives a stream's data and never more than a limit, since a few bytes can stand for many thousand times as many. `write` adds a stream to a `Vec`, at a level from 0 to 9. **Neither the stream nor its data has to fit in memory to be read.**

- Package: <https://segments.rs/s/brotli>
- Specs: [RFC 7932](https://qed.re/rfc/#7932), [RFC 9841](https://qed.re/rfc/#9841), [RFC 9842](https://qed.re/rfc/#9842)
- Targets: `//codec/brotli:brotli`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add brotli
```

## See also

- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [snappy](https://segments.rs/s/snappy) — Snappy blocks, reading and writing
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [lz4_block](https://segments.rs/s/lz4_block) — LZ4 blocks, reading and writing
- [lzma](https://segments.rs/s/lzma) — an LZMA decoder, whole or in pieces (method 14 of ZIP files)
