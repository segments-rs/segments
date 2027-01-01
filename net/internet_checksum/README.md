<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# internet_checksum

The Internet checksum (RFC 1071), which IPv4, ICMP, UDP and TCP have in their headers, and the pseudo-headers that UDP, TCP and ICMPv6 add to it.

It is proved that `sum` is the ones' complement sum as a function of the bytes, and that what `seal` writes makes the message verify, for every message and every even place. - `seal` writes the checksum into a message, and `verifies` checks one. - `change` writes another word into a message, such as a router's time to live, and changes the checksum to fit without reading the rest.

- Package: <https://segments.rs/s/internet_checksum>
- Specs: [RFC 768](https://qed.re/rfc/768/), [RFC 1071](https://qed.re/rfc/1071/), [RFC 8200](https://qed.re/rfc/#8200), [RFC 9293](https://qed.re/rfc/#9293)
- Targets: `//net/internet_checksum:internet_checksum`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add internet_checksum
```

## See also

- [udp](https://segments.rs/s/udp) — UDP datagrams with their checksums, for tunnels and raw sockets
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [tcp_follow](https://segments.rs/s/tcp_follow) — one TCP connection as a firewall between its ends sees it
- [tcp_wire](https://segments.rs/s/tcp_wire) — TCP segments and their options, for tunnels and raw sockets
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [tfrc](https://segments.rs/s/tfrc) — how fast a sender may go when packets get lost (RFC 5348)
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
- [ethernet](https://segments.rs/s/ethernet) — Ethernet frames: headers, VLAN tags, padding and the check at the end
- [ipv4_fragments](https://segments.rs/s/ipv4_fragments) — IPv4 datagrams cut into fragments and put together again
- [netprobe](https://segments.rs/s/netprobe) — ping, traceroute, path MTU and more in one command
