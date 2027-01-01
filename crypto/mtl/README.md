<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# mtl

ML-DSA-44 signatures in Merkle tree ladder mode with cSHAKE128, as DNSSEC's algorithm 19 has them (draft-kaizer-dnsop-ml-dsa-mtl-dnssec-07, draft-harvey-cfrg-mtl-mode-09).

A signer hashes many messages into trees and signs the trees' tops, the ladder. A signature has the hashes that lead from the message to one of the ladder's rungs, and then the ladder with its ML-DSA signature. A DNS server may leave the ladder out where an earlier signature of the same answer has it.

- Package: <https://segments.rs/s/mtl>
- Targets: `//crypto/mtl:mtl`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add mtl
```

## See also

- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [fndsa](https://segments.rs/s/fndsa) — FN-DSA (Falcon) signatures
- [lms](https://segments.rs/s/lms) — LMS and HSS signatures (RFC 8554)
- [slhdsa](https://segments.rs/s/slhdsa) — SLH-DSA signatures (FIPS 205)
- [frodokem](https://segments.rs/s/frodokem) — FrodoKEM post-quantum key exchange
- [hqc](https://segments.rs/s/hqc) — the HQC post-quantum KEM
- [mlkem](https://segments.rs/s/mlkem) — ML-KEM key encapsulation (FIPS 203)
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [dsa](https://segments.rs/s/dsa) — DSA signatures, checked only (FIPS 186-4)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
