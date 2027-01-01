<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# formats

What `verify`, `sign` and `extend` have in common for signatures that aren't signed messages: how a file is written, and which files the names in a signature mean.

- Package: <https://segments.rs/s/formats>
- Targets: `//cli/formats:formats`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add formats
```

## See also

- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [signing](https://segments.rs/s/signing) — what programs that sign documents have in common
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [contents](https://segments.rs/s/contents) — what is found in a key file
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [findings](https://segments.rs/s/findings) — who signed a file, in words for people and for programs
- [iit](https://segments.rs/s/iit) — Ukraine's Key-6.dat key files
- [jks](https://segments.rs/s/jks) — Java keystore (JKS) reading
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [ofd](https://segments.rs/s/ofd) — signatures and seals in OFD files (GB/T 33190), China's format for documents
- [pkcs12](https://segments.rs/s/pkcs12) — PKCS#12 (PFX) reading and writing
