<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# mqtt_wire

MQTT's packets, versions 3.1.1 and 5.0 (OASIS standards), read and written.

`head` says how long the packet at the start of a stream is, `read` reads a whole one, and `write` writes one. Both refuse what the standard forbids in a packet by itself: reserved flags, topics and filters that aren't, reason codes and properties in the wrong packet, properties that come twice. It is proved that `read` takes exactly the packets that keep to these rules, and that what `write` writes reads back as the same packet.

- Package: <https://segments.rs/s/mqtt_wire>
- Targets: `//net/mqtt_wire:mqtt_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add mqtt_wire
```

## See also

- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [lldp_wire](https://segments.rs/s/lldp_wire) — LLDP frames: who is at the other end of a cable, and what it can do
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
