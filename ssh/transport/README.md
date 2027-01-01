<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ssh_transport

The client's side of SSH's transport (RFC 4253): the versions, the key exchange, the server's signature, sealed packets and new keys.

It does no IO: the caller reads as many bytes as `want` says, gives them to `receive`, and sends what that writes. What is proved is the order that matters. A `Transport` is seen as one truth value, whether its caller has accepted the server's key.

- Package: <https://segments.rs/s/ssh_transport>
- Specs: [RFC 4253](https://qed.re/rfc/#4253), [RFC 8308](https://qed.re/rfc/#8308)
- Targets: `//ssh/transport:ssh_transport`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ssh_transport
```

## See also

- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [ssh_cipher](https://segments.rs/s/ssh_cipher) — SSH's packets and their ciphers
- [ssh_exchange](https://segments.rs/s/ssh_exchange) — how two sides of SSH agree on algorithms and keys
- [ssh_keys](https://segments.rs/s/ssh_keys) — SSH host keys, known_hosts and SSHFP
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
- [ssh_server_transport](https://segments.rs/s/ssh_server_transport) — the server's side of SSH's transport
- [ssh_client](https://segments.rs/s/ssh_client) — an SSH client that runs commands and reaches further hosts
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
