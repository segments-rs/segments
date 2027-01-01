<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# der

ASN.1's Distinguished Encoding Rules (ITU-T X.690): a strict reader for certificates, signatures and keys, and the writer that matches it.

- Package: <https://segments.rs/s/der>
- Specs: [ITU-T X.690](https://qed.re/itu/#x.690), [RFC 5280](https://qed.re/rfc/#5280)
- Targets: `//asn1/der:der`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add der
```

## See also

- [readable](https://segments.rs/s/readable) — readable constants, made when a crate is built
- [x509](https://segments.rs/s/x509) — X.509 certificate checking (RFC 5280)
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [dump](https://segments.rs/s/dump) — ASN.1 as readable text
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [toml](https://segments.rs/s/toml) — TOML reading and writing (TOML 1.1)
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [yaml](https://segments.rs/s/yaml) — YAML reading and writing (a strict subset of YAML 1.2)
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
