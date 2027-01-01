<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# crc32

The CRC-32 checksum of gzip, ZIP, PNG and Ethernet, sixteen bytes at a time.

The result is proved equal to the bit-by-bit definition in RFC 1952 for every input, and a checksum can be continued when more data comes. A CRC finds accidental changes, such as a bad cable or disk. It doesn't stop deliberate ones, since anybody can work out what to change so that it stays the same: use a hash or a signature for that.

- Package: <https://segments.rs/s/crc32>
- Specs: [RFC 1952](https://qed.re/rfc/1952/)
- Targets: `//codec/crc32:crc32`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add crc32
```

## See also

- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [edit](https://segments.rs/s/edit) — notes, fields, strings and dates for PDF files
- [lzma](https://segments.rs/s/lzma) — an LZMA decoder, whole or in pieces (method 14 of ZIP files)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [path_check](https://segments.rs/s/path_check) — does a path stay in its folder?
- [xxh64](https://segments.rs/s/xxh64) — the XXH64 checksum, as Zstandard uses it
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
- [zip_legacy](https://segments.rs/s/zip_legacy) — a decoder for Shrink, Reduce and Implode, whole or in pieces (methods 1 to 6 of ZIP files)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
