<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tls_vouch

Lets the trust bundle judge the server of a TLS connection.

A client of `//tls/client` that was made by `Client::asking` checks only that the server has the key of the certificate that it shows, and then asks its caller. `judge` puts that question to a bundle of `//trust/bundle`: whether one of its authorities for websites vouches now for that certificate and this host name, through the other certificates that the server sent, by the bundle's own rules on what an authority may vouch for and on what is blocked. If one does, the client is told to believe the server, and the connection is open.

- Package: <https://segments.rs/s/tls_vouch>
- Targets: `//tls/vouch:tls_vouch`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tls_vouch
```

## See also

- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [keyholderd](https://segments.rs/s/keyholderd) — signs for TLS servers, which then have no key
- [tls_clients](https://segments.rs/s/tls_clients) — which clients a mutual-TLS server lets in
- [tls_identity](https://segments.rs/s/tls_identity) — TLS keys and certificate chains from PEM files
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
- [tls_keyholder](https://segments.rs/s/tls_keyholder) — TLS signatures from a process that has the key
- [tls_schedule](https://segments.rs/s/tls_schedule) — the TLS 1.3 key schedule
- [tls_wire](https://segments.rs/s/tls_wire) — TLS 1.3 handshake messages
