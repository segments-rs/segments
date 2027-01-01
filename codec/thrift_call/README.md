<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# thrift_call

Thrift's calls and replies as bytes, over the values of `thrift_wire`, without input and output: the head of a message in the Binary and Compact protocols, frames with a length before them, replies, and the errors that Thrift has for calls that went wrong.

A server takes a message apart with `read`, finds the arguments with `find`, and answers with `reply` or `refuse`. A client writes its call with `write` and reads what came back with `outcome`, which takes only an answer to that call. It is proved that what `write` writes reads back as the same message, that `outcome` gets from `reply` and `refuse` what was put in, and that a one-way call gets no answer.

- Package: <https://segments.rs/s/thrift_call>
- Specs: [Apache Thrift](https://qed.re/vendor/#apache-thrift)
- Targets: `//codec/thrift_call:thrift_call`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add thrift_call
```

## See also

- [thrift_wire](https://segments.rs/s/thrift_wire) — Thrift's Binary and Compact protocols
- [columns](https://segments.rs/s/columns) — columns of a table in memory, also nested
- [deflater](https://segments.rs/s/deflater) — a DEFLATE compressor, in one go or in pieces (RFC 1951)
- [dictionary_trainer](https://segments.rs/s/dictionary_trainer) — dictionaries for Zstandard and Brotli, learned from samples
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
- [pdfedit](https://segments.rs/s/pdfedit) — fills in PDF forms, puts notes on pages, and makes PDF files from text
- [rsync_delta](https://segments.rs/s/rsync_delta) — rsync-style delta encode and patch
- [tar](https://segments.rs/s/tar) — tar archives, reading and writing
- [tls_heartbeat](https://segments.rs/s/tls_heartbeat) — the TLS heartbeat reply (RFC 6520)
- [traindict](https://segments.rs/s/traindict) — learns a dictionary from files, for zstd -D and brotli -D
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
