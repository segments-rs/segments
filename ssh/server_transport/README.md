<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ssh_server_transport

The server's side of SSH's transport (RFC 4253): the versions, the key exchange, sealed packets and new keys.

It does no IO: the caller reads as many bytes as `want` says, gives them to `receive`, and sends what that writes. It doesn't hold the server's private key either: at `Step::Sign` the caller signs what `to_sign` gives, and calls `reply`. What is proved is the order that matters.

- Package: <https://segments.rs/s/ssh_server_transport>
- Specs: [RFC 4253](https://qed.re/rfc/#4253), [RFC 8308](https://qed.re/rfc/#8308)
- Targets: `//ssh/server_transport:ssh_server_transport`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ssh_server_transport
```

## See also

- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [ssh_cipher](https://segments.rs/s/ssh_cipher) — SSH's packets and their ciphers
- [ssh_exchange](https://segments.rs/s/ssh_exchange) — how two sides of SSH agree on algorithms and keys
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
- [ssh_transport](https://segments.rs/s/ssh_transport) — SSH's key exchange and transport
- [git_ssh](https://segments.rs/s/git_ssh) — git fetch and push over SSH
- [ssh_dial](https://segments.rs/s/ssh_dial) — connections to SSH hosts, also over other hosts
- [ssh_keys](https://segments.rs/s/ssh_keys) — SSH host keys, known_hosts and SSHFP
- [ssh_server](https://segments.rs/s/ssh_server) — an SSH server that lets listed keys run lines
- [sshcopy](https://segments.rs/s/sshcopy) — copies files to and from another computer over SSH
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
