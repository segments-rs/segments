<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tsl

Trusted lists (ETSI TS 119 612): a country's own statement of whose certificates and time stamps it vouches for, since when, and what for.

The EU has one for each member state, and a list of those lists. Ukraine has three. **A list is only as good as the way to its signer.**

- Package: <https://segments.rs/s/tsl>
- Specs: [ETSI TS 119 612](https://qed.re/etsi/#ts-119-612)
- Targets: `//pki/tsl:tsl`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tsl
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [oid](https://segments.rs/s/oid) — object identifier names with their sources
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [xades](https://segments.rs/s/xades) — XAdES signatures in XML, all levels (EN 319 132)
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
- [qualified](https://segments.rs/s/qualified) — whether a certificate was a qualified one, by a trusted list (TS 119 615)
