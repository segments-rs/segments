<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# signedlist

A signed list of files, as segments.rs and each Rattle release publish one: `SHA256SUMS`, whose lines are a file's SHA-256 in hex, two spaces and its path, and `SHA256SUMS.asc`, the release key's OpenPGP signature of it.

`check` takes a signature in one shape only: ASCII armour around one version 4 signature packet of a binary document (RFC 9580), by an ECDSA key on P-384 over SHA-512, whose hashed area holds exactly its creation time and its issuer's fingerprint, and at most the `manu` notation that GnuPG 2.5 adds, and whose unhashed area holds at most the issuer's key ID. The key is the caller's, or `RELEASE_KEY`. Anything else is refused.

- Package: <https://segments.rs/s/signedlist>
- Specs: [RFC 9580](https://qed.re/rfc/#9580)
- Targets: `//cli/signedlist:signedlist`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add signedlist
```

## See also

- [p384](https://segments.rs/s/p384) — P-384 ECDSA and ECDH
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [verify](https://segments.rs/s/verify) — a checker of signed documents, .p7s and .p7m
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [findings](https://segments.rs/s/findings) — who signed a file, in words for people and for programs
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [dsa](https://segments.rs/s/dsa) — DSA signatures, checked only (FIPS 186-4)
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [ofd](https://segments.rs/s/ofd) — signatures and seals in OFD files (GB/T 33190), China's format for documents
- [scriptsig](https://segments.rs/s/scriptsig) — rattle-script's OpenPGP signature checks and trust store
- [trustupdate](https://segments.rs/s/trustupdate) — a program that takes signed updates of the trust bundle
