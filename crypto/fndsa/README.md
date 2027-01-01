<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# fndsa

FN-DSA / Falcon: Falcon-512 and Falcon-1024, each with compressed signatures (variable length, at most 752 or 1462 bytes) or padded ones (always 666 or 1280 bytes).

Key generation from a 48-byte seed, signing from 88 random bytes (a 40-byte nonce and a 48-byte seed), and verification, all with the keys and signatures of liboqs. FIPS 206, which is to standardize FN-DSA, has not been published, not even as a draft.

- Package: <https://segments.rs/s/fndsa>
- Targets: `//crypto/fndsa:fndsa`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add fndsa
```

## See also

- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [lms](https://segments.rs/s/lms) — LMS and HSS signatures (RFC 8554)
- [slhdsa](https://segments.rs/s/slhdsa) — SLH-DSA signatures (FIPS 205)
- [mtl](https://segments.rs/s/mtl) — ML-DSA-44 signatures in Merkle tree ladders
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [frodokem](https://segments.rs/s/frodokem) — FrodoKEM post-quantum key exchange
- [hqc](https://segments.rs/s/hqc) — the HQC post-quantum KEM
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [mlkem](https://segments.rs/s/mlkem) — ML-KEM key encapsulation (FIPS 203)
