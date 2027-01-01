<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# xml

Reads XML 1.0 with namespaces, strictly, writes a document with a `Writer`, and writes it in the canonical forms that signatures are made over.

A `Writer` takes one call for each part of a document, and its `finish` gives Canonical XML 1.0 of that document. **There is no DOCTYPE.** A document that has one is refused, and with it everything that DOCTYPEs brought: files that a document pulls in, entities that grow to gigabytes, and attributes that nobody wrote.

- Package: <https://segments.rs/s/xml>
- Targets: `//codec/xml:xml`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add xml
```

## See also

- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [toml](https://segments.rs/s/toml) — TOML reading and writing (TOML 1.1)
- [yaml](https://segments.rs/s/yaml) — YAML reading and writing (a strict subset of YAML 1.2)
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [document](https://segments.rs/s/document) — the objects of a PDF file, read strictly (ISO 32000-2)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
- [gzip](https://segments.rs/s/gzip) — gzip files, reading and writing (RFC 1952)
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
