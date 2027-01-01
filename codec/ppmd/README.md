<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ppmd

PPMd, variant I revision 1, the format of the method 98 in ZIP archives: reads an entry's data back, in memory or in pieces.

PPMd guesses each byte from those before it, up to 16 of them, and is strong with text. `decompress_zip` reads an entry's data as it stands in a ZIP file, with its settings in front. **How long the data is has to be known,** as it is in an archive, and the stream has to give exactly as much.

- Package: <https://segments.rs/s/ppmd>
- Specs: [PKWARE APPNOTE](https://qed.re/vendor/#pkware-appnote)
- Targets: `//codec/ppmd:ppmd`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ppmd
```

## See also

- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [deflate64](https://segments.rs/s/deflate64) — a Deflate64 decoder, whole or in pieces (method 9 of ZIP files)
- [lzma](https://segments.rs/s/lzma) — an LZMA decoder, whole or in pieces (method 14 of ZIP files)
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
- [zip_legacy](https://segments.rs/s/zip_legacy) — a decoder for Shrink, Reduce and Implode, whole or in pieces (methods 1 to 6 of ZIP files)
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [lz4_block](https://segments.rs/s/lz4_block) — LZ4 blocks, reading and writing
