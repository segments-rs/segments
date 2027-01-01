<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ssh_server

An SSH server without its IO: a client signs in with a key from a list (RFC 4252), and gives one command at a time (RFC 4254).

The caller reads as many bytes as `want` says, gives them to `receive`, sends what that writes, and does what the `Event` asks for: 1. `Sign`: sign what `to_sign` gives with the server's key, and call `reply`. 2.

- Package: <https://segments.rs/s/ssh_server>
- Specs: [RFC 4252](https://qed.re/rfc/#4252), [RFC 4648](https://qed.re/rfc/#4648), [RFC 4253](https://qed.re/rfc/#4253), [RFC 4254](https://qed.re/rfc/#4254)
- Targets: `//ssh/server:ssh_server`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ssh_server
```

## See also

- [ssh_keys](https://segments.rs/s/ssh_keys) — SSH host keys, known_hosts and SSHFP
- [ssh_server_transport](https://segments.rs/s/ssh_server_transport) — the server's side of SSH's transport
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [git_ssh](https://segments.rs/s/git_ssh) — git fetch and push over SSH
- [ssh_client](https://segments.rs/s/ssh_client) — an SSH client that runs commands and reaches further hosts
- [ssh_dial](https://segments.rs/s/ssh_dial) — connections to SSH hosts, also over other hosts
- [ssh_exchange](https://segments.rs/s/ssh_exchange) — how two sides of SSH agree on algorithms and keys
- [ssh_identity](https://segments.rs/s/ssh_identity) — SSH private keys and ssh-agent
- [sshcopy](https://segments.rs/s/sshcopy) — copies files to and from another computer over SSH
