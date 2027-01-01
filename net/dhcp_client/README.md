<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dhcp_client

A DHCP client (RFC 2131): it gets an address from a server, keeps it for as long as the server lets it, and gives it back.

It does no IO and has no clock: it is told what came and what time it is, and says what to send and when to be called again. Proved: `lease` never gives an address whose time is over. Only a server's answer to this client's own question, with the same number and for the same card, changes anything.

- Package: <https://segments.rs/s/dhcp_client>
- Specs: [RFC 2131](https://qed.re/rfc/#2131)
- Targets: `//net/dhcp_client:dhcp_client`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dhcp_client
```

## See also

- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [slaac](https://segments.rs/s/slaac) — IPv6 addresses without a server: a station makes its own, and keeps them
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [netset](https://segments.rs/s/netset) — network interfaces, addresses and routes, from a file
- [networks](https://segments.rs/s/networks) — whether an address is in a network, and which networks are local
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
