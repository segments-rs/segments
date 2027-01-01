<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# neighbor

What a station knows about one neighbour on its link: the card that has an address, how sure that is, and when to ask again.

It is the state machine of IPv6 (RFC 4861, 7.3), and serves IPv4 with ARP as well. It does no IO and has no clock. `wake` says when to ask, and whom.

- Package: <https://segments.rs/s/neighbor>
- Specs: [RFC 4861](https://qed.re/rfc/#4861)
- Targets: `//net/neighbor:neighbor`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add neighbor
```

## See also

- [lldp_agent](https://segments.rs/s/lldp_agent) — LLDP's timers: when to send, and which neighbours are still there
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [git_wire](https://segments.rs/s/git_wire) — git's protocol for fetch and push
- [ndp](https://segments.rs/s/ndp) — IPv6 neighbour discovery: ask for a card or a router, and answer
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
