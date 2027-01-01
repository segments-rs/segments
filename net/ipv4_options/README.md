<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ipv4_options

The options of IPv4's header (RFC 791): which are there, which of them go into every fragment, and what a router writes into recorded routes, source routes and time stamps.

It reads and writes bytes and does no IO. The options are the header's bytes from 20 on, up to its size. For all bytes, it is proved that each function does what the definitions say, and that no option is read past its end.

- Package: <https://segments.rs/s/ipv4_options>
- Specs: [RFC 791](https://qed.re/rfc/791/), [RFC 1108](https://qed.re/rfc/#1108), [RFC 7126](https://qed.re/rfc/#7126)
- Targets: `//net/ipv4_options:ipv4_options`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ipv4_options
```

## See also

- [ipv4_fragments](https://segments.rs/s/ipv4_fragments) — IPv4 datagrams cut into fragments and put together again
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [pingd](https://segments.rs/s/pingd) — answers pings, on a raw socket that it is given
- [tcp_wire](https://segments.rs/s/tcp_wire) — TCP segments and their options, for tunnels and raw sockets
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [netset](https://segments.rs/s/netset) — network interfaces, addresses and routes, from a file
- [roce_wire](https://segments.rs/s/roce_wire) — RoCE v2 packets: RDMA over UDP, with headers and invariant check
- [rtnetlink](https://segments.rs/s/rtnetlink) — what Linux says of its network, and how to change it
- [telnet_wire](https://segments.rs/s/telnet_wire) — Telnet's bytes and options (RFC 854, RFC 1123)
