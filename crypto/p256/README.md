<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# p256

ECDSA signing on P-256 (FIPS 186-5) with deterministic nonces (RFC 6979), as TLS 1.3's `ecdsa_secp256r1_sha256` uses it, and ECDH (SP 800-56A), for the `SecP256r1MLKEM768` hybrid.

Numbers are four 64-bit limbs in Montgomery form, multiplied with `carrying_mul_add`. Points are projective, and sums and doublings use the complete formulas of Renes, Costello and Batina (2016, Algorithms 4 and 6), which have no exceptional case. A multiple of the generator takes 64 sums of precomputed points, and a multiple of another point takes four bits of the number at a time.

- Package: <https://segments.rs/s/p256>
- Specs: [RFC 6979](https://qed.re/rfc/#6979), [FIPS 186-5](https://qed.re/nist/#fips-186-5), [SP 800-56A](https://qed.re/nist/#sp-800-56a)
- Targets: `//crypto/p256:p256`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add p256
```

## See also

- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [p384](https://segments.rs/s/p384) — P-384 ECDSA and ECDH
- [p521](https://segments.rs/s/p521) — P-521 ECDSA and ECDH
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [cmp](https://segments.rs/s/cmp) — asking a Ukrainian provider for a key's certificate
- [contents](https://segments.rs/s/contents) — what is found in a key file
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [enveloped](https://segments.rs/s/enveloped) — encrypted messages (CMS, RFC 5652 and 5083), Ukraine's format too
- [iit](https://segments.rs/s/iit) — Ukraine's Key-6.dat key files
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [pbes](https://segments.rs/s/pbes) — encryption with a password in key files
