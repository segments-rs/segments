<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# bundle

The trust bundle: which authority may vouch for what, under which country's rules, between which dates and within which limits; where the official lists are; who recognises what; and which authorities and certificates are blocked, and why.

**An authority does nothing until a row grants it a purpose.** Proved about every answer: the row is of the regime that was asked for, if one was, and grants the purpose that was asked, at that time, and its key was confirmed by two sources; no certificate of the chain, and not the authority either, has a hash that is blocked for this purpose at that time; and no row for documents grants anything for websites, nor the reverse.

- Package: <https://segments.rs/s/bundle>
- Targets: `//trust/bundle:bundle`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add bundle
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [national](https://segments.rs/s/national) — signatures of countries with algorithms of their own
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [x509](https://segments.rs/s/x509) — X.509 certificate checking (RFC 5280)
- [trust](https://segments.rs/s/trust) — a program that shows, explains and compares trust bundles
- [trustlists](https://segments.rs/s/trustlists) — checks countries' official lists and keeps the newest good ones
- [trustupdate](https://segments.rs/s/trustupdate) — a program that takes signed updates of the trust bundle
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
