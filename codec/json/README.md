<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# json

Strict JSON (RFC 8259): check and read a document without allocation, and write one.

A value is a range of the document. `root` checks that the document is one value and gives its range, and `kind` says what a value is. `elements` and `members` go through an array and an object, while `element` and `member` find one item.

- Package: <https://segments.rs/s/json>
- Specs: [RFC 8259](https://qed.re/rfc/#8259), [RFC 3629](https://qed.re/rfc/#3629)
- Targets: `//codec/json:json`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add json
```

## See also

- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [toml](https://segments.rs/s/toml) — TOML reading and writing (TOML 1.1)
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [yaml](https://segments.rs/s/yaml) — YAML reading and writing (a strict subset of YAML 1.2)
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [readable](https://segments.rs/s/readable) — readable constants, made when a crate is built
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
