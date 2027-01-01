<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# roce_wire

The packets of RoCE v2, which carry remote direct memory access (RDMA) over UDP and IP: InfiniBand's transport headers, and the invariant check (ICRC) at the end.

It reads and writes bytes and does no IO. It is proved that each header reads back as it was written, that `open` finds the data of a packet behind the headers that its operation has, and never outside of the packet, and that a packet that `seal` closed is `intact`. - `Base` is the header that every packet has (BTH).

- Package: <https://segments.rs/s/roce_wire>
- Targets: `//net/roce_wire:roce_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add roce_wire
```

## See also

- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [tcp_wire](https://segments.rs/s/tcp_wire) — TCP segments and their options, for tunnels and raw sockets
- [udp](https://segments.rs/s/udp) — UDP datagrams with their checksums, for tunnels and raw sockets
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [ethernet](https://segments.rs/s/ethernet) — Ethernet frames: headers, VLAN tags, padding and the check at the end
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [ipv4_fragments](https://segments.rs/s/ipv4_fragments) — IPv4 datagrams cut into fragments and put together again
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [ndp](https://segments.rs/s/ndp) — IPv6 neighbour discovery: ask for a card or a router, and answer
