<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# lldp_wire

LLDP frames (IEEE 802.1AB): with them each station on a link tells the one at the other end who it is and what it can do.

It reads and writes the data of a frame and does no IO. It is proved that `part` says exactly what stands at a place, that what `put` wrote is there as it was given and nothing else changed, and that `Station::read` takes only frames that begin with the three parts that the standard wants, in their order. - `Station::read` checks a whole frame, and finds the names of the station and of its port, and how long it may be believed.

- Package: <https://segments.rs/s/lldp_wire>
- Targets: `//net/lldp_wire:lldp_wire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add lldp_wire
```

## See also

- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [ethernet](https://segments.rs/s/ethernet) — Ethernet frames: headers, VLAN tags, padding and the check at the end
- [lldp_agent](https://segments.rs/s/lldp_agent) — LLDP's timers: when to send, and which neighbours are still there
- [mqtt_wire](https://segments.rs/s/mqtt_wire) — MQTT's packets, versions 3.1.1 and 5.0
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
