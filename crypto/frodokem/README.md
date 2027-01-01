<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# frodokem

FrodoKEM, the "conservative" lattice KEM from plain LWE: FrodoKEM-640, -976 and -1344, each with the matrix A from AES-128 or from SHAKE128.

This is the ISO proposal of 2023-03-14 as liboqs implements it, with the salt in the ciphertext; NIST did not standardize FrodoKEM. A is n × n 16-bit entries, up to 3.6 MB, so it is never stored: each product generates it a row at a time (row i of A is AES-128 under seed_A of the blocks (i, j, 0, ...) for j = 0, 8, ..., or SHAKE128 of i ‖ seed_A). The secrets S, S', E, E', E'' come from the noise table by comparisons that are masks; decapsulation compares the re-encryption with the ciphertext and chooses between k' and the rejection value s by masks.

- Package: <https://segments.rs/s/frodokem>
- Targets: `//crypto/frodokem:frodokem`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add frodokem
```

## See also

- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [hqc](https://segments.rs/s/hqc) — the HQC post-quantum KEM
- [mlkem](https://segments.rs/s/mlkem) — ML-KEM key encapsulation (FIPS 203)
- [fndsa](https://segments.rs/s/fndsa) — FN-DSA (Falcon) signatures
- [lms](https://segments.rs/s/lms) — LMS and HSS signatures (RFC 8554)
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [mtl](https://segments.rs/s/mtl) — ML-DSA-44 signatures in Merkle tree ladders
- [slhdsa](https://segments.rs/s/slhdsa) — SLH-DSA signatures (FIPS 205)
- [xmss](https://segments.rs/s/xmss) — XMSS signatures (RFC 8391)
