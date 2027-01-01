<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# regex_emit

Writes a pattern of the `regex` crate for other engines: grep, sed, awk, PCRE, Java, ICU, .NET, JavaScript and Rust.

[`emit`] writes a pattern in one [`Dialect`], and [`emit_all`] in the spelling of each [`Engine`] of a set. What an engine can't say is refused, never written as something else: a line tool has no NUL and no line feed in a pattern. Two limits to know.

- Package: <https://segments.rs/s/regex_emit>
- Targets: `//codec/regex_emit:regex_emit`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add regex_emit
```

## See also

- [regex](https://segments.rs/s/regex) — dates, short codes and what a match took
- [regex_proto](https://segments.rs/s/regex_proto) — a pattern kept as a protobuf message
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [dump](https://segments.rs/s/dump) — ASN.1 as readable text
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [readable](https://segments.rs/s/readable) — readable constants, made when a crate is built
- [thrift_wire](https://segments.rs/s/thrift_wire) — Thrift's Binary and Compact protocols
- [toml](https://segments.rs/s/toml) — TOML reading and writing (TOML 1.1)
