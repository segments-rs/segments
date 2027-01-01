<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# quic_client

A QUIC client connection, version 1 or 2 (RFC 9000, RFC 9001, RFC 9002, RFC 9369), sans IO: datagrams in, datagrams and stream data out.

TLS 1.3 with ChaCha20-Poly1305 or AES-128-GCM, x25519, and a server whose leaf key is P-256, its chain leading to a trust anchor (a private CA's certificate, or the pinned GTS roots) and naming the host. The randomness and the times come in as arguments, so tests predict every byte. Times are microseconds from any start.

- Package: <https://segments.rs/s/quic_client>
- Specs: [RFC 8446](https://qed.re/rfc/#8446), [RFC 9000](https://qed.re/rfc/#9000), [RFC 9001](https://qed.re/rfc/#9001), [RFC 9002](https://qed.re/rfc/#9002), [RFC 9221](https://qed.re/rfc/#9221), [RFC 9368](https://qed.re/rfc/#9368), [RFC 9369](https://qed.re/rfc/#9369)
- Targets: `//quic/client:quic_client`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add quic_client
```

## See also

- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [x25519](https://segments.rs/s/x25519) — X25519 key exchange (RFC 7748)
- [dtls_identity](https://segments.rs/s/dtls_identity) — DTLS 1.3 peer authentication
- [quic_frame](https://segments.rs/s/quic_frame) — QUIC frames (RFC 9000)
- [quic_packet](https://segments.rs/s/quic_packet) — QUIC packets (RFC 9000, RFC 9001)
- [quic_recovery](https://segments.rs/s/quic_recovery) — QUIC loss recovery (RFC 9002)
- [quic_server](https://segments.rs/s/quic_server) — a QUIC server connection (RFC 9000)
- [quic_stream](https://segments.rs/s/quic_stream) — QUIC streams (RFC 9000)
- [tls_schedule](https://segments.rs/s/tls_schedule) — the TLS 1.3 key schedule
- [tls_wire](https://segments.rs/s/tls_wire) — TLS 1.3 handshake messages
- [quic_pair](https://segments.rs/s/quic_pair) — a QUIC client and server test
