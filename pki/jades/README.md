<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# jades

Reads and makes signatures in JSON: JWS (RFC 7515) with the headers of JAdES (ETSI TS 119 182-1).

**The payload is what was signed, and nothing else in the file is.** So whoever reads another member of the JSON around it reads something that anybody can have put there. - A header that has a member twice is refused, since two programs could read two different ones.

- Package: <https://segments.rs/s/jades>
- Specs: [RFC 3161](https://qed.re/rfc/#3161), [RFC 4648](https://qed.re/rfc/#4648), [RFC 7515](https://qed.re/rfc/#7515), [RFC 7518](https://qed.re/rfc/#7518), [RFC 7797](https://qed.re/rfc/#7797), [RFC 8037](https://qed.re/rfc/#8037), [RFC 8785](https://qed.re/rfc/#8785), [RFC 9864](https://qed.re/rfc/#9864)
- Targets: `//pki/jades:jades`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add jades
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [tsp](https://segments.rs/s/tsp) — time stamps (RFC 3161)
- [xades](https://segments.rs/s/xades) — XAdES signatures in XML, all levels (EN 319 132)
