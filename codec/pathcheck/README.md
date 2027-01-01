<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# path_check

Whether a path stays in the folder that it starts from, to refuse `../../etc/passwd` before anything opens it.

For a path from a URL, `static_path` decodes and checks it in one step. This check is only about the text: a symbolic link can still lead out, so open the file with `RESOLVE_BENEATH` too. [An example](https://segments.rs/learn/algorithms#path) shows it in use.

- Package: <https://segments.rs/s/path_check>
- Targets: `//codec/pathcheck:path_check`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add path_check
```

## See also

- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [edit](https://segments.rs/s/edit) — notes, fields, strings and dates for PDF files
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
