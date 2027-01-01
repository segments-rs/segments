<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# zip

ZIP files, read and written in memory or in pieces, with names that are safe to unpack.

**Every name is checked before you get any.** Each path goes down only, with no `..` and no `/` in front. No path comes twice, and none lies beneath a file.

- Package: <https://segments.rs/s/zip>
- Specs: [PKWARE APPNOTE](https://qed.re/vendor/#pkware-appnote)
- Targets: `//codec/zip:zip`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add zip
```

## See also

- [calendar_days](https://segments.rs/s/calendar_days) — leap years, and the day of the year
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [deflate64](https://segments.rs/s/deflate64) — a Deflate64 decoder, whole or in pieces (method 9 of ZIP files)
- [deflater](https://segments.rs/s/deflater) — a DEFLATE compressor, in one go or in pieces (RFC 1951)
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [lzma](https://segments.rs/s/lzma) — an LZMA decoder, whole or in pieces (method 14 of ZIP files)
- [ppmd](https://segments.rs/s/ppmd) — a PPMd decoder, whole or in pieces (method 98 of ZIP files)
- [zip_aes](https://segments.rs/s/zip_aes) — the AES encryption of ZIP entries, AE-1 and AE-2
- [zip_legacy](https://segments.rs/s/zip_legacy) — a decoder for Shrink, Reduce and Implode, whole or in pieces (methods 1 to 6 of ZIP files)
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
