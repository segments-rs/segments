<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# chacha20poly1305

ChaCha20, Poly1305 and the AEAD built from them (RFC 8439), as TLS 1.3's `TLS_CHACHA20_POLY1305_SHA256` uses them.

Long texts go through eight blocks of ChaCha20 at once, in `Simd` vectors, which a release build (`o3 = True`) turns into AVX2; Poly1305 keeps its numbers in limbs of 44, 44 and 42 bits, with 128-bit products (docs/QUIC_SPEED.md, F4). There is no branch or index that depends on a key, a nonce or the data. The arithmetic is written with wrapping operations, so no proof has to carry the bounds that keep it exact, and the tests check the results: against RFC 8439, against OpenSSL at every length up to 1,500, and against plain versions of both kept there.

- Package: <https://segments.rs/s/chacha20poly1305>
- Specs: [RFC 8439](https://qed.re/rfc/#8439)
- Targets: `//crypto/chacha:chacha20poly1305`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add chacha20poly1305
```

## See also

- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [siv](https://segments.rs/s/siv) — AES-SIV, encryption that survives a repeated nonce
