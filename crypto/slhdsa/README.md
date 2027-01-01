<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# slhdsa

SLH-DSA (FIPS 205): stateless hash-based signatures, all twelve parameter sets, SHA2 and SHAKE, small (s) and fast (f), at 128, 192 and 256 bits.

Key generation from seeds, pure signing with a context string, deterministic or hedged, and verification. FIPS 205 builds each XMSS tree and each FORS tree recursively (xmss_node, fors_node) and recomputes the tree for every node of an authentication path. Here a tree is computed once, left to right, keeping a stack of at most 15 nodes (treehash): the stack yields the tree's root, and the authentication path of one leaf is caught as its nodes appear.

- Package: <https://segments.rs/s/slhdsa>
- Specs: [FIPS 205](https://qed.re/nist/#fips-205)
- Targets: `//crypto/slhdsa:slhdsa`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add slhdsa
```

## See also

- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [fndsa](https://segments.rs/s/fndsa) — FN-DSA (Falcon) signatures
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [lms](https://segments.rs/s/lms) — LMS and HSS signatures (RFC 8554)
- [mtl](https://segments.rs/s/mtl) — ML-DSA-44 signatures in Merkle tree ladders
- [frodokem](https://segments.rs/s/frodokem) — FrodoKEM post-quantum key exchange
- [hqc](https://segments.rs/s/hqc) — the HQC post-quantum KEM
- [mlkem](https://segments.rs/s/mlkem) — ML-KEM key encapsulation (FIPS 203)
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
