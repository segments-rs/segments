<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# lms

LMS and HSS (RFC 8554), stateful hash-based signatures, with SHA-256 and n = m = 32: LM-OTS with Winternitz parameter 1, 2, 4 or 8 (types 1 to 4), and LMS trees of height 5, 10, 15, 20 or 25 (types 5 to 9).

Verification of LMS signatures and of HSS signatures of up to 8 levels; an LMS public key and signatures from SEED and I, the private values derived as RFC 8554 appendix A does. Signing is stateful: each leaf q may sign once, ever. Nothing here can know which leaves were used, so the caller keeps the counter, persisted before a signature leaves it.

- Package: <https://segments.rs/s/lms>
- Specs: [RFC 8554](https://qed.re/rfc/#8554)
- Targets: `//crypto/lms:lms`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add lms
```

## See also

- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [fndsa](https://segments.rs/s/fndsa) — FN-DSA (Falcon) signatures
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [xmss](https://segments.rs/s/xmss) — XMSS signatures (RFC 8391)
- [hqc](https://segments.rs/s/hqc) — the HQC post-quantum KEM
- [mtl](https://segments.rs/s/mtl) — ML-DSA-44 signatures in Merkle tree ladders
- [slhdsa](https://segments.rs/s/slhdsa) — SLH-DSA signatures (FIPS 205)
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [frodokem](https://segments.rs/s/frodokem) — FrodoKEM post-quantum key exchange
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
