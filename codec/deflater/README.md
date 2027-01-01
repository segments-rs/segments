<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# deflater

Compresses with DEFLATE (RFC 1951), the format in gzip, ZIP and PNG files, in one go or in pieces.

`deflate` writes a whole stream, and `piece` a part of one. Both write into a buffer that you bring, and `bound` says how long it has to be: **To compress more than fits in memory,** call `piece` for each part, 1 MiB or so at a time, and write out what it gives before the next one. The pieces together are one stream, and only the last has `is_last`.

- Package: <https://segments.rs/s/deflater>
- Specs: [RFC 1951](https://qed.re/rfc/1951/)
- Targets: `//codec/deflater:deflater`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add deflater
```

## See also

- [deflate64](https://segments.rs/s/deflate64) — a Deflate64 decoder, whole or in pieces (method 9 of ZIP files)
- [dictionary_trainer](https://segments.rs/s/dictionary_trainer) — dictionaries for Zstandard and Brotli, learned from samples
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [snappy](https://segments.rs/s/snappy) — Snappy blocks, reading and writing
- [traindict](https://segments.rs/s/traindict) — learns a dictionary from files, for zstd -D and brotli -D
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [columns](https://segments.rs/s/columns) — columns of a table in memory, also nested
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
