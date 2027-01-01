<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# byte_source

Bytes that are read by their place, so that a reader doesn't need all of them in memory.

A `Source` gives the bytes at any place, and most can tell how many there are. A format's reader is written once, over `S: Source`, and then it reads from memory with `Bytes`, and from a disk or a pipe with the crate `file_source`: **What a contract can say of bytes that aren't in memory.** Nobody knows what is in a file before it is read, and it may change between two reads.

- Package: <https://segments.rs/s/byte_source>
- Targets: `//io/byte_source:byte_source`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add byte_source
```

## See also

- [file_source](https://segments.rs/s/file_source) — files, pipes and standard input as sources of bytes
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [git_disk](https://segments.rs/s/git_disk) — git repositories on a disk
- [git_repo](https://segments.rs/s/git_repo) — files in git commits, read and changed
- [git_store](https://segments.rs/s/git_store) — git's object files, packs and indexes
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [git_object](https://segments.rs/s/git_object) — git objects: ids, folders, commits and tags
- [git_refs](https://segments.rs/s/git_refs) — git's branches, tags and configuration files
- [history](https://segments.rs/s/history) — what services did in 31 days, in a file that never grows
- [keep](https://segments.rs/s/keep) — puts a new file in an old one's place in one step
- [proto_files](https://segments.rs/s/proto_files) — schemas from .proto files on disk
