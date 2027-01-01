<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dhcp6_wire

The messages of DHCP for IPv6 (RFC 9915), with which a station gets addresses, and a router gets prefixes: their start and their options.

It reads and writes bytes and does no IO. It is proved that `option` says exactly what stands at a place, that what `put` wrote is there as it was given, that addresses, prefixes and their groups read back as they were written, and that nothing outside of a message is ever read. - `Head` is the start: what a message is, and its number.

- Package: <https://segments.rs/s/dhcp6_wire>
- Specs: [RFC 8415](https://qed.re/rfc/#8415), [RFC 9915](https://qed.re/rfc/#9915)
- Targets: `//net/dhcp6_wire:dhcp6_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dhcp6_wire
```

## See also

- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [mqtt_wire](https://segments.rs/s/mqtt_wire) — MQTT's packets, versions 3.1.1 and 5.0
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [lldp_wire](https://segments.rs/s/lldp_wire) — LLDP frames: who is at the other end of a cable, and what it can do
- [ndp](https://segments.rs/s/ndp) — IPv6 neighbour discovery: ask for a card or a router, and answer
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [roce_wire](https://segments.rs/s/roce_wire) — RoCE v2 packets: RDMA over UDP, with headers and invariant check
