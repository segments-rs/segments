<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# lzma

LZMA, the format of the method 14 in ZIP archives, of `.lzma` files and of older 7z archives: reads a stream's data back, in memory or in pieces.

`decompress_zip` reads an entry's data as it stands in a ZIP file, with its settings in front, and `decompress` reads a stream by the five bytes of settings that all of these formats keep somewhere. **How long the data is has to be known,** as it is in an archive, since a stream itself doesn't always say where it ends. It has to give exactly as much.

- Package: <https://segments.rs/s/lzma>
- Specs: [PKWARE APPNOTE](https://qed.re/vendor/#pkware-appnote)
- Targets: `//codec/lzma:lzma`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add lzma
```

## See also

- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [deflate64](https://segments.rs/s/deflate64) — a Deflate64 decoder, whole or in pieces (method 9 of ZIP files)
- [ppmd](https://segments.rs/s/ppmd) — a PPMd decoder, whole or in pieces (method 98 of ZIP files)
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
- [zip_legacy](https://segments.rs/s/zip_legacy) — a decoder for Shrink, Reduce and Implode, whole or in pieces (methods 1 to 6 of ZIP files)
- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [undeflate](https://segments.rs/s/undeflate) — a DEFLATE and zlib reader for programs with an allowlist (RFC 1950, 1951)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
