<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tftp_wire

TFTP (RFC 1350), which gives machines their first program over the network, without IO: its packets, and what the sender and the receiver of a file do next.

- `read` reads a packet. `request`, `data`, `ack` and `error` make them. - `Sender` says which block of a file to send, and `Receiver` what to do with one that came.

- Package: <https://segments.rs/s/tftp_wire>
- Specs: [RFC 1350](https://qed.re/rfc/#1350), [RFC 2347](https://qed.re/rfc/#2347), [RFC 2348](https://qed.re/rfc/#2348), [RFC 2349](https://qed.re/rfc/#2349), [RFC 1123](https://qed.re/rfc/1123/)
- Targets: `//net/tftp_wire:tftp_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tftp_wire
```

## See also

- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [netset](https://segments.rs/s/netset) — network interfaces, addresses and routes, from a file
- [roce_wire](https://segments.rs/s/roce_wire) — RoCE v2 packets: RDMA over UDP, with headers and invariant check
- [sshcopy](https://segments.rs/s/sshcopy) — copies files to and from another computer over SSH
- [tcp_wire](https://segments.rs/s/tcp_wire) — TCP segments and their options, for tunnels and raw sockets
- [udp](https://segments.rs/s/udp) — UDP datagrams with their checksums, for tunnels and raw sockets
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [ethernet](https://segments.rs/s/ethernet) — Ethernet frames: headers, VLAN tags, padding and the check at the end
