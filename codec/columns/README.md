<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# columns

Columns of a table in memory, also of lists and records inside each other.

An [`Array`] has a slot for each value, as in Apache Arrow: a missing value takes a slot too. The arrays of a [`RecordBatch`] stand in one `Vec`, a parent before its children, and each says how many arrays are below it. The buffers aren't byte for byte those of Arrow: a `bool` says whether a slot has a value, where Arrow has a bit, a boolean takes a byte, and a list has only its end, without the 0 in front of all.

- Package: <https://segments.rs/s/columns>
- Targets: `//codec/columns:columns`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add columns
```

## See also

- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [deflater](https://segments.rs/s/deflater) — a DEFLATE compressor, in one go or in pieces (RFC 1951)
- [dump](https://segments.rs/s/dump) — ASN.1 as readable text
- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [lzma](https://segments.rs/s/lzma) — an LZMA decoder, whole or in pieces (method 14 of ZIP files)
- [readable](https://segments.rs/s/readable) — readable constants, made when a crate is built
- [thrift_call](https://segments.rs/s/thrift_call) — Thrift's calls, replies and errors, for servers and clients
- [thrift_wire](https://segments.rs/s/thrift_wire) — Thrift's Binary and Compact protocols
