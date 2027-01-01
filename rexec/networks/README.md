<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# networks

Decides whether an IP address is in a network, and whether it is local: of the machine itself, or of a network that the internet has no way to.

A service can take connections from such addresses alone. An address is its 4 or 16 bytes, as they are on the wire. **Local says where the last hop is, not who asks.**

- Package: <https://segments.rs/s/networks>
- Targets: `//rexec/networks:networks`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add networks
```

## See also

- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
- [netset](https://segments.rs/s/netset) — network interfaces, addresses and routes, from a file
- [rtnetlink](https://segments.rs/s/rtnetlink) — what Linux says of its network, and how to change it
- [slaac](https://segments.rs/s/slaac) — IPv6 addresses without a server: a station makes its own, and keeps them
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
- [host_lookup](https://segments.rs/s/host_lookup) — search lists, host aliases and preferred networks (RFC 1123)
- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [ipv4_fragments](https://segments.rs/s/ipv4_fragments) — IPv4 datagrams cut into fragments and put together again
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
