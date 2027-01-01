<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# providers

Where Ukraine's providers of signature services answer.

The Central Certification Authority (CZO) publishes a list of them, `CAs.json`, which signing programs carry. This crate reads it. The list itself isn't part of it: the program brings its own.

- Package: <https://segments.rs/s/providers>
- Targets: `//pki/providers:providers`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add providers
```

## See also

- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [cmp](https://segments.rs/s/cmp) — asking a Ukrainian provider for a key's certificate
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [iit](https://segments.rs/s/iit) — Ukraine's Key-6.dat key files
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [report](https://segments.rs/s/report) — reports about signatures, as JSON and as ETSI's XML (TS 119 102-2)
- [ukrainian](https://segments.rs/s/ukrainian) — what verify says, in Ukrainian
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
