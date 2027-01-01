<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# yaml

A strict subset of YAML 1.2, read into a document and written part by part.

`Document::read` takes a whole text. Its `root` is a value, and `get` finds a value in a mapping by its key: No type is guessed. A scalar is its text, which `string` gives, and `integer`, `float`, `boolean` and `is_null` say whether it is one of these by the core schema of YAML 1.2.

- Package: <https://segments.rs/s/yaml>
- Targets: `//codec/yaml:yaml`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add yaml
```

## See also

- [name_index](https://segments.rs/s/name_index) — which item has a name, for tables without duplicates
- [toml](https://segments.rs/s/toml) — TOML reading and writing (TOML 1.1)
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
