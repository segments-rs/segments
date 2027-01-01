<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# aes

AES-128, AES-192 and AES-256 (FIPS 197) and AES-GCM (NIST SP 800-38D) with 96-bit nonces and 128-bit tags, for TLS 1.3's `TLS_AES_128_GCM_SHA256` and `TLS_AES_256_GCM_SHA384`, and the single-block encryption QUIC's header protection uses.

For key files and encrypted documents there are CBC with padding, and key wrap (RFC 3394). `encrypt_four` is for the way in which encrypted ZIP files count. **Only GCM shows whether somebody changed the data.**

- Package: <https://segments.rs/s/aes>
- Specs: [FIPS 197](https://qed.re/nist/#fips-197), [RFC 3394](https://qed.re/rfc/#3394), [SP 800-38D](https://qed.re/nist/#sp-800-38d)
- Targets: `//crypto/aes:aes`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add aes
```

## See also

- [padding](https://segments.rs/s/padding) — PKCS#7 padding for block ciphers
- [chacha20poly1305](https://segments.rs/s/chacha20poly1305) — ChaCha20-Poly1305 AEAD (RFC 8439)
- [siv](https://segments.rs/s/siv) — AES-SIV, encryption that survives a repeated nonce
- [aria](https://segments.rs/s/aria) — the ARIA cipher (KS X 1213)
- [belt](https://segments.rs/s/belt) — the BelT cipher and hash (STB 34.101.31)
- [camellia](https://segments.rs/s/camellia) — the Camellia cipher (RFC 3713)
- [ciphers](https://segments.rs/s/ciphers) — block ciphers by their names, in the usual modes
- [des](https://segments.rs/s/des) — Triple DES decryption for old files
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [gost3412](https://segments.rs/s/gost3412) — the ciphers Kuznyechik and Magma (GOST R 34.12-2015)
- [hight](https://segments.rs/s/hight) — the HIGHT cipher (ISO/IEC 18033-3)
- [kalyna](https://segments.rs/s/kalyna) — the Kalyna cipher (DSTU 7624:2014)
