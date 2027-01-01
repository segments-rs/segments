<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dnssign

DNSSEC signing (RFC 4034 section 3), with every algorithm that a zone may still use.

`Key` is a zone's key, with its DNSKEY and DS data, and `sign` makes the data of the RRSIG record over a set.

- Package: <https://segments.rs/s/dnssign>
- Specs: [RFC 4034](https://qed.re/rfc/4034/), [RFC 3110](https://qed.re/rfc/#3110), [RFC 4035](https://qed.re/rfc/4035/), [RFC 5702](https://qed.re/rfc/#5702), [RFC 6605](https://qed.re/rfc/#6605), [RFC 6979](https://qed.re/rfc/#6979), [RFC 8080](https://qed.re/rfc/#8080), [RFC 9558](https://qed.re/rfc/#9558), [RFC 9563](https://qed.re/rfc/#9563), [RFC 9904](https://qed.re/rfc/#9904), [RFC 9905](https://qed.re/rfc/#9905), [RFC 9906](https://qed.re/rfc/#9906)
- Targets: `//net/dnssign:dnssign`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dnssign
```

## See also

- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [ed448](https://segments.rs/s/ed448) — Ed448 signatures (RFC 8032)
- [gost3410](https://segments.rs/s/gost3410) — GOST R 34.10 signatures, on 256-bit and 512-bit curves
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [mtl](https://segments.rs/s/mtl) — ML-DSA-44 signatures in Merkle tree ladders
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [p384](https://segments.rs/s/p384) — P-384 ECDSA and ECDH
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [sm2](https://segments.rs/s/sm2) — SM2 signatures
- [streebog](https://segments.rs/s/streebog) — the GOST R 34.11-2012 hash, Streebog
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [dnstrim](https://segments.rs/s/dnstrim) — the records of a DNS answer that its server may tell of
- [zonesign](https://segments.rs/s/zonesign) — DNSSEC zone signing, NSEC and NSEC3
