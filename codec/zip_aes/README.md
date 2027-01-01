<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# zip_aes

The AES encryption of entries in ZIP files, as WinZip, 7-Zip, macOS's `tar` and many others have it (AE-1 and AE-2).

An inner part of `zip`, which reads and writes whole files. In a file, an encrypted entry's data is a salt, two bytes that tell most wrong passwords, the encrypted data, and a code of ten bytes: `turn` encrypts too, since encrypting twice gives the data again. Then the code comes after it, and `Code::finish` and `Key::check` give what stands in the file.

- Package: <https://segments.rs/s/zip_aes>
- Specs: [RFC 8018](https://qed.re/rfc/#8018)
- Targets: `//codec/zip_aes:zip_aes`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add zip_aes
```

## See also

- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [gost34311](https://segments.rs/s/gost34311) — the GOST 34.311-95 hash
- [kupyna](https://segments.rs/s/kupyna) — the Kupyna hash (DSTU 7564:2014)
- [pbkdf](https://segments.rs/s/pbkdf) — PBKDF2 and PKCS#12 password keys
- [zip](https://segments.rs/s/zip) — ZIP files, reading and writing
- [zip_legacy](https://segments.rs/s/zip_legacy) — a decoder for Shrink, Reduce and Implode, whole or in pieces (methods 1 to 6 of ZIP files)
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [deflate64](https://segments.rs/s/deflate64) — a Deflate64 decoder, whole or in pieces (method 9 of ZIP files)
- [lzma](https://segments.rs/s/lzma) — an LZMA decoder, whole or in pieces (method 14 of ZIP files)
- [ppmd](https://segments.rs/s/ppmd) — a PPMd decoder, whole or in pieces (method 98 of ZIP files)
