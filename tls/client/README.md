<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tls_client

A TLS 1.3 client (RFC 8446), sans IO: `start` writes the ClientHello, and `receive` takes the server's records one at a time and says what to write back, what plaintext arrived, or that the connection is over.

The first profile, made for the ACME program: TLS_CHACHA20_POLY1305_SHA256, the groups X25519MLKEM768 and x25519 (a share for each), and a server whose leaf key is P-256 (ecdsa_secp256r1_sha256), P-384 (ecdsa_secp384r1_sha384) or RSA of 2048 to 4096 bits (rsa_pss_rsae_sha256, _sha384 or _sha512), its chain leading to a pinned GTS root, R1 to R4 (`x509`). No resumption, no 0-RTT, no client certificate. The randomness and the time come in as arguments, so a test can replay a real exchange byte for byte.

- Package: <https://segments.rs/s/tls_client>
- Specs: [RFC 6066](https://qed.re/rfc/#6066), [RFC 7301](https://qed.re/rfc/#7301), [RFC 8446](https://qed.re/rfc/#8446), [RFC 8915](https://qed.re/rfc/#8915), [RFC 10024](https://qed.re/rfc/#10024)
- Targets: `//tls/client:tls_client`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tls_client
```

## See also

- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [chacha20poly1305](https://segments.rs/s/chacha20poly1305) — ChaCha20-Poly1305 AEAD (RFC 8439)
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [mlkem](https://segments.rs/s/mlkem) — ML-KEM key encapsulation (FIPS 203)
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [p384](https://segments.rs/s/p384) — P-384 ECDSA and ECDH
- [p521](https://segments.rs/s/p521) — P-521 ECDSA and ECDH
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [x25519](https://segments.rs/s/x25519) — X25519 key exchange (RFC 7748)
- [x448](https://segments.rs/s/x448) — X448 key exchange (RFC 7748)
- [tls_schedule](https://segments.rs/s/tls_schedule) — the TLS 1.3 key schedule
- [x509](https://segments.rs/s/x509) — X.509 certificate checking (RFC 5280)
