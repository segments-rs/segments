<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dtls_record

DTLS 1.3's record layer (RFC 9147 section 4), sans IO, for TLS_CHACHA20_POLY1305_SHA256.

A datagram holds records one after another. An unprotected record (epoch 0: ClientHello, ServerHello, HelloRetryRequest, and their alerts and ACKs) is a DTLSPlaintext, with a 13-byte header. A protected one has the unified header: a first byte `001CSLEE` (connection ID present, 16-bit sequence number, length present, the epoch's low two bits), the connection ID, the sequence number's low 8 or 16 bits, encrypted, and the length.

- Package: <https://segments.rs/s/dtls_record>
- Specs: [RFC 9147](https://qed.re/rfc/#9147), [RFC 9146](https://qed.re/rfc/#9146)
- Targets: `//dtls/record:dtls_record`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dtls_record
```

## See also

- [replay_window](https://segments.rs/s/replay_window) — which packet numbers are new, for DTLS, SRTP and IPsec
- [chacha20poly1305](https://segments.rs/s/chacha20poly1305) — ChaCha20-Poly1305 AEAD (RFC 8439)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [tls_schedule](https://segments.rs/s/tls_schedule) — the TLS 1.3 key schedule
- [dtls_client](https://segments.rs/s/dtls_client) — a DTLS 1.3 client (RFC 9147)
- [dtls_handshake](https://segments.rs/s/dtls_handshake) — DTLS 1.3 handshake transport
- [dtls_server](https://segments.rs/s/dtls_server) — a DTLS 1.3 server (RFC 9147)
- [dtls_identity](https://segments.rs/s/dtls_identity) — DTLS 1.3 peer authentication
- [dtls_pair](https://segments.rs/s/dtls_pair) — a DTLS 1.3 client and server test
- [dtls_tunnel](https://segments.rs/s/dtls_tunnel) — IP tunnel frames over DTLS 1.3
- [rattle_dtls_echo](https://segments.rs/s/rattle_dtls_echo) — a DTLS 1.3 echo server
- [srtp](https://segments.rs/s/srtp) — SRTP and SRTCP (RFC 3711)
