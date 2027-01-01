<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ocsp

Asking an authority about one certificate (OCSP, RFC 6960).

`request` writes the question, which a program sends to the address in the certificate, and `read` takes the answer apart. **An answer is worth nothing until its signer is checked:** `revocation` does that. This crate only says what it says.

- Package: <https://segments.rs/s/ocsp>
- Specs: [RFC 6960](https://qed.re/rfc/#6960), [RFC 8954](https://qed.re/rfc/#8954), [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//pki/ocsp:ocsp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ocsp
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [revocation](https://segments.rs/s/revocation) — whether a certificate was taken back
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [cmp](https://segments.rs/s/cmp) — asking a Ukrainian provider for a key's certificate
