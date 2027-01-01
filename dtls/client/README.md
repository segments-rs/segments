<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dtls_client

A DTLS 1.3 client (RFC 9147), sans IO, for the same profile as `dtls/server`: TLS_CHACHA20_POLY1305_SHA256, x25519, and a server whose leaf key is P-256, its chain leading to a trust anchor (a private CA's certificate, or the pinned GTS roots) and naming the host.

No resumption, no 0-RTT, no client certificate; connection IDs if `offer_cid` offers them and the server answers. The randomness and the times come in as arguments, so tests predict every byte. `start` queues the ClientHello; `datagram` gives the datagrams to send, one per call; `receive` takes one record of a datagram at a time; `poll` resends on the timer (section 5.8); `send`, `close` and `update_keys` seal data, close_notify and a KeyUpdate.

- Package: <https://segments.rs/s/dtls_client>
- Specs: [RFC 9147](https://qed.re/rfc/#9147), [RFC 5764](https://qed.re/rfc/#5764), [RFC 7250](https://qed.re/rfc/#7250), [RFC 7714](https://qed.re/rfc/#7714), [RFC 8446](https://qed.re/rfc/#8446), [RFC 9146](https://qed.re/rfc/#9146)
- Targets: `//dtls/client:dtls_client`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dtls_client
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
- [dtls_server](https://segments.rs/s/dtls_server) — a DTLS 1.3 server (RFC 9147)
- [dtls_pair](https://segments.rs/s/dtls_pair) — a DTLS 1.3 client and server test
- [srtp](https://segments.rs/s/srtp) — SRTP and SRTCP (RFC 3711)
- [dtls_tunnel](https://segments.rs/s/dtls_tunnel) — IP tunnel frames over DTLS 1.3
