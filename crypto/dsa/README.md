<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dsa

DSA signatures checked (FIPS 186-2), with primes of 512 to 1,024 bits, a group of 160 bits and SHA-1.

All of that is too weak now, and FIPS 186-5 has withdrawn DSA. It is here only to tell whether a DNSSEC signature of the retired algorithms 3 and 6 is what it says it is. Nothing should trust such a signature, and nothing here makes one.

- Package: <https://segments.rs/s/dsa>
- Specs: [FIPS 186-5](https://qed.re/nist/#fips-186-5)
- Targets: `//crypto/dsa:dsa`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dsa
```

## See also

- [verify](https://segments.rs/s/verify) — a checker of signed documents, .p7s and .p7m
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [ecgdsa](https://segments.rs/s/ecgdsa) — ECGDSA signatures (BSI TR-03111)
- [eckcdsa](https://segments.rs/s/eckcdsa) — EC-KCDSA signatures, Korea's on elliptic curves
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [ed448](https://segments.rs/s/ed448) — Ed448 signatures (RFC 8032)
- [ed521](https://segments.rs/s/ed521) — Ed521 signatures, as Brazil's certificates have them
- [gost3410](https://segments.rs/s/gost3410) — GOST R 34.10 signatures, on 256-bit and 512-bit curves
- [jades](https://segments.rs/s/jades) — JAdES signatures in JSON, all levels (TS 119 182)
