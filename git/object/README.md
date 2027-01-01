<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# git_object

The objects of a git repository: files, folders, commits and tags, read from bytes and written, with their ids.

An object is a [`Kind`] and its data. Its [`Id`] is the hash of both, by SHA-1 in nearly every repository, and by SHA-256 in those that were made so. [`id`] is proved to give exactly that hash.

- Package: <https://segments.rs/s/git_object>
- Targets: `//git/object:git_object`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add git_object
```

## See also

- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [sha1dc](https://segments.rs/s/sha1dc) — SHA-1 that refuses collision attacks, as git does
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [git_disk](https://segments.rs/s/git_disk) — git repositories on a disk
- [git_repo](https://segments.rs/s/git_repo) — files in git commits, read and changed
- [git_store](https://segments.rs/s/git_store) — git's object files, packs and indexes
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [git_refs](https://segments.rs/s/git_refs) — git's branches, tags and configuration files
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [file_source](https://segments.rs/s/file_source) — files, pipes and standard input as sources of bytes
- [keep](https://segments.rs/s/keep) — puts a new file in an old one's place in one step
