<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dtls_server

A DTLS 1.3 server (RFC 9147), sans IO, for the HTTPS server's profile: TLS_CHACHA20_POLY1305_SHA256, x25519 and an ecdsa_secp256r1_sha256 certificate; no resumption, no 0-RTT.

Connection IDs (RFC 9146, RFC 9147 section 9) when the client offers them and `set_cid` gave the server one; `newest` and `probe` let the caller follow a client to a new address (RFC 9146 section 6). - `screen` answers a datagram from an address with no connection, keeping nothing (section 5.1): a ClientHello without a valid cookie gets a HelloRetryRequest carrying one (and asking for an x25519 share if it had none); one with a valid cookie is admitted, and only then does a `Server` exist for it.

- Package: <https://segments.rs/s/dtls_server>
- Specs: [RFC 9147](https://qed.re/rfc/#9147), [RFC 5764](https://qed.re/rfc/#5764), [RFC 7250](https://qed.re/rfc/#7250), [RFC 7301](https://qed.re/rfc/#7301), [RFC 7714](https://qed.re/rfc/#7714), [RFC 8446](https://qed.re/rfc/#8446), [RFC 9146](https://qed.re/rfc/#9146)
- Targets: `//dtls/server:dtls_server`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dtls_server
```

## See also

- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [x25519](https://segments.rs/s/x25519) — X25519 key exchange (RFC 7748)
- [dtls_handshake](https://segments.rs/s/dtls_handshake) — DTLS 1.3 handshake transport
- [dtls_record](https://segments.rs/s/dtls_record) — the DTLS 1.3 record layer
- [tls_schedule](https://segments.rs/s/tls_schedule) — the TLS 1.3 key schedule
- [dtls_identity](https://segments.rs/s/dtls_identity) — DTLS 1.3 peer authentication
- [tls_wire](https://segments.rs/s/tls_wire) — TLS 1.3 handshake messages
- [dtls_client](https://segments.rs/s/dtls_client) — a DTLS 1.3 client (RFC 9147)
- [dtls_pair](https://segments.rs/s/dtls_pair) — a DTLS 1.3 client and server test
- [rattle_dtls_echo](https://segments.rs/s/rattle_dtls_echo) — a DTLS 1.3 echo server
- [dtls_tunnel](https://segments.rs/s/dtls_tunnel) — IP tunnel frames over DTLS 1.3
