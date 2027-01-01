<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# git_disk

A git repository on a disk: its files at any commit, and new commits, without the program git.

It reads loose files, packs, `packed-refs` and alternates, with SHA-1 or SHA-256. Every object that it gives is proved to have the id that was asked for. New files get their names only once they are whole and on the disk, and a branch changes under git's own lock and only if it is still where you say, so it can work next to git.

- Package: <https://segments.rs/s/git_disk>
- Targets: `//git/disk:git_disk`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add git_disk
```

## See also

- [git_object](https://segments.rs/s/git_object) — git objects: ids, folders, commits and tags
- [git_refs](https://segments.rs/s/git_refs) — git's branches, tags and configuration files
- [git_repo](https://segments.rs/s/git_repo) — files in git commits, read and changed
- [git_store](https://segments.rs/s/git_store) — git's object files, packs and indexes
- [mirror](https://segments.rs/s/mirror) — what has to change to make one folder like another
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [file_source](https://segments.rs/s/file_source) — files, pipes and standard input as sources of bytes
- [keep](https://segments.rs/s/keep) — puts a new file in an old one's place in one step
- [history](https://segments.rs/s/history) — what services did in 31 days, in a file that never grows
- [proto_files](https://segments.rs/s/proto_files) — schemas from .proto files on disk
