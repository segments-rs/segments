<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ssh_client

An SSH client without its IO: it signs in with a user's key (RFC 4252), and runs commands (RFC 4254).

The caller reads as many bytes as `want` says, gives them to `receive`, sends what that writes, and does what the `Event` asks for: 1. `Judge`: decide about the server's key with `ssh_keys`, then call `accept`, or `close`. 2.

- Package: <https://segments.rs/s/ssh_client>
- Specs: [RFC 4252](https://qed.re/rfc/#4252), [RFC 4253](https://qed.re/rfc/#4253), [RFC 4254](https://qed.re/rfc/#4254), [RFC 8308](https://qed.re/rfc/#8308)
- Targets: `//ssh/client:ssh_client`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ssh_client
```

## See also

- [ssh_transport](https://segments.rs/s/ssh_transport) — SSH's key exchange and transport
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
- [sshexec](https://segments.rs/s/sshexec) — runs a command on another computer over SSH
- [prober](https://segments.rs/s/prober) — sends the probes of ping and traceroute, and hears the answers
- [ssh_dial](https://segments.rs/s/ssh_dial) — connections to SSH hosts, also over other hosts
- [ssh_exchange](https://segments.rs/s/ssh_exchange) — how two sides of SSH agree on algorithms and keys
- [ssh_identity](https://segments.rs/s/ssh_identity) — SSH private keys and ssh-agent
- [ssh_keys](https://segments.rs/s/ssh_keys) — SSH host keys, known_hosts and SSHFP
- [ssh_server](https://segments.rs/s/ssh_server) — an SSH server that lets listed keys run lines
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
