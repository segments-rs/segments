<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# certificate

X.509 certificates (RFC 5280) as signed documents have them.

`read` takes one apart, with all the extensions that say what it is good for. `name` reads and compares names in any alphabet, `qualified` what a qualified certificate states about itself (ETSI EN 319 412-5), `holder` the holder's tax and company numbers, and `points` where its lists are. **Nothing here says that a certificate is genuine,** or that what it states is true: whoever made it chose every word.

- Package: <https://segments.rs/s/certificate>
- Specs: [RFC 3739](https://qed.re/rfc/#3739), [RFC 4519](https://qed.re/rfc/#4519), [RFC 5280](https://qed.re/rfc/#5280), [RFC 6960](https://qed.re/rfc/#6960), [RFC 9336](https://qed.re/rfc/#9336), [RFC 9608](https://qed.re/rfc/#9608), [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//pki/certificate:certificate`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add certificate
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [oid](https://segments.rs/s/oid) — object identifier names with their sources
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
- [text](https://segments.rs/s/text) — text for the terminal, safe with hostile names
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [cmp](https://segments.rs/s/cmp) — asking a Ukrainian provider for a key's certificate
