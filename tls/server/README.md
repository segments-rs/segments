<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tls_server

A TLS 1.3 server (RFC 8446), and TLS 1.2 (RFC 5246) for clients that don't speak TLS 1.3, sans IO: the caller reads one record at a time from the socket and hands it to `receive`, which says what to write back, what plaintext arrived, or that the connection is over.

One profile: TLS_CHACHA20_POLY1305_SHA256, or TLS_AES_128_GCM_SHA256 for a client that offers only that, or TLS_AES_256_GCM_SHA384 (CNSA 2.0's suite, with the SHA-384 schedule) for a client that offers neither; X25519MLKEM768, SecP256r1MLKEM768, MLKEM1024 (CNSA 2.0's, ML-KEM alone), the ML-KEM-1024 hybrids SecP384r1MLKEM1024, MLKEM1024X448 and SecP521r1MLKEM1024, x25519 or secp256r1, in that order; an ecdsa_secp256r1_sha256 certificate, or (from `receive_with`) an mldsa87 one for a client that lists mldsa87 and not ECDSA, as hermes serves its private CNSA chain; no resumption and no 0-RTT.

- Package: <https://segments.rs/s/tls_server>
- Specs: [RFC 5246](https://qed.re/rfc/#5246), [RFC 5288](https://qed.re/rfc/#5288), [RFC 5746](https://qed.re/rfc/#5746), [RFC 7301](https://qed.re/rfc/#7301), [RFC 7507](https://qed.re/rfc/#7507), [RFC 7627](https://qed.re/rfc/#7627), [RFC 7748](https://qed.re/rfc/#7748), [RFC 7905](https://qed.re/rfc/#7905), [RFC 8422](https://qed.re/rfc/#8422), [RFC 8446](https://qed.re/rfc/#8446), [RFC 8915](https://qed.re/rfc/#8915), [RFC 10024](https://qed.re/rfc/#10024), [FIPS 204](https://qed.re/nist/#fips-204)
- Targets: `//tls/server:tls_server`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tls_server
```

## See also

- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [chacha20poly1305](https://segments.rs/s/chacha20poly1305) — ChaCha20-Poly1305 AEAD (RFC 8439)
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [mlkem](https://segments.rs/s/mlkem) — ML-KEM key encapsulation (FIPS 203)
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [p384](https://segments.rs/s/p384) — P-384 ECDSA and ECDH
- [p521](https://segments.rs/s/p521) — P-521 ECDSA and ECDH
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [x25519](https://segments.rs/s/x25519) — X25519 key exchange (RFC 7748)
- [x448](https://segments.rs/s/x448) — X448 key exchange (RFC 7748)
- [tls_clients](https://segments.rs/s/tls_clients) — which clients a mutual-TLS server lets in
- [tls_schedule](https://segments.rs/s/tls_schedule) — the TLS 1.3 key schedule
- [tls_wire](https://segments.rs/s/tls_wire) — TLS 1.3 handshake messages
- [x509](https://segments.rs/s/x509) — X.509 certificate checking (RFC 5280)
