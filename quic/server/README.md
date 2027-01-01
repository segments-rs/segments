<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# quic_server

A QUIC server connection, version 1 or 2 (RFC 9000, RFC 9001, RFC 9002, RFC 9369), sans IO, over `quic_packet`, `quic_frame`, `quic_stream` and `quic_recovery`, with TLS 1.3 from `tls_wire` and `tls_schedule`.

Before a connection exists, `screen::reply` and `screen::admit` judge a datagram without keeping anything: Version Negotiation, a Retry, an admission, or nothing. `Conn::new` then takes the admission, and `receive`, `datagram`, `poll` and `deadline` run the connection; times are microseconds. The profile: TLS_CHACHA20_POLY1305_SHA256 for Handshake and 1-RTT packets (Initial packets are AES-128-GCM, as RFC 9001 fixes them), x25519 (a client that sent no x25519 share is refused; there is no HelloRetryRequest), an ECDSA P-256 certificate, one ALPN protocol, no 0-RTT and no session tickets.

- Package: <https://segments.rs/s/quic_server>
- Specs: [RFC 9000](https://qed.re/rfc/#9000), [RFC 8446](https://qed.re/rfc/#8446), [RFC 8701](https://qed.re/rfc/#8701), [RFC 8899](https://qed.re/rfc/#8899), [RFC 9001](https://qed.re/rfc/#9001), [RFC 9002](https://qed.re/rfc/#9002), [RFC 9114](https://qed.re/rfc/#9114), [RFC 9221](https://qed.re/rfc/#9221), [RFC 9368](https://qed.re/rfc/#9368), [RFC 9369](https://qed.re/rfc/#9369)
- Targets: `//quic/server:quic_server`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add quic_server
```

## See also

- [chacha20poly1305](https://segments.rs/s/chacha20poly1305) — ChaCha20-Poly1305 AEAD (RFC 8439)
- [mlkem](https://segments.rs/s/mlkem) — ML-KEM key encapsulation (FIPS 203)
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [x25519](https://segments.rs/s/x25519) — X25519 key exchange (RFC 7748)
- [quic_bbr](https://segments.rs/s/quic_bbr) — BBR congestion control (draft-ietf-ccwg-bbr)
- [quic_body](https://segments.rs/s/quic_body) — file data for QUIC streams
- [quic_frame](https://segments.rs/s/quic_frame) — QUIC frames (RFC 9000)
- [quic_packet](https://segments.rs/s/quic_packet) — QUIC packets (RFC 9000, RFC 9001)
- [quic_recovery](https://segments.rs/s/quic_recovery) — QUIC loss recovery (RFC 9002)
- [quic_stream](https://segments.rs/s/quic_stream) — QUIC streams (RFC 9000)
- [tls_schedule](https://segments.rs/s/tls_schedule) — the TLS 1.3 key schedule
- [tls_wire](https://segments.rs/s/tls_wire) — TLS 1.3 handshake messages
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
