<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rar

RAR 5 files, read from memory, a disk or any other source of bytes, with names that are safe to unpack.

`Disk` is from the crate `file_source`. For a file in memory, use `Bytes::new(&file)` of `byte_source` instead. A RAR file is read here and there, so what comes from a pipe has to be taken into memory first, with `read_all`.

- Package: <https://segments.rs/s/rar>
- Specs: [RAR 5](https://qed.re/vendor/#rarlab-rar5)
- Targets: `//codec/rar:rar`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add rar
```

## See also

- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
- [tar](https://segments.rs/s/tar) — tar archives, reading and writing
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
