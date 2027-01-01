<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# quic_packet

QUIC packets of versions 1 and 2 (RFC 9000 section 17, RFC 9001 section 5, RFC 9369), sans IO.

A datagram holds packets one after another: long-header packets (Initial, 0-RTT, Handshake, each with a Length), then at most one short-header packet, which runs to the datagram's end. Retry and Version Negotiation packets stand alone. A packet is read in three steps: - `parse` reads the header's unprotected fields: the form, version, connection IDs, an Initial's token, and where the packet number starts and the packet ends.

- Package: <https://segments.rs/s/quic_packet>
- Specs: [RFC 9000](https://qed.re/rfc/#9000), [RFC 9001](https://qed.re/rfc/#9001), [RFC 9369](https://qed.re/rfc/#9369)
- Targets: `//quic/packet:quic_packet`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add quic_packet
```

## See also

- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [chacha20poly1305](https://segments.rs/s/chacha20poly1305) — ChaCha20-Poly1305 AEAD (RFC 8439)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [tls_schedule](https://segments.rs/s/tls_schedule) — the TLS 1.3 key schedule
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [quic_frame](https://segments.rs/s/quic_frame) — QUIC frames (RFC 9000)
- [quic_recovery](https://segments.rs/s/quic_recovery) — QUIC loss recovery (RFC 9002)
- [quic_server](https://segments.rs/s/quic_server) — a QUIC server connection (RFC 9000)
- [quic_stream](https://segments.rs/s/quic_stream) — QUIC streams (RFC 9000)
- [quic_body](https://segments.rs/s/quic_body) — file data for QUIC streams
- [quic_client](https://segments.rs/s/quic_client) — a QUIC client connection (RFC 9000)
