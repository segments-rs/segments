<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# file_source

Files, pipes and standard input as sources of bytes for `byte_source`.

* [`Disk`] reads a file at any place, with `pread64`, and never moves its position. It is for a file on a disk. * [`Pipe`] reads an open file from its position on, with `read`: a pipe, a terminal, or a file of `/proc`.

- Package: <https://segments.rs/s/file_source>
- Targets: `//io/file_source:file_source`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add file_source
```

## See also

- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [git_repo](https://segments.rs/s/git_repo) — files in git commits, read and changed
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [git_disk](https://segments.rs/s/git_disk) — git repositories on a disk
- [git_store](https://segments.rs/s/git_store) — git's object files, packs and indexes
- [keep](https://segments.rs/s/keep) — puts a new file in an old one's place in one step
- [git_object](https://segments.rs/s/git_object) — git objects: ids, folders, commits and tags
- [git_refs](https://segments.rs/s/git_refs) — git's branches, tags and configuration files
- [history](https://segments.rs/s/history) — what services did in 31 days, in a file that never grows
- [proto_files](https://segments.rs/s/proto_files) — schemas from .proto files on disk
