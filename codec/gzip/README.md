<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# gzip

gzip (RFC 1952): read a file's data back, and write data as a gzip file, in memory or in pieces.

`read` gives a file's data and never more than a limit, since a few bytes of gzip can stand for a thousand times as many. `read_into` does it in your own buffer, and `member` reads one part of a file with its header. `write` adds a gzip file to a `Vec`.

- Package: <https://segments.rs/s/gzip>
- Specs: [RFC 1952](https://qed.re/rfc/1952/)
- Targets: `//codec/gzip:gzip`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add gzip
```

## See also

- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [deflater](https://segments.rs/s/deflater) — a DEFLATE compressor, in one go or in pieces (RFC 1951)
- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [tar](https://segments.rs/s/tar) — tar archives, reading and writing
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
- [snappy](https://segments.rs/s/snappy) — Snappy blocks, reading and writing
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
