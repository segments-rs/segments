<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# base64_mime

Base64 as mail carries it (RFC 2045 section 6.8), decoded and encoded: with padding, in lines of at most 76 characters.

What is encoded is proved to decode to the same bytes. Decoding is as lenient as the RFC asks: line breaks and all other characters outside the alphabet are skipped, and the first `=` ends the data, so a footer that a mailing list has added is left out. If the text was cut short, the bytes that it still has come out.

- Package: <https://segments.rs/s/base64_mime>
- Specs: [RFC 2045](https://qed.re/rfc/#2045)
- Targets: `//codec/base64_mime:base64_mime`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add base64_mime
```

## See also

- [mime](https://segments.rs/s/mime) — mail messages and their parts (MIME)
- [quoted_printable](https://segments.rs/s/quoted_printable) — quoted-printable (RFC 2045)
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
