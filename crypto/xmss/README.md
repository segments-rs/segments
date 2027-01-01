<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# xmss

XMSS and XMSS^MT (RFC 8391), with SP 800-208's 192-bit and SHAKE256 parameter sets: stateful hash-based signatures, w = 16.

Every OID of the reference implementation: XMSS at heights 10, 16 and 20, XMSS^MT from 20/2 to 60/12, each with SHA-256, SHA-512, SHAKE128, SHAKE256 and their 192-bit forms. Keys are those of the reference implementation (and of liboqs): the public key is OID ‖ root ‖ PUB_SEED, the private key OID ‖ idx ‖ SK_SEED ‖ SK_PRF ‖ root ‖ PUB_SEED, and WOTS+ secrets are PRF_keygen of SK_SEED, PUB_SEED and the address (SP 800-208 section 7.2.1).

- Package: <https://segments.rs/s/xmss>
- Specs: [RFC 8391](https://qed.re/rfc/#8391)
- Targets: `//crypto/xmss:xmss`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add xmss
```

## See also

- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [lms](https://segments.rs/s/lms) — LMS and HSS signatures (RFC 8554)
- [bign](https://segments.rs/s/bign) — bign signatures (STB 34.101.45), Belarus's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [findings](https://segments.rs/s/findings) — who signed a file, in words for people and for programs
- [fndsa](https://segments.rs/s/fndsa) — FN-DSA (Falcon) signatures
- [hqc](https://segments.rs/s/hqc) — the HQC post-quantum KEM
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
