<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# history

The history of a machine's services: what each did in the last 5 minutes, hour, day, 7 days and 31 days, in a file that never grows.

rexec-meter writes it once a second, and rexec-status reads it. The file has a head of `CELL` bytes, and then `SERVICES` slots. A slot begins with its service's name in `CELL` bytes.

- Package: <https://segments.rs/s/history>
- Targets: `//rexec/history:history`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add history
```

## See also

- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [file_source](https://segments.rs/s/file_source) — files, pipes and standard input as sources of bytes
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [git_disk](https://segments.rs/s/git_disk) — git repositories on a disk
- [git_repo](https://segments.rs/s/git_repo) — files in git commits, read and changed
- [git_store](https://segments.rs/s/git_store) — git's object files, packs and indexes
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
- [keep](https://segments.rs/s/keep) — puts a new file in an old one's place in one step
- [git_object](https://segments.rs/s/git_object) — git objects: ids, folders, commits and tags
- [git_refs](https://segments.rs/s/git_refs) — git's branches, tags and configuration files
- [proto_files](https://segments.rs/s/proto_files) — schemas from .proto files on disk
