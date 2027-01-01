<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# lists

Countries' official lists of authorities: which file counts as whose, and the newest good one of each, kept in one file.

**Who may sign a list, the trust bundle says.** It names some lists, their addresses, and the certificates of their signers. One of them is the EU's list of lists, which names the lists of the EU's countries and their signers.

- Package: <https://segments.rs/s/lists>
- Targets: `//trust/lists:lists`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add lists
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [certpath](https://segments.rs/s/certpath) — certificate paths to a trusted authority (RFC 5280)
- [tsl](https://segments.rs/s/tsl) — trusted lists of the EU and other countries (TS 119 612)
- [bundle](https://segments.rs/s/bundle) — which authorities to trust, for what, and which are blocked
- [trustlists](https://segments.rs/s/trustlists) — checks countries' official lists and keeps the newest good ones
- [trust](https://segments.rs/s/trust) — a program that shows, explains and compares trust bundles
- [trustupdate](https://segments.rs/s/trustupdate) — a program that takes signed updates of the trust bundle
- [carried](https://segments.rs/s/carried) — the trust bundle itself, for programs to carry
- [extend](https://segments.rs/s/extend) — adds time stamps and evidence to signatures
- [national](https://segments.rs/s/national) — signatures of countries with algorithms of their own
