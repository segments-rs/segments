<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# iit

`Key-6.dat`, the file in which IIT's programs keep a private key, and most of Ukraine's certificate authorities give it to their customers.

**There are usually two keys.** The first one signs. The second one, for key agreement, decrypts what others send.

- Package: <https://segments.rs/s/iit>
- Specs: [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//keys/iit:iit`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add iit
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [pbes](https://segments.rs/s/pbes) — encryption with a password in key files
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [cmp](https://segments.rs/s/cmp) — asking a Ukrainian provider for a key's certificate
- [contents](https://segments.rs/s/contents) — what is found in a key file
- [envelope](https://segments.rs/s/envelope) — encrypts files for the owners of certificates, and opens them
