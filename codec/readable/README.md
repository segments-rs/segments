<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# readable

Readable constants: the bytes of a constant, made from the form in which a person writes them.

An object identifier is written as its standard writes it, `1.2.840.113549.1.1.11`, and the compiler makes the bytes when it builds the crate. So the written form is the only place where the value stands, and a form that is wrong stops the build. Bytes that have to stay as they are can be compared with their written form instead.

- Package: <https://segments.rs/s/readable>
- Specs: [RFC 8017](https://qed.re/rfc/#8017), [ITU-T X.690](https://qed.re/itu/#x.690), [RFC 5280](https://qed.re/rfc/#5280), [ITU-T X.680](https://qed.re/itu/#x.680)
- Targets: `//codec/readable:readable`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add readable
```

## See also

- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [x509](https://segments.rs/s/x509) — X.509 certificate checking (RFC 5280)
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [thrift_wire](https://segments.rs/s/thrift_wire) — Thrift's Binary and Compact protocols
- [toml](https://segments.rs/s/toml) — TOML reading and writing (TOML 1.1)
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [yaml](https://segments.rs/s/yaml) — YAML reading and writing (a strict subset of YAML 1.2)
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
