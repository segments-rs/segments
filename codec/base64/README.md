<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# base64

Base64url without padding (RFC 4648 section 5), as JWS and ACME use it, and PEM certificate chains to DER (RFC 7468), as an ACME server returns a certificate.

Decoding is strict: a character outside the alphabet, or leftover bits that aren't zero, is refused, so each text has one meaning.

- Package: <https://segments.rs/s/base64>
- Specs: [RFC 4648](https://qed.re/rfc/#4648), [RFC 7468](https://qed.re/rfc/#7468)
- Targets: `//codec/base64:base64`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add base64
```

## See also

- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [ssh_server](https://segments.rs/s/ssh_server) — an SSH server that lets listed keys run lines
- [base64_mime](https://segments.rs/s/base64_mime) — base64 in mail (RFC 2045)
- [quoted_printable](https://segments.rs/s/quoted_printable) — quoted-printable (RFC 2045)
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [decimal](https://segments.rs/s/decimal) — fractions as decimal text, like C's printf, without floats
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [regex](https://segments.rs/s/regex) — dates, short codes and what a match took
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
