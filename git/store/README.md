<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# git_store

How git keeps its objects on a disk: files of one object, packs of many, and a pack's index.

Read and written, from bytes. A new object is a file of its own under `.git/objects` ([`loose`]). git soon puts many of them into one file, the pack ([`pack`]), where most are only the difference to another one ([`delta`]).

- Package: <https://segments.rs/s/git_store>
- Targets: `//git/store:git_store`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add git_store
```

## See also

- [adler32](https://segments.rs/s/adler32) — zlib's checksum (RFC 1950)
- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [deflater](https://segments.rs/s/deflater) — a DEFLATE compressor, in one go or in pieces (RFC 1951)
- [inflater](https://segments.rs/s/inflater) — a DEFLATE decoder in pieces, from any source of bytes (RFC 1951)
- [undeflate](https://segments.rs/s/undeflate) — a DEFLATE and zlib reader for programs with an allowlist (RFC 1950, 1951)
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [git_object](https://segments.rs/s/git_object) — git objects: ids, folders, commits and tags
- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [git_repo](https://segments.rs/s/git_repo) — files in git commits, read and changed
- [git_disk](https://segments.rs/s/git_disk) — git repositories on a disk
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
