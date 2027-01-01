<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dump

ASN.1 as text for people: every element of a DER or BER file on a line, with its offset, its name and what it says.

The numbers are the offset in the file, then the bytes of the element's tag and length and those of its contents, `?` if the length is indefinite. Object identifiers have every name that `asn1/oid` knows, with its source. An OCTET STRING or BIT STRING that holds ASN.1 itself, as a certificate's extensions and keys do, is opened.

- Package: <https://segments.rs/s/dump>
- Specs: [RFC 8017](https://qed.re/rfc/#8017), [ITU-T X.680](https://qed.re/itu/#x.680), [ITU-T X.690](https://qed.re/itu/#x.690)
- Targets: `//asn1/dump:dump`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dump
```

## See also

- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [oid](https://segments.rs/s/oid) — object identifier names with their sources
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [create](https://segments.rs/s/create) — makes a PDF file from plain text
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [columns](https://segments.rs/s/columns) — columns of a table in memory, also nested
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [decimal](https://segments.rs/s/decimal) — fractions as decimal text, like C's printf, without floats
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
