<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# toml

TOML 1.1, read into a document and written part by part.

`Document::read` takes a whole text. Its `root` is a table, and `get` finds a value in a table by its name: Arrays and tables keep the order of the text, and `items` and `entries` go through them. An integer is an `i64`, a float is the nearest `f64`, and a number that is out of range is a fault and not another number.

- Package: <https://segments.rs/s/toml>
- Specs: [RFC 3339](https://qed.re/rfc/#3339)
- Targets: `//codec/toml:toml`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add toml
```

## See also

- [name_index](https://segments.rs/s/name_index) — which item has a name, for tables without duplicates
- [time_text](https://segments.rs/s/time_text) — dates and times as text, with an offset or a zone (RFC 3339, RFC 9557)
- [yaml](https://segments.rs/s/yaml) — YAML reading and writing (a strict subset of YAML 1.2)
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
