<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tls_heartbeat

Which bytes a TLS heartbeat has to send back (RFC 6520).

The message says how long its payload is. OpenSSL didn't check that in 2014, and sent back up to 64 KB of its own memory: Heartbleed. This crate only reads the message.

- Package: <https://segments.rs/s/tls_heartbeat>
- Specs: [RFC 6520](https://qed.re/rfc/#6520)
- Targets: `//codec/heartbeat:tls_heartbeat`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tls_heartbeat
```

## See also

- [thrift_call](https://segments.rs/s/thrift_call) — Thrift's calls, replies and errors, for servers and clients
- [zstd](https://segments.rs/s/zstd) — Zstandard files, reading and writing (RFC 8878)
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [base64_mime](https://segments.rs/s/base64_mime) — base64 in mail (RFC 2045)
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [byte_search](https://segments.rs/s/byte_search) — finds bytes in other bytes
