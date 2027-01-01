<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tls_schedule

The TLS 1.3 key schedule (RFC 8446 section 7) for SHA-256 cipher suites: the secrets, HKDF-Expand-Label, traffic keys, Finished values and per-record nonces.

No IO and no state: each step is a function of the one before and of a transcript hash. `sha384` has the same schedule for TLS_AES_256_GCM_SHA384.

- Package: <https://segments.rs/s/tls_schedule>
- Specs: [RFC 8446](https://qed.re/rfc/#8446), [RFC 8448](https://qed.re/rfc/#8448), [RFC 9147](https://qed.re/rfc/#9147)
- Targets: `//tls/schedule:tls_schedule`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tls_schedule
```

## See also

- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [tls_keyholder](https://segments.rs/s/tls_keyholder) — TLS signatures from a process that has the key
- [tls_wire](https://segments.rs/s/tls_wire) — TLS 1.3 handshake messages
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
- [keyholderd](https://segments.rs/s/keyholderd) — signs for TLS servers, which then have no key
- [tls_clients](https://segments.rs/s/tls_clients) — which clients a mutual-TLS server lets in
- [tls_vouch](https://segments.rs/s/tls_vouch) — lets the trust bundle judge the server of a TLS connection
- [tls_identity](https://segments.rs/s/tls_identity) — TLS keys and certificate chains from PEM files
