<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# git_refs

The names of a git repository's branches and tags, and the files that say where they are: `HEAD`, a file for each name, `packed-refs` and `config`.

A name such as `refs/heads/main` is also the path of a file below `.git`. [`is_name`] says whether it can be one, by git's rules, and is proved to do so: no part of such a name is empty, or begins with a dot, so no name leads out of `.git/refs`. Check every name that comes from a server or a user before you open or write its file.

- Package: <https://segments.rs/s/git_refs>
- Targets: `//git/refs:git_refs`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add git_refs
```

## See also

- [git_object](https://segments.rs/s/git_object) — git objects: ids, folders, commits and tags
- [git_disk](https://segments.rs/s/git_disk) — git repositories on a disk
- [git_repo](https://segments.rs/s/git_repo) — files in git commits, read and changed
- [git_store](https://segments.rs/s/git_store) — git's object files, packs and indexes
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [file_source](https://segments.rs/s/file_source) — files, pipes and standard input as sources of bytes
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [history](https://segments.rs/s/history) — what services did in 31 days, in a file that never grows
- [keep](https://segments.rs/s/keep) — puts a new file in an old one's place in one step
- [proto_files](https://segments.rs/s/proto_files) — schemas from .proto files on disk
