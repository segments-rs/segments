<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dhcp_wire

The messages of DHCP for IPv4 (RFC 2131 and 2132), with which a station gets its address: the fixed part and the options.

It reads and writes bytes and does no IO. It is proved that the fixed part reads back as it was written, that an option that `put` wrote is the one that `option` finds there, with the same data, and that nothing outside of a message is ever read. - `Dhcp` is the fixed part, 240 bytes with the number that says that options follow.

- Package: <https://segments.rs/s/dhcp_wire>
- Specs: [RFC 1542](https://qed.re/rfc/#1542), [RFC 2131](https://qed.re/rfc/#2131), [RFC 2132](https://qed.re/rfc/#2132), [RFC 3118](https://qed.re/rfc/#3118), [RFC 3396](https://qed.re/rfc/#3396)
- Targets: `//net/dhcp_wire:dhcp_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dhcp_wire
```

## See also

- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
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
