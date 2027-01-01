<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tls_wire

TLS 1.3 handshake messages (RFC 8446 section 4) for one profile: TLS_CHACHA20_POLY1305_SHA256, the groups X25519MLKEM768 and SecP256r1MLKEM768 (draft-ietf-tls-ecdhe-mlkem) and x25519, and ecdsa_secp256r1_sha256, with ALPN `h2` or `http/1.1`.

The groups are preferred in that order: the first with a share in the ClientHello is chosen, and with none, a HelloRetryRequest asks for the first the client lists. `client_hello_mandatory` also takes what RFC 8446 section 9.1 makes mandatory to implement: the suite TLS_AES_128_GCM_SHA256, chosen only when the client doesn't offer ChaCha20-Poly1305, and the group secp256r1, last after x25519.

- Package: <https://segments.rs/s/tls_wire>
- Specs: [RFC 8446](https://qed.re/rfc/#8446), [RFC 8448](https://qed.re/rfc/#8448), [RFC 5246](https://qed.re/rfc/#5246), [RFC 5289](https://qed.re/rfc/#5289), [RFC 5746](https://qed.re/rfc/#5746), [RFC 7507](https://qed.re/rfc/#7507), [RFC 7627](https://qed.re/rfc/#7627), [RFC 7905](https://qed.re/rfc/#7905), [RFC 8422](https://qed.re/rfc/#8422), [RFC 8915](https://qed.re/rfc/#8915), [RFC 10024](https://qed.re/rfc/#10024)
- Targets: `//tls/wire:tls_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tls_wire
```

## See also

- [tls_keyholder](https://segments.rs/s/tls_keyholder) — TLS signatures from a process that has the key
- [tls_schedule](https://segments.rs/s/tls_schedule) — the TLS 1.3 key schedule
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
- [keyholderd](https://segments.rs/s/keyholderd) — signs for TLS servers, which then have no key
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [tls_clients](https://segments.rs/s/tls_clients) — which clients a mutual-TLS server lets in
- [tls_vouch](https://segments.rs/s/tls_vouch) — lets the trust bundle judge the server of a TLS connection
- [tls_identity](https://segments.rs/s/tls_identity) — TLS keys and certificate chains from PEM files
