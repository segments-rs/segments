<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# zstd

Zstandard, the format of `.zst` files (RFC 8878): read a file's data back, and write data as a file, in memory or in pieces.

`read` gives a file's data and never more than a limit, since a few bytes can stand for many thousand times as many. `write` adds a file to a `Vec`, at a level from 0 to 9. A file may be several frames, one after another, and its data is then theirs together.

- Package: <https://segments.rs/s/zstd>
- Specs: [RFC 8878](https://qed.re/rfc/8878/), [RFC 9842](https://qed.re/rfc/#9842)
- Targets: `//codec/zstd:zstd`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add zstd
```

## See also

- [xxh64](https://segments.rs/s/xxh64) — the XXH64 checksum, as Zstandard uses it
- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [traindict](https://segments.rs/s/traindict) — learns a dictionary from files, for zstd -D and brotli -D
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [dictionary_trainer](https://segments.rs/s/dictionary_trainer) — dictionaries for Zstandard and Brotli, learned from samples
- [snappy](https://segments.rs/s/snappy) — Snappy blocks, reading and writing
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [rsync_delta](https://segments.rs/s/rsync_delta) — rsync-style delta encode and patch
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [zip_legacy](https://segments.rs/s/zip_legacy) — a decoder for Shrink, Reduce and Implode, whole or in pieces (methods 1 to 6 of ZIP files)
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
