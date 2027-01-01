<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# document

The objects of a PDF file (ISO 32000-2), read strictly.

**A damaged file is refused, not repaired.** Programs that show PDFs repair them, each in its own way, and that has been used to make one file look different to two of them. So everything here has to stand where the file's own tables say.

- Package: <https://segments.rs/s/document>
- Specs: [RFC 2083](https://qed.re/rfc/#2083), [ISO 32000-2](https://qed.re/iso/#32000-2)
- Targets: `//pdf/document:document`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add document
```

## See also

- [undeflate](https://segments.rs/s/undeflate) — a DEFLATE and zlib reader for programs with an allowlist (RFC 1950, 1951)
- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [csv](https://segments.rs/s/csv) — CSV reading and writing (RFC 4180)
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [toml](https://segments.rs/s/toml) — TOML reading and writing (TOML 1.1)
- [xml](https://segments.rs/s/xml) — a strict XML reader and canonical XML for signatures
- [yaml](https://segments.rs/s/yaml) — YAML reading and writing (a strict subset of YAML 1.2)
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [brotli](https://segments.rs/s/brotli) — Brotli streams, reading and writing (RFC 7932)
- [bzip2](https://segments.rs/s/bzip2) — BZIP2 files, reading
