<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# sock_diag

What Linux says of the machine's TCP connections: how many bytes and packets each had, and how long a packet takes there and back.

`ss -ti` asks the same way: over a netlink socket of the family NETLINK_SOCK_DIAG (4), as sock_diag(7) describes it. Sans IO: the caller has the socket. It writes a `question` there, and gives all that it reads to `Messages`, up to `Done`.

- Package: <https://segments.rs/s/sock_diag>
- Targets: `//net/sock_diag:sock_diag`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add sock_diag
```

## See also

- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [netprobe](https://segments.rs/s/netprobe) — ping, traceroute, path MTU and more in one command
- [probing](https://segments.rs/s/probing) — what ping and traceroute send, and which packet answers it
- [retry_timer](https://segments.rs/s/retry_timer) — how long to wait for an answer, and when to ask again (RFC 1123, RFC 6298)
- [tcp_follow](https://segments.rs/s/tcp_follow) — one TCP connection as a firewall between its ends sees it
- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [ssh_server_transport](https://segments.rs/s/ssh_server_transport) — the server's side of SSH's transport
- [ssh_transport](https://segments.rs/s/ssh_transport) — SSH's key exchange and transport
- [tcp_wire](https://segments.rs/s/tcp_wire) — TCP segments and their options, for tunnels and raw sockets
- [telnet_wire](https://segments.rs/s/telnet_wire) — Telnet's bytes and options (RFC 854, RFC 1123)
- [tfrc](https://segments.rs/s/tfrc) — how fast a sender may go when packets get lost (RFC 5348)
