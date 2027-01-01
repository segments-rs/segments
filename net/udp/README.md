<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# udp

UDP (RFC 768) over IPv4 and IPv6, for programs that make or read whole packets: what a sender writes before its data, and which datagrams a receiver may take.

It reads and writes bytes and does no IO. For every pair of addresses, all ports and any data, it is proved that `receive` takes what `send` wrote, with the same ports and size, and that `send` leaves the data as it was. Over IPv4 it is also proved that the checksum is the one that RFC 768 describes, and that `receive` takes a datagram exactly if it is good in the RFC's words.

- Package: <https://segments.rs/s/udp>
- Specs: [RFC 768](https://qed.re/rfc/768/), [RFC 7450](https://qed.re/rfc/#7450), [RFC 8200](https://qed.re/rfc/#8200), [RFC 2675](https://qed.re/rfc/#2675), [RFC 6935](https://qed.re/rfc/#6935), [RFC 9868](https://qed.re/rfc/#9868)
- Targets: `//net/udp:udp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add udp
```

## See also

- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [tcp_wire](https://segments.rs/s/tcp_wire) — TCP segments and their options, for tunnels and raw sockets
- [roce_wire](https://segments.rs/s/roce_wire) — RoCE v2 packets: RDMA over UDP, with headers and invariant check
- [ethernet](https://segments.rs/s/ethernet) — Ethernet frames: headers, VLAN tags, padding and the check at the end
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [tftp_wire](https://segments.rs/s/tftp_wire) — TFTP packets, and which block comes next (RFC 1350, RFC 1123)
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
