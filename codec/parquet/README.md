<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# parquet

Apache Parquet files, read and written column by column.

With a whole file in memory: This crate does no input or output. For a larger file it tells you which bytes it needs, and you get them from a disk or a network: [`Writer`] adds a file to a `Vec`, which you may empty between two columns. **What is proved:** a file that [`write`] or [`Writer`] made has a footer with the same schema and the same groups, and each column reads back with the same levels and the same values, with every codec and encoding that it writes.

- Package: <https://segments.rs/s/parquet>
- Targets: `//codec/parquet:parquet`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add parquet
```

## See also

- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [lz4_block](https://segments.rs/s/lz4_block) — LZ4 blocks, reading and writing
- [parquet_encodings](https://segments.rs/s/parquet_encodings) — the encodings of Parquet's pages
- [parquet_metadata](https://segments.rs/s/parquet_metadata) — a Parquet file's footer and page headers
- [snappy](https://segments.rs/s/snappy) — Snappy blocks, reading and writing
- [thrift_wire](https://segments.rs/s/thrift_wire) — Thrift's Binary and Compact protocols
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [columns](https://segments.rs/s/columns) — columns of a table in memory, also nested
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
