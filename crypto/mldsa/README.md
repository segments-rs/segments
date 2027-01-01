<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# mldsa

ML-DSA (FIPS 204): ML-DSA-44, ML-DSA-65 and ML-DSA-87, key generation, signing and verification, in the pure form with a context string.

CNSA 2.0 names ML-DSA-87. The randomness comes in as arguments: the seed ξ of key generation and the 32 bytes `rnd` of signing (all zeros for the deterministic variant), so tests reproduce OpenSSL byte for byte. Coefficients are kept as residues in [0, q), unsigned; a signed value is its residue.

- Package: <https://segments.rs/s/mldsa>
- Specs: [FIPS 204](https://qed.re/nist/#fips-204)
- Targets: `//crypto/mldsa:mldsa`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add mldsa
```

## See also

- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [fndsa](https://segments.rs/s/fndsa) — FN-DSA (Falcon) signatures
- [lms](https://segments.rs/s/lms) — LMS and HSS signatures (RFC 8554)
- [slhdsa](https://segments.rs/s/slhdsa) — SLH-DSA signatures (FIPS 205)
- [mlkem](https://segments.rs/s/mlkem) — ML-KEM key encapsulation (FIPS 203)
- [mtl](https://segments.rs/s/mtl) — ML-DSA-44 signatures in Merkle tree ladders
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [frodokem](https://segments.rs/s/frodokem) — FrodoKEM post-quantum key exchange
- [hqc](https://segments.rs/s/hqc) — the HQC post-quantum KEM
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
