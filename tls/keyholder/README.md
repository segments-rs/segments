<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tls_keyholder

What a TLS server and the program that holds its private key say to each other, and which texts that program signs.

A server that never has its key can't lose it. It asks another process, `keyholderd`, for the one signature that a handshake needs, over a connection that somebody else opened for it: | Message | Bytes | |---|---| | Request | 1, the SHA-256 of the public key (32 bytes), the text to sign | | Answer | 1 and the signature, or 0 and why there is none (`Refusal`) | Each is one message on a socket that keeps messages apart (`SOCK_SEQPACKET`). There is nothing about a cipher or a hash in them: the key says how it signs, which is ECDSA over P-256 with SHA-256, or ML-DSA-87.

- Package: <https://segments.rs/s/tls_keyholder>
- Specs: [RFC 8422](https://qed.re/rfc/#8422), [RFC 8446](https://qed.re/rfc/#8446), [RFC 5915](https://qed.re/rfc/#5915), [RFC 9881](https://qed.re/rfc/#9881)
- Targets: `//tls/keyholder:tls_keyholder`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tls_keyholder
```

## See also

- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [x509](https://segments.rs/s/x509) — X.509 certificate checking (RFC 5280)
- [tls_schedule](https://segments.rs/s/tls_schedule) — the TLS 1.3 key schedule
- [tls_wire](https://segments.rs/s/tls_wire) — TLS 1.3 handshake messages
- [keyholderd](https://segments.rs/s/keyholderd) — signs for TLS servers, which then have no key
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [tls_clients](https://segments.rs/s/tls_clients) — which clients a mutual-TLS server lets in
- [tls_identity](https://segments.rs/s/tls_identity) — TLS keys and certificate chains from PEM files
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
- [tls_vouch](https://segments.rs/s/tls_vouch) — lets the trust bundle judge the server of a TLS connection
