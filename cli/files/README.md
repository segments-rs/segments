<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# files

A command-line program's input, whole or in parts, from a file or from standard input, and its output.

It writes to descriptors; into files it writes two ways: `write_new` only makes a file, and fails if one is there already, while `write_over` replaces what is there, or makes it. Linux only: `openat2` (or `openat`, where there is none), `read`, `write` and `close`, and no other call but for memory (`specs.allowed`). Only `unlink`, `rename` and `listdir` may also make the calls `unlinkat`, `renameat2` and `getdents64` (`specs.allowed_in_folder`).

- Package: <https://segments.rs/s/files>
- Targets: `//cli/files:files`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add files
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [file_source](https://segments.rs/s/file_source) — files, pipes and standard input as sources of bytes
- [git_disk](https://segments.rs/s/git_disk) — git repositories on a disk
- [byte_source](https://segments.rs/s/byte_source) — bytes read by their place, from memory, disk or a pipe
- [sshcopy](https://segments.rs/s/sshcopy) — copies files to and from another computer over SSH
- [args](https://segments.rs/s/args) — command-line argument parsing
- [bazelfile](https://segments.rs/s/bazelfile) — reads and edits Bazel's files for seg
- [compilezone](https://segments.rs/s/compilezone) — a DNS zone compiler like named-compilezone
- [git_object](https://segments.rs/s/git_object) — git objects: ids, folders, commits and tags
- [git_repo](https://segments.rs/s/git_repo) — files in git commits, read and changed
- [git_store](https://segments.rs/s/git_store) — git's object files, packs and indexes
- [gitfile](https://segments.rs/s/gitfile) — reads and writes files in a git repository, here or at a server
