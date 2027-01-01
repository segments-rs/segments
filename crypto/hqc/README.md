<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# hqc

HQC, the code-based KEM NIST selected in March 2025 as a second KEM beside ML-KEM: HQC-1, HQC-3 and HQC-5.

FIPS 207 is not yet published, so this follows the reference implementation v5.1.0 that liboqs ships (pqc-hqc) and reproduces liboqs's keys, ciphertexts and shared secrets byte for byte. The decapsulation key is the 32-byte seed seed_kem, from which decapsulation re-derives the PKE key pair and the rejection value σ each time. Vectors of F_2[X]/(X^n - 1) are little-endian 64-bit words.

- Package: <https://segments.rs/s/hqc>
- Targets: `//crypto/hqc:hqc`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add hqc
```

## See also

- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [frodokem](https://segments.rs/s/frodokem) — FrodoKEM post-quantum key exchange
- [mlkem](https://segments.rs/s/mlkem) — ML-KEM key encapsulation (FIPS 203)
- [lms](https://segments.rs/s/lms) — LMS and HSS signatures (RFC 8554)
- [fndsa](https://segments.rs/s/fndsa) — FN-DSA (Falcon) signatures
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [mtl](https://segments.rs/s/mtl) — ML-DSA-44 signatures in Merkle tree ladders
- [slhdsa](https://segments.rs/s/slhdsa) — SLH-DSA signatures (FIPS 205)
- [xmss](https://segments.rs/s/xmss) — XMSS signatures (RFC 8391)
