<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ed521

Ed521: EdDSA signatures on the curve E-521, which Brazil's state certificates use.

Brazil defines it in DOC-ICP-01.01 (version 6.0, 30 January 2026), after the pattern of Ed448 in RFC 8032. No RFC has it, and no test examples are published. Its state authority's seventh root certificate and that root's revocation list are signed with it, and both are right by this crate.

- Package: <https://segments.rs/s/ed521>
- Specs: [RFC 8032](https://qed.re/rfc/#8032)
- Targets: `//crypto/ed521:ed521`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ed521
```

## See also

- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [ecgdsa](https://segments.rs/s/ecgdsa) — ECGDSA signatures (BSI TR-03111)
- [eckcdsa](https://segments.rs/s/eckcdsa) — EC-KCDSA signatures, Korea's on elliptic curves
- [gost3410](https://segments.rs/s/gost3410) — GOST R 34.10 signatures, on 256-bit and 512-bit curves
- [kcdsa](https://segments.rs/s/kcdsa) — KCDSA signatures, Korea's modulo a prime
- [sm2](https://segments.rs/s/sm2) — SM2 signatures
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [cades](https://segments.rs/s/cades) — CAdES signatures of documents, all levels (EN 319 122)
- [dsa](https://segments.rs/s/dsa) — DSA signatures, checked only (FIPS 186-4)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
