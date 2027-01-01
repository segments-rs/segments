<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# text

Text for the terminal about certificates and signatures: names, dates, identifiers and reasons.

Whatever a file says about itself is somebody else's text, so it shows without anything that a terminal would obey.

- Package: <https://segments.rs/s/text>
- Specs: [DSTU 4145](https://qed.re/dstu/#4145)
- Targets: `//cli/text:text`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add text
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [oid](https://segments.rs/s/oid) — object identifier names with their sources
- [gost28147](https://segments.rs/s/gost28147) — the GOST 28147-89 cipher
- [refusals](https://segments.rs/s/refusals) — why a key file or a certificate is refused
- [certificate](https://segments.rs/s/certificate) — X.509 certificates for document signatures (RFC 5280)
- [crl](https://segments.rs/s/crl) — certificate revocation lists (RFC 5280)
- [revocation](https://segments.rs/s/revocation) — whether a certificate was taken back
- [signature](https://segments.rs/s/signature) — signatures in certificates and documents, of any kind
- [asn1dump](https://segments.rs/s/asn1dump) — an ASN.1 viewer for certificates, signatures and keys
- [certinfo](https://segments.rs/s/certinfo) — a viewer and checker for certificates and time stamps
- [acme_probe](https://segments.rs/s/acme_probe) — an ACME network probe
- [args](https://segments.rs/s/args) — command-line argument parsing
