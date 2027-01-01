<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dnssec

DNSSEC checked: `judge` says whether a zone's keys signed a record set in a message (RFC 4035 section 5.3), `anchored` whether DS records vouch for the keys (section 5.2), and `no_name`, `no_type` and `no_closer` whether NSEC or NSEC3 records prove that something doesn't exist (section 5.4, RFC 5155 section 8, RFC 6840 section 4).

Algorithms: all that IANA has a number for. RSA from 1024 bits with SHA-1, SHA-256 or SHA-512 (5, 7, 8 and 10), ECDSA P-256 and P-384 (13 and 14), Ed25519 and Ed448 (15 and 16), SM2 (17), ML-DSA-44 (18), the same with Merkle tree ladders (19) and GOST R 34.10-2012 (23). A right signature by RSA with MD5 (1), DSA (3 and 6) or GOST R 34.10-2001 (12) is `Fault::Retired`, since nobody may rely on it.

- Package: <https://segments.rs/s/dnssec>
- Specs: [RFC 1035](https://qed.re/rfc/1035/), [RFC 1982](https://qed.re/rfc/1982/), [RFC 4034](https://qed.re/rfc/4034/), [RFC 4035](https://qed.re/rfc/4035/), [RFC 4509](https://qed.re/rfc/#4509), [RFC 4592](https://qed.re/rfc/4592/), [RFC 4648](https://qed.re/rfc/#4648), [RFC 5011](https://qed.re/rfc/#5011), [RFC 5155](https://qed.re/rfc/5155/), [RFC 6605](https://qed.re/rfc/#6605), [RFC 6840](https://qed.re/rfc/6840/), [RFC 9558](https://qed.re/rfc/#9558), [RFC 9563](https://qed.re/rfc/#9563), [FIPS 180-4](https://qed.re/nist/#fips-180-4), [RFC 2536](https://qed.re/rfc/#2536), [RFC 3110](https://qed.re/rfc/#3110), [RFC 6672](https://qed.re/rfc/6672/), [RFC 8032](https://qed.re/rfc/#8032), [RFC 9276](https://qed.re/rfc/#9276), [RFC 9904](https://qed.re/rfc/#9904), [RFC 9905](https://qed.re/rfc/#9905), [RFC 9906](https://qed.re/rfc/#9906), [FIPS 204](https://qed.re/nist/#fips-204)
- Targets: `//net/dnssec:dnssec`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dnssec
```

## See also

- [dsa](https://segments.rs/s/dsa) — DSA signatures, checked only (FIPS 186-4)
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [ed448](https://segments.rs/s/ed448) — Ed448 signatures (RFC 8032)
- [gost3410](https://segments.rs/s/gost3410) — GOST R 34.10 signatures, on 256-bit and 512-bit curves
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [md5](https://segments.rs/s/md5) — the MD5 hash, for old signatures only
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [mtl](https://segments.rs/s/mtl) — ML-DSA-44 signatures in Merkle tree ladders
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [p384](https://segments.rs/s/p384) — P-384 ECDSA and ECDH
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [sm2](https://segments.rs/s/sm2) — SM2 signatures
- [sm3](https://segments.rs/s/sm3) — the SM3 hash
- [streebog](https://segments.rs/s/streebog) — the GOST R 34.11-2012 hash, Streebog
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
