<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# xades

Reads and makes signatures in XML: XMLDSig (W3C) with the properties of XAdES (ETSI EN 319 132).

**What was signed is what the references name, and nothing else.** A signature over an element somewhere in a document says nothing about the rest. Whoever moves the signed element to where nobody looks, and puts another one in its place, has a document with a good signature (that is called signature wrapping).

- Package: <https://segments.rs/s/xades>
- Specs: [RFC 3986](https://qed.re/rfc/#3986), [RFC 9231](https://qed.re/rfc/#9231), [ETSI EN 319 132-1](https://qed.re/etsi/#en-319-132-1)
- Targets: `//pki/xades:xades`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add xades
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [national](https://segments.rs/s/national) — signatures of countries with algorithms of their own
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [tsp](https://segments.rs/s/tsp) — time stamps (RFC 3161)
