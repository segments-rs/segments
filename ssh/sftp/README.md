<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ssh_sftp

SFTP version 3 without its IO, the client's side (draft-ietf-secsh-filexfer-02), which is what OpenSSH and nearly all other servers speak: `ask` writes what the client wants, and `reply` reads what the server answers.

It runs over a channel of SSH, on which the server was asked for its service `sftp`. Send `hello` first, and wait for `Reply::Version`. After that, each request has a number of the caller's choice, and its answer has the same.

- Package: <https://segments.rs/s/ssh_sftp>
- Targets: `//ssh/sftp:ssh_sftp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ssh_sftp
```

## See also

- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
- [sshcopy](https://segments.rs/s/sshcopy) — copies files to and from another computer over SSH
- [sshexec](https://segments.rs/s/sshexec) — runs a command on another computer over SSH
- [git_ssh](https://segments.rs/s/git_ssh) — git fetch and push over SSH
- [git_wire](https://segments.rs/s/git_wire) — git's protocol for fetch and push
- [host_lookup](https://segments.rs/s/host_lookup) — search lists, host aliases and preferred networks (RFC 1123)
- [rtnetlink](https://segments.rs/s/rtnetlink) — what Linux says of its network, and how to change it
- [ssh_cipher](https://segments.rs/s/ssh_cipher) — SSH's packets and their ciphers
- [ssh_client](https://segments.rs/s/ssh_client) — an SSH client that runs commands and reaches further hosts
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
- [ssh_dial](https://segments.rs/s/ssh_dial) — connections to SSH hosts, also over other hosts
- [ssh_exchange](https://segments.rs/s/ssh_exchange) — how two sides of SSH agree on algorithms and keys
