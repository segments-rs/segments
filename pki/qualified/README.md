<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# qualified

Whether a certificate, a signature or a time stamp is "qualified", by a country's official list.

These are the steps of ETSI TS 119 615 V1.4.1, clauses 4.3 to 4.7. **A certificate has to be qualified twice:** when it was issued, and when it signed. What it says of itself doesn't make it so: the list has to have its authority as one for qualified certificates of this kind.

- Package: <https://segments.rs/s/qualified>
- Targets: `//pki/qualified:qualified`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add qualified
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [tsl](https://segments.rs/s/tsl) — trusted lists of the EU and other countries (TS 119 612)
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [trustlists](https://segments.rs/s/trustlists) — checks countries' official lists and keeps the newest good ones
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [trust](https://segments.rs/s/trust) — a program that shows, explains and compares trust bundles
- [trustupdate](https://segments.rs/s/trustupdate) — a program that takes signed updates of the trust bundle
