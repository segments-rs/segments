<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# signature

The signatures in certificates, revocation lists, OCSP answers, time stamps and signed documents.

All of them name an algorithm and carry a signature, and the key comes from a certificate: `Scheme::read` and `PublicKey::read` take those apart, and `verify` says whether they belong together. `sign` makes one with a key from a file. A file that is too large to hold is hashed in parts, by a `Hasher` for whichever `AnyHash` its signature names, and `verify_digest` takes the hash.

- Package: <https://segments.rs/s/signature>
- Specs: [RFC 4055](https://qed.re/rfc/#4055), [RFC 5754](https://qed.re/rfc/#5754), [RFC 5758](https://qed.re/rfc/#5758), [RFC 8017](https://qed.re/rfc/#8017), [RFC 8419](https://qed.re/rfc/#8419), [RFC 9882](https://qed.re/rfc/#9882), [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//pki/signature:signature`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add signature
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [ed448](https://segments.rs/s/ed448) — Ed448 signatures (RFC 8032)
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [keccak](https://segments.rs/s/keccak) — SHA-3, SHAKE and cSHAKE128 (FIPS 202, SP 800-185)
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [mldsa](https://segments.rs/s/mldsa) — ML-DSA signatures (FIPS 204)
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [national](https://segments.rs/s/national) — signatures of countries with algorithms of their own
