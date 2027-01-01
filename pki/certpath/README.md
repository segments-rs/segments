<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# certpath

Whether a certificate leads to an authority that you trust (RFC 5280 section 6).

`find` looks for the certificates in between among those that you have, tries every way that there is, and checks all of a way before it takes it. **What is proved:** the `links` of a `Path`, which are what was noted of each certificate, say that all were valid at the time that you asked about and were found to be signed by the next one, and that all but the first belong to authorities that may sign certificates and have no more authorities under them than they allow. `specs/Path.antt` says so, and a `Path` can't be made otherwise.

- Package: <https://segments.rs/s/certpath>
- Specs: [RFC 5280](https://qed.re/rfc/#5280), [RFC 9598](https://qed.re/rfc/#9598), [RFC 9618](https://qed.re/rfc/#9618)
- Targets: `//pki/certpath:certpath`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add certpath
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [x509](https://segments.rs/s/x509) — X.509 certificate checking (RFC 5280)
- [carried](https://segments.rs/s/carried) — the trust bundle itself, for programs to carry
- [trustlists](https://segments.rs/s/trustlists) — checks countries' official lists and keeps the newest good ones
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [qualified](https://segments.rs/s/qualified) — whether a certificate was a qualified one, by a trusted list (TS 119 615)
- [revocation](https://segments.rs/s/revocation) — whether a certificate was taken back
- [trust](https://segments.rs/s/trust) — a program that shows, explains and compares trust bundles
- [trustupdate](https://segments.rs/s/trustupdate) — a program that takes signed updates of the trust bundle
