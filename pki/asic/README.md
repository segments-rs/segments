<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# asic

Containers: a ZIP file with documents, and signatures over them beside.

This is ASiC (ETSI EN 319 162-1), which the files `.asice`, `.sce`, `.asics`, `.scs` and Estonia's and Latvia's `.bdoc` and `.edoc` are. **A document in a container isn't signed because it is there.** Anybody can put another file next to the signed ones, or an empty signature next to a file.

- Package: <https://segments.rs/s/asic>
- Specs: [RFC 4998](https://qed.re/rfc/#4998), [RFC 6283](https://qed.re/rfc/#6283), [ETSI EN 319 162-1](https://qed.re/etsi/#en-319-162-1)
- Targets: `//pki/asic:asic`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add asic
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [undeflate](https://segments.rs/s/undeflate) — a DEFLATE and zlib reader for programs with an allowlist (RFC 1950, 1951)
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [xades](https://segments.rs/s/xades) — XAdES signatures in XML, all levels (EN 319 132)
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [parts](https://segments.rs/s/parts) — splitting files into their PEM and DER parts
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
