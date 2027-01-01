<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# parquet_metadata

What Parquet files say of themselves: footers, schemas, columns and the headers of pages, read and written.

Each of the format's structs has a `read`, which takes the bytes of its fields, and a `write`, which gives them. It is proved that what `write` gives reads back as the same struct. `first_struct` finds the fields of the struct that some bytes start with, and `add_struct` adds one to a file or to the bytes of a list.

- Package: <https://segments.rs/s/parquet_metadata>
- Targets: `//codec/parquet_metadata:parquet_metadata`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add parquet_metadata
```

## See also

- [thrift_wire](https://segments.rs/s/thrift_wire) — Thrift's Binary and Compact protocols
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [rar](https://segments.rs/s/rar) — RAR 5 files, reading only
- [tar](https://segments.rs/s/tar) — tar archives, reading and writing
