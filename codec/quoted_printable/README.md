<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# quoted_printable

Quoted-printable (RFC 2045 section 6.7), decoded and encoded: how mail carries text that is mostly ASCII, with `=C3=A9` for the bytes of an `é`.

What is encoded is proved to decode to the same bytes. Decoding takes any bytes, since the RFC asks a reader to make the best of a damaged body. A line that ends with `=` goes on in the next one, and spaces and tabs at a line's end are dropped, as they may have come from a server on the way.

- Package: <https://segments.rs/s/quoted_printable>
- Specs: [RFC 2045](https://qed.re/rfc/#2045)
- Targets: `//codec/quoted_printable:quoted_printable`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add quoted_printable
```

## See also

- [base64_mime](https://segments.rs/s/base64_mime) — base64 in mail (RFC 2045)
- [mime](https://segments.rs/s/mime) — mail messages and their parts (MIME)
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [quoted_string](https://segments.rs/s/quoted_string) — where a quoted string ends
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
