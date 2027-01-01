<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# thrift_wire

Thrift's Binary and Compact protocols, as Apache and as Meta write them: values and fields, read and written.

`read` reads one value, mostly a struct, and checks all that is inside it. Containers stay bytes, already checked: `next_field`, `next_item` and `next_pair` take them apart, and it is proved that they never fail halfway through a value that was read. `add_field` and `write` build them.

- Package: <https://segments.rs/s/thrift_wire>
- Specs: [Apache Thrift](https://qed.re/vendor/#apache-thrift)
- Targets: `//codec/thrift_wire:thrift_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add thrift_wire
```

## See also

- [thrift_call](https://segments.rs/s/thrift_call) — Thrift's calls, replies and errors, for servers and clients
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [readable](https://segments.rs/s/readable) — readable constants, made when a crate is built
- [rsync_wire](https://segments.rs/s/rsync_wire) — rsync protocol 27 checksum sets on the wire
- [toml](https://segments.rs/s/toml) — TOML reading and writing (TOML 1.1)
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [yaml](https://segments.rs/s/yaml) — YAML reading and writing (a strict subset of YAML 1.2)
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
