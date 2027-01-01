<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# oid

Object identifiers: what they are called, and their dotted form.

[`NAMES`] has more than 550 names from standards, laws and programs, each with the document or program that gives it. Sources disagree about some identifiers, and then every name is there: show them all, or pick one by its source, but don't take the first for the truth. An identifier is given as DER has it, the contents of an OBJECT IDENTIFIER.

- Package: <https://segments.rs/s/oid>
- Specs: [RFC 2985](https://qed.re/rfc/#2985), [RFC 3161](https://qed.re/rfc/#3161), [RFC 3279](https://qed.re/rfc/#3279), [RFC 3739](https://qed.re/rfc/#3739), [RFC 4357](https://qed.re/rfc/#4357), [RFC 4519](https://qed.re/rfc/#4519), [RFC 5035](https://qed.re/rfc/#5035), [RFC 5126](https://qed.re/rfc/#5126), [RFC 5280](https://qed.re/rfc/#5280), [RFC 5480](https://qed.re/rfc/#5480), [RFC 5639](https://qed.re/rfc/#5639), [RFC 5652](https://qed.re/rfc/#5652), [RFC 5753](https://qed.re/rfc/#5753), [RFC 5758](https://qed.re/rfc/#5758), [RFC 5940](https://qed.re/rfc/#5940), [RFC 6211](https://qed.re/rfc/#6211), [RFC 6960](https://qed.re/rfc/#6960), [RFC 6962](https://qed.re/rfc/#6962), [RFC 7292](https://qed.re/rfc/#7292), [RFC 7633](https://qed.re/rfc/#7633), [RFC 7914](https://qed.re/rfc/#7914), [RFC 8017](https://qed.re/rfc/#8017), [RFC 8018](https://qed.re/rfc/#8018), [RFC 8410](https://qed.re/rfc/#8410), [RFC 9215](https://qed.re/rfc/#9215), [RFC 9336](https://qed.re/rfc/#9336), [DSTU 4145](https://qed.re/dstu/#4145), [ETSI EN 319 122-1](https://qed.re/etsi/#en-319-122-1), [ETSI TS 119 612](https://qed.re/etsi/#ts-119-612)
- Targets: `//asn1/oid:oid`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add oid
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [x509](https://segments.rs/s/x509) — X.509 certificate checking (RFC 5280)
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [path_check](https://segments.rs/s/path_check) — does a path stay in its folder?
- [readable](https://segments.rs/s/readable) — readable constants, made when a crate is built
- [regex](https://segments.rs/s/regex) — dates, short codes and what a match took
- [repeats](https://segments.rs/s/repeats) — repeats in a piece of data, for Snappy and LZ4
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
