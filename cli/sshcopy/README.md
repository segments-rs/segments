<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# sshcopy

sshcopy: copies a file to or from another computer over SSH, and lists folders there.

`sshcopy build:logs/today .` gets a file, `sshcopy page.html me@build:site/` puts one, and `sshcopy --list build:logs` shows what is in a folder. A path at a host that doesn't start with `/` is in the user's home folder. The host's key is checked, and `~/.ssh/config` and other hosts on the way are used, all as in `sshexec`.

- Package: <https://segments.rs/s/sshcopy>
- Targets: `//cli/sshcopy:sshcopy`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/sshcopy).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [client_output](https://segments.rs/s/client_output) — Exit codes and safe terminal output for clients
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
- [ssh_dial](https://segments.rs/s/ssh_dial) — connections to SSH hosts, also over other hosts
- [ssh_sftp](https://segments.rs/s/ssh_sftp) — SFTP, the client's side
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [seg_rsync](https://segments.rs/s/seg_rsync) — makes one folder like another, as rsync does
- [bazelfile](https://segments.rs/s/bazelfile) — reads and edits Bazel's files for seg
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [git_ssh](https://segments.rs/s/git_ssh) — git fetch and push over SSH
