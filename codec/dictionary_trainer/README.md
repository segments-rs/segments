<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dictionary_trainer

Learns a dictionary from samples, for compressing many small and similar files with Brotli or Zstandard.

Text that many samples have goes into it once, and then takes next to no room in each file. Take samples of what you will compress, some hundred of them at least, and about a hundred times as many bytes as the dictionary may have. Both sides need the same dictionary: keep it as long as there are files that were made with it.

- Package: <https://segments.rs/s/dictionary_trainer>
- Targets: `//codec/dictionary_trainer:dictionary_trainer`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dictionary_trainer
```

## See also

- [traindict](https://segments.rs/s/traindict) — learns a dictionary from files, for zstd -D and brotli -D
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [deflater](https://segments.rs/s/deflater) — a DEFLATE compressor, in one go or in pieces (RFC 1951)
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
- [rsync_delta](https://segments.rs/s/rsync_delta) — rsync-style delta encode and patch
- [snappy](https://segments.rs/s/snappy) — Snappy blocks, reading and writing
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [edit](https://segments.rs/s/edit) — notes, fields, strings and dates for PDF files
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
