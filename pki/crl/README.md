<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# crl

Certificate revocation lists (RFC 5280 section 5).

An authority signs a list of the certificates that it took back, and says until when the list is good. `read` takes one apart, `covers` says whether it can answer for a certificate at all, and `find` what it says. **Three things can make a list say nothing about a certificate:** it is of another authority, it is only for some kinds of certificates or some reasons, or it is a delta, which only has the changes since another list.

- Package: <https://segments.rs/s/crl>
- Specs: [RFC 5280](https://qed.re/rfc/#5280)
- Targets: `//pki/crl:crl`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add crl
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [ocsp](https://segments.rs/s/ocsp) — certificate status questions and answers (RFC 6960)
- [tsl](https://segments.rs/s/tsl) — trusted lists of the EU and other countries (TS 119 612)
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [qualified](https://segments.rs/s/qualified) — whether a certificate was a qualified one, by a trusted list (TS 119 615)
- [revocation](https://segments.rs/s/revocation) — whether a certificate was taken back
- [trustlists](https://segments.rs/s/trustlists) — checks countries' official lists and keeps the newest good ones
