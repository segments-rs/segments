<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# inflater

Decompresses DEFLATE (RFC 1951), the format in gzip, ZIP and PNG files, piece by piece and from any source of bytes.

An `Inflater` takes about 300 KB of memory, however long the data is, packed or not. It reads from a `Source`: bytes in memory, a file on a disk or a connection. It is proved that the pieces together are exactly what the format gives for the bytes of the source, by a specification that is written down on its own, and that everything else is refused.

- Package: <https://segments.rs/s/inflater>
- Specs: [RFC 1951](https://qed.re/rfc/1951/)
- Targets: `//codec/inflater:inflater`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add inflater
```

## See also

- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [undeflate](https://segments.rs/s/undeflate) — a DEFLATE and zlib reader for programs with an allowlist (RFC 1950, 1951)
- [lzma](https://segments.rs/s/lzma) — an LZMA decoder, whole or in pieces (method 14 of ZIP files)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [deflater](https://segments.rs/s/deflater) — a DEFLATE compressor, in one go or in pieces (RFC 1951)
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [snappy](https://segments.rs/s/snappy) — Snappy blocks, reading and writing
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
