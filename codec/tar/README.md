<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tar

tar archives, read from memory or from a disk, and written: ustar, pax and GNU's long names, with names that are safe to unpack.

**Every name is checked before you get any.** Each path goes down only, with no `..` and no `/` in front. No path comes twice, and none lies beneath a file or a link.

- Package: <https://segments.rs/s/tar>
- Targets: `//codec/tar:tar`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tar
```

## See also

- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [rar](https://segments.rs/s/rar) — RAR 5 files, reading only
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
