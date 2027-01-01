<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# cms

Signed messages (SignedData of CMS, RFC 5652): `.p7s` files, time stamps, and the signatures inside PDF files.

**`verify` only says that a key signed the content.** Whose key it is, a path of certificates says (`certpath`). The certificates in a message are whatever its maker put there.

- Package: <https://segments.rs/s/cms>
- Specs: [RFC 2634](https://qed.re/rfc/#2634), [RFC 5035](https://qed.re/rfc/#5035), [RFC 5652](https://qed.re/rfc/#5652), [RFC 5940](https://qed.re/rfc/#5940), [RFC 6211](https://qed.re/rfc/#6211), [ITU-T X.690](https://qed.re/itu/#x.690)
- Targets: `//pki/cms:cms`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add cms
```

## See also

- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [national](https://segments.rs/s/national) — signatures of countries with algorithms of their own
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [verify](https://segments.rs/s/verify) — a checker of signed documents, .p7s and .p7m
- [sign](https://segments.rs/s/sign) — a signer for documents, .p7s
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
