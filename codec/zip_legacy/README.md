<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# zip_legacy

Shrink, Reduce and Implode, the methods 1 to 6 of ZIP archives from before 1993: reads such data back, in memory or in pieces.

`Method::of` takes the two numbers that an entry's header has for this, and `decompress` reads the entry's data. **How long the data is has to be known,** as it is in an archive, since nothing in it says where it ends. It has to give exactly as much.

- Package: <https://segments.rs/s/zip_legacy>
- Specs: [PKWARE APPNOTE](https://qed.re/vendor/#pkware-appnote)
- Targets: `//codec/zip_legacy:zip_legacy`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add zip_legacy
```

## See also

- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [deflate64](https://segments.rs/s/deflate64) — a Deflate64 decoder, whole or in pieces (method 9 of ZIP files)
- [lzma](https://segments.rs/s/lzma) — an LZMA decoder, whole or in pieces (method 14 of ZIP files)
- [ppmd](https://segments.rs/s/ppmd) — a PPMd decoder, whole or in pieces (method 98 of ZIP files)
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [rsync_delta](https://segments.rs/s/rsync_delta) — rsync-style delta encode and patch
