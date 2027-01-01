<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rsync_delta

A delta: what to copy from an old file, and what to add, to get a new one.

The way of rsync, in a format of our own. [`build_delta`] needs only the block sums of the old file, which `rsync_sum::signatures` makes, so the old file can be on another machine. [`patch`] makes the new file from the old one and the delta.

- Package: <https://segments.rs/s/rsync_delta>
- Targets: `//codec/rsync_delta:rsync_delta`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add rsync_delta
```

## See also

- [rsync_sum](https://segments.rs/s/rsync_sum) — rsync weak rolling checksums
- [md4](https://segments.rs/s/md4) — the MD4 hash, for rsync block sums
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [dictionary_trainer](https://segments.rs/s/dictionary_trainer) — dictionaries for Zstandard and Brotli, learned from samples
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [rar](https://segments.rs/s/rar) — RAR 5 files, reading only
- [tar](https://segments.rs/s/tar) — tar archives, reading and writing
