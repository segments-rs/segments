<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tsp

Time stamps (RFC 3161).

An authority signs the hash of some bytes together with the time, so that everybody can see that the bytes existed then. A signature with a stamp over it stays good after its certificate has ended. **A stamp often comes without its authority's certificate:** most do in Ukraine.

- Package: <https://segments.rs/s/tsp>
- Specs: [RFC 3161](https://qed.re/rfc/#3161), [DSTU 7564](https://qed.re/dstu/#7564)
- Targets: `//pki/tsp:tsp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tsp
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [readable](https://segments.rs/s/readable) — readable constants, made when a crate is built
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [cms](https://segments.rs/s/cms) — signed messages, SignedData of CMS (RFC 5652)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [extend](https://segments.rs/s/extend) — adds time stamps and evidence to signatures
- [iit](https://segments.rs/s/iit) — Ukraine's Key-6.dat key files
- [jks](https://segments.rs/s/jks) — Java keystore (JKS) reading
- [keyfile](https://segments.rs/s/keyfile) — key files of every kind
- [pades](https://segments.rs/s/pades) — PAdES signatures in PDF files, all levels (EN 319 142)
