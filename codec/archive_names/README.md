<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# archive_names

The names in an archive: which ones are safe to unpack, alone and together.

An archive can name `../../etc/passwd`, or a link `a` to `/etc` and then a file `a/passwd`. `is_safe` accepts only paths that go down, `stays_inside` only links that don't lead out of the folder, and `fit` only names of which none comes twice or lies beneath a file or a link. The crates `tar` and `zip` apply all three.

- Package: <https://segments.rs/s/archive_names>
- Targets: `//codec/archive_names:archive_names`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add archive_names
```

## See also

- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
- [rar](https://segments.rs/s/rar) — RAR 5 files, reading only
- [tar](https://segments.rs/s/tar) — tar archives, reading and writing
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [path_check](https://segments.rs/s/path_check) — does a path stay in its folder?
- [zip_legacy](https://segments.rs/s/zip_legacy) — a decoder for Shrink, Reduce and Implode, whole or in pieces (methods 1 to 6 of ZIP files)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [changes](https://segments.rs/s/changes) — what was changed in a PDF file since it was signed
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
