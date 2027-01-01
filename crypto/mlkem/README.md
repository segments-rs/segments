<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# mlkem

ML-KEM (FIPS 203): ML-KEM-512, ML-KEM-768 and ML-KEM-1024, the key-encapsulation mechanism TLS 1.3 combines with x25519 in `X25519MLKEM768` and that CNSA 2.0 names at 1024.

The randomness comes in as arguments (the seeds d and z of key generation, the message m of encapsulation), as FIPS 203's internal functions take it, so tests reproduce OpenSSL byte for byte; the caller draws them from `getrandom`. Constant time: no branch or index depends on a secret. Reduction mod q is a Barrett multiplication and a masked subtraction, and Compress divides by q with a multiplication, never a division instruction, so decapsulation has no secret-dependent division (KyberSlash, 2024).

- Package: <https://segments.rs/s/mlkem>
- Specs: [FIPS 203](https://qed.re/nist/#fips-203)
- Targets: `//crypto/mlkem:mlkem`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add mlkem
```

## See also

- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [frodokem](https://segments.rs/s/frodokem) — FrodoKEM post-quantum key exchange
- [hqc](https://segments.rs/s/hqc) — the HQC post-quantum KEM
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [fndsa](https://segments.rs/s/fndsa) — FN-DSA (Falcon) signatures
- [lms](https://segments.rs/s/lms) — LMS and HSS signatures (RFC 8554)
- [mtl](https://segments.rs/s/mtl) — ML-DSA-44 signatures in Merkle tree ladders
- [slhdsa](https://segments.rs/s/slhdsa) — SLH-DSA signatures (FIPS 205)
- [xmss](https://segments.rs/s/xmss) — XMSS signatures (RFC 8391)
