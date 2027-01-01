<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# regimes

By whose law a signature counts, and as what.

One signature can count under several. - **An authority counts only under its own regime.** A signature with a certificate from Ukraine isn't one under EU law because the EU's lists are at hand too.

- Package: <https://segments.rs/s/regimes>
- Targets: `//pki/regimes:regimes`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add regimes
```

## See also

- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [qualified](https://segments.rs/s/qualified) — whether a certificate was a qualified one, by a trusted list (TS 119 615)
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [tsl](https://segments.rs/s/tsl) — trusted lists of the EU and other countries (TS 119 612)
- [tsp](https://segments.rs/s/tsp) — time stamps (RFC 3161)
- [validate](https://segments.rs/s/validate) — a report for each signature of a document (EN 319 102)
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [extend](https://segments.rs/s/extend) — adds time stamps and evidence to signatures
- [verify](https://segments.rs/s/verify) — a checker of signed documents, .p7s and .p7m
