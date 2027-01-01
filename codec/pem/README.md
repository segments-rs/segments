<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# pem

PEM (RFC 7468): the blocks between `-----BEGIN` and `-----END` lines in a text, whatever their label, read to bytes and written back.

Text around the blocks is skipped. A block whose end is missing or has another label is an error, not skipped, so a cut file can't look like a shorter one. Decoding takes white space anywhere between characters, and otherwise is strict: only the standard alphabet, whole groups of four with their padding, and no bits set that no byte uses.

- Package: <https://segments.rs/s/pem>
- Specs: [RFC 7468](https://qed.re/rfc/#7468)
- Targets: `//codec/pem:pem`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add pem
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [iso9660](https://segments.rs/s/iso9660) — plain ISO 9660 disc images, read in memory
- [parquet](https://segments.rs/s/parquet) — Apache Parquet files, reading and writing
- [readable](https://segments.rs/s/readable) — readable constants, made when a crate is built
- [toml](https://segments.rs/s/toml) — TOML reading and writing (TOML 1.1)
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [yaml](https://segments.rs/s/yaml) — YAML reading and writing (a strict subset of YAML 1.2)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
