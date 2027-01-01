<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# p384

ECDH and ECDSA on P-384 (FIPS 186-5, SP 800-56A).

Public keys and shared secrets are for TLS 1.3's `secp384r1` group and the `SecP384r1MLKEM1024` hybrid. Verification (FIPS 186-5 section 6.4.2) is for certificates signed by P-384 keys, such as GTS Root R3 and R4, and for ecdsa_secp384r1_sha384. Signing, with RFC 6979's deterministic nonces, is for documents.

- Package: <https://segments.rs/s/p384>
- Specs: [RFC 6979](https://qed.re/rfc/#6979), [FIPS 186-5](https://qed.re/nist/#fips-186-5), [SP 800-56A](https://qed.re/nist/#sp-800-56a)
- Targets: `//crypto/p384:p384`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add p384
```

## See also

- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [p521](https://segments.rs/s/p521) — P-521 ECDSA and ECDH
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [carried](https://segments.rs/s/carried) — the trust bundle itself, for programs to carry
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
