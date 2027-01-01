<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# update

Signed updates of the trust bundle: whether a file may replace what a program trusts now.

There are three kinds of files, and each has its own numbers: | Kind | What it does | |---|---| | Bundle | Replaces the bundle | | Emergency block | Blocks more, on top of whichever bundle there is, and can do nothing else. It has all that the one before had | | Keys | Replaces the keys that may sign. It needs enough of the old keys and enough of the new ones | Only the newest list of keys counts, for old files too.

- Package: <https://segments.rs/s/update>
- Targets: `//trust/update:update`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add update
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [ecdsa](https://segments.rs/s/ecdsa) — ECDSA on NIST's and Brainpool's curves
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [trustupdate](https://segments.rs/s/trustupdate) — a program that takes signed updates of the trust bundle
- [findings](https://segments.rs/s/findings) — who signed a file, in words for people and for programs
- [scriptsig](https://segments.rs/s/scriptsig) — rattle-script's OpenPGP signature checks and trust store
- [signedlist](https://segments.rs/s/signedlist) — checks the signed list of segments.rs
- [trust](https://segments.rs/s/trust) — a program that shows, explains and compares trust bundles
