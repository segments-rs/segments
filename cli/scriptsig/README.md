<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# scriptsig

The OpenPGP that rattle-script needs, and no more: a script's signature checked, and a signer's public key taken into a trust store after its own signatures are checked (RFC 9580, version 4 keys and signatures).

A script's signature is accepted in one shape only: one version 4 signature packet of a binary document, by an ECDSA key on P-384, over SHA-512, whose hashed area holds exactly its creation time, its issuer's fingerprint and the notation `rattle-script@segments.rs=v1`, and at most a signature expiration time, and whose unhashed area holds at most the issuer's key ID. Anything else is refused: another packet before or after it, a marker, a subpacket more, a second notation, an MPI with needless leading zeros.

- Package: <https://segments.rs/s/scriptsig>
- Specs: [RFC 3597](https://qed.re/rfc/3597/), [RFC 7929](https://qed.re/rfc/#7929), [RFC 9580](https://qed.re/rfc/#9580)
- Targets: `//cli/scriptsig:scriptsig`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add scriptsig
```

## See also

- [p384](https://segments.rs/s/p384) — P-384 ECDSA and ECDH
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [scriptcheck](https://segments.rs/s/scriptcheck) — rattle-script's checker: script rules, build key and plan
- [validate](https://segments.rs/s/validate) — a report for each signature of a document (EN 319 102)
- [verify](https://segments.rs/s/verify) — a checker of signed documents, .p7s and .p7m
- [brainpool](https://segments.rs/s/brainpool) — ECDSA and ECDH on Brainpool's curves
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [dsa](https://segments.rs/s/dsa) — DSA signatures, checked only (FIPS 186-4)
- [dstu4145](https://segments.rs/s/dstu4145) — DSTU 4145 signatures, Ukraine's curves
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
