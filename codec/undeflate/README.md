<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# undeflate

Reads data that zlib compressed (RFC 1950 and 1951).

It never gives more than a limit, since a few bytes can stand for a thousand times as many. `used` says how many bytes of the input it took, so what follows them is the caller's to judge. The checksum at the end is compared.

- Package: <https://segments.rs/s/undeflate>
- Specs: [RFC 1950](https://qed.re/rfc/1950/), [RFC 1951](https://qed.re/rfc/1951/)
- Targets: `//codec/undeflate:undeflate`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add undeflate
```

## See also

- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [lzma](https://segments.rs/s/lzma) — an LZMA decoder, whole or in pieces (method 14 of ZIP files)
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [snappy](https://segments.rs/s/snappy) — Snappy blocks, reading and writing
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [columns](https://segments.rs/s/columns) — columns of a table in memory, also nested
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
