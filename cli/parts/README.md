<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# parts

What is in a file of certificates, lists, answers, time stamps or signed messages: one element or several, in DER, BER or PEM.

Everything else reads DER, so everything comes out in that.

- Package: <https://segments.rs/s/parts>
- Targets: `//cli/parts:parts`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add parts
```

## See also

- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [asic](https://segments.rs/s/asic) — containers of signed documents, .asice and .asics (EN 319 162)
- [bazelfile](https://segments.rs/s/bazelfile) — reads and edits Bazel's files for seg
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [contents](https://segments.rs/s/contents) — what is found in a key file
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [iit](https://segments.rs/s/iit) — Ukraine's Key-6.dat key files
