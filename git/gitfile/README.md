<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# gitfile

`gitfile` reads and writes files in a git repository without checking it out: one on this computer, or one at a server over HTTPS or SSH.

It needs neither git nor ssh. REPOSITORY is what one gives to `git clone`: a folder, `https://HOST/PATH`, `ssh://[USER@]HOST[:PORT]/PATH` or `[USER@]HOST:PATH`. From a server, it fetches the newest state of one branch or tag into memory: its folders, and then the one file that is needed.

- Package: <https://segments.rs/s/gitfile>
- Targets: `//git/gitfile:gitfile`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/gitfile).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [git_disk](https://segments.rs/s/git_disk) — git repositories on a disk
- [git_https](https://segments.rs/s/git_https) — git fetch and push over HTTPS
- [git_object](https://segments.rs/s/git_object) — git objects: ids, folders, commits and tags
- [git_repo](https://segments.rs/s/git_repo) — files in git commits, read and changed
- [git_ssh](https://segments.rs/s/git_ssh) — git fetch and push over SSH
- [git_store](https://segments.rs/s/git_store) — git's object files, packs and indexes
- [git_wire](https://segments.rs/s/git_wire) — git's protocol for fetch and push
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
- [ssh_dial](https://segments.rs/s/ssh_dial) — connections to SSH hosts, also over other hosts
