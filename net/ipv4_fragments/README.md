<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ipv4_fragments

IPv4 datagrams cut into fragments for a network that takes no larger packets, and put together again (RFC 791, 3.2).

It works on bytes, does no IO and keeps no clock. For all bytes, it is proved that each function does what the definitions say, and that fragments of a datagram, in any order and with some of them twice, are complete once all have come, and give back its data, its options and its header. - `packet` makes a datagram from a header, options and data, with the sizes and the checksum.

- Package: <https://segments.rs/s/ipv4_fragments>
- Specs: [RFC 791](https://qed.re/rfc/791/)
- Targets: `//net/ipv4_fragments:ipv4_fragments`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ipv4_fragments
```

## See also

- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [pingd](https://segments.rs/s/pingd) — answers pings, on a raw socket that it is given
- [roce_wire](https://segments.rs/s/roce_wire) — RoCE v2 packets: RDMA over UDP, with headers and invariant check
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [netprobe](https://segments.rs/s/netprobe) — ping, traceroute, path MTU and more in one command
- [netset](https://segments.rs/s/netset) — network interfaces, addresses and routes, from a file
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
