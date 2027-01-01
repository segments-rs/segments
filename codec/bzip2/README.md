<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# bzip2

BZIP2, the format of `.bz2` files and of the method 12 in ZIP archives: reads a file's data back, in memory or in pieces.

`read` gives a file's data and never more than a limit, since a few bytes can stand for a million times as many, and `decompress` puts it into a slice. A file may be several streams, one after another, as `pbzip2` writes them, and its data is then theirs together. **Neither the file nor its data has to fit in memory:** a `Reader` takes the file from any `Source`, such as an open file, and gives the data in pieces.

- Package: <https://segments.rs/s/bzip2>
- Targets: `//codec/bzip2:bzip2`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add bzip2
```

## See also

- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [rar](https://segments.rs/s/rar) — RAR 5 files, reading only
- [tar](https://segments.rs/s/tar) — tar archives, reading and writing
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
