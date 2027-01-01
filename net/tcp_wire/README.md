<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tcp_wire

TCP's segments (RFC 9293) over IPv4 and IPv6, for programs that make or read whole packets: the header, its options, and which segments a receiver may take.

It reads and writes bytes and does no IO. It is proved that `receive` takes what `send` wrote, with the same header, that `send` leaves the options and the data as they were, and that the options which `opening` and `stamped` write read back. - `send` writes the 20 bytes of the header with the checksum, and `receive` says why it refuses a segment.

- Package: <https://segments.rs/s/tcp_wire>
- Specs: [RFC 2018](https://qed.re/rfc/#2018), [RFC 7323](https://qed.re/rfc/#7323), [RFC 9293](https://qed.re/rfc/#9293)
- Targets: `//net/tcp_wire:tcp_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tcp_wire
```

## See also

- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [tcp_follow](https://segments.rs/s/tcp_follow) — one TCP connection as a firewall between its ends sees it
- [udp](https://segments.rs/s/udp) — UDP datagrams with their checksums, for tunnels and raw sockets
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [roce_wire](https://segments.rs/s/roce_wire) — RoCE v2 packets: RDMA over UDP, with headers and invariant check
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [ethernet](https://segments.rs/s/ethernet) — Ethernet frames: headers, VLAN tags, padding and the check at the end
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [telnet_wire](https://segments.rs/s/telnet_wire) — Telnet's bytes and options (RFC 854, RFC 1123)
- [tftp_wire](https://segments.rs/s/tftp_wire) — TFTP packets, and which block comes next (RFC 1350, RFC 1123)
