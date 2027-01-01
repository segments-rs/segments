<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# git_ssh

Fetches from a git server and pushes to it over SSH, without the programs git and ssh.

The way there, the keys to sign in with and how the host's key is judged come from `ssh_dial`, as for the program `sshexec`. One connection is for one fetch or one push.

- Package: <https://segments.rs/s/git_ssh>
- Targets: `//git/ssh:git_ssh`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add git_ssh
```

## See also

- [git_wire](https://segments.rs/s/git_wire) — git's protocol for fetch and push
- [ssh_dial](https://segments.rs/s/ssh_dial) — connections to SSH hosts, also over other hosts
- [ssh_keys](https://segments.rs/s/ssh_keys) — SSH host keys, known_hosts and SSHFP
- [ssh_server](https://segments.rs/s/ssh_server) — an SSH server that lets listed keys run lines
- [ssh_server_transport](https://segments.rs/s/ssh_server_transport) — the server's side of SSH's transport
- [sshcopy](https://segments.rs/s/sshcopy) — copies files to and from another computer over SSH
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [netprobed](https://segments.rs/s/netprobed) — ping, traceroute and more over gRPC, for clients with a certificate
- [ssh_cipher](https://segments.rs/s/ssh_cipher) — SSH's packets and their ciphers
- [ssh_client](https://segments.rs/s/ssh_client) — an SSH client that runs commands and reaches further hosts
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
- [ssh_exchange](https://segments.rs/s/ssh_exchange) — how two sides of SSH agree on algorithms and keys
