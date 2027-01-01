<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ofd

Signatures in OFD files (GB/T 33190), China's format for documents with fixed pages, such as its electronic invoices.

An OFD file is a ZIP file, which `asic::Container` unpacks. Each signature in it has a description in XML, which lists files with their hashes, and a value over that description. So a signature is right if its value is right and every listed file is: There are three kinds of value.

- Package: <https://segments.rs/s/ofd>
- Targets: `//pki/ofd:ofd`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ofd
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [national](https://segments.rs/s/national) — signatures of countries with algorithms of their own
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [xades](https://segments.rs/s/xades) — XAdES signatures in XML, all levels (EN 319 132)
- [sm2](https://segments.rs/s/sm2) — SM2 signatures
- [verify](https://segments.rs/s/verify) — a checker of signed documents, .p7s and .p7m
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
