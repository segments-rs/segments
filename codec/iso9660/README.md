<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# iso9660

ISO 9660 images, as on a CD or DVD (ECMA-119), with Joliet and Rock Ridge names: read, and made.

`read` needs the whole image in memory. `open` reads only the folders, from any `byte_source::Source`, and says where each file's bytes are, which `Part::read` then gives. **Names.**

- Package: <https://segments.rs/s/iso9660>
- Specs: [ISO 9660](https://qed.re/iso/#9660)
- Targets: `//codec/iso9660:iso9660`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add iso9660
```

## See also

- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [rar](https://segments.rs/s/rar) — RAR 5 files, reading only
- [rsync_delta](https://segments.rs/s/rsync_delta) — rsync-style delta encode and patch
- [tar](https://segments.rs/s/tar) — tar archives, reading and writing
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
