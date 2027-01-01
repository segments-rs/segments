<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rsync_sum

The rsync weak rolling checksum on a block and one roll step.

Strong sums use `crypto/md4`.

- Package: <https://segments.rs/s/rsync_sum>
- Targets: `//codec/rsync_sum:rsync_sum`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add rsync_sum
```

## See also

- [md4](https://segments.rs/s/md4) — the MD4 hash, for rsync block sums
- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [rsync_wire](https://segments.rs/s/rsync_wire) — rsync protocol 27 checksum sets on the wire
- [xxh64](https://segments.rs/s/xxh64) — the XXH64 checksum, as Zstandard uses it
- [appearance](https://segments.rs/s/appearance) — what a signature shows on a page of a PDF file
- [append](https://segments.rs/s/append) — adds objects to a PDF file without touching what is there
- [archive_names](https://segments.rs/s/archive_names) — which names in an archive are safe to unpack
- [arimo](https://segments.rs/s/arimo) — the font Arimo, with Latin, Greek and Cyrillic letters
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [base64_mime](https://segments.rs/s/base64_mime) — base64 in mail (RFC 2045)
- [ber](https://segments.rs/s/ber) — ASN.1 BER to DER (X.690)
