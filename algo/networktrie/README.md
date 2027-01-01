<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# network_trie

A table of IP networks, such as `10.0.0.0/12`, that finds the longest one an address is in.

This is how a router picks a route, a firewall its rule, and a name server the answer for a part of the world. [`NetworkTrie::find`] also says how far around the address that is so: every address that begins with as many of its bits is in the same longest network. A cache can keep the answer for all of them, as DNS resolvers do (RFC 7871).

- Package: <https://segments.rs/s/network_trie>
- Specs: [RFC 7871](https://qed.re/rfc/#7871)
- Targets: `//algo/networktrie:network_trie`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add network_trie
```

## See also

- [networks](https://segments.rs/s/networks) — whether an address is in a network, and which networks are local
- [prefix_trie](https://segments.rs/s/prefix_trie) — the longest prefix of a text, and all keys that begin with one
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [name_index](https://segments.rs/s/name_index) — which item has a name, for tables without duplicates
- [netset](https://segments.rs/s/netset) — network interfaces, addresses and routes, from a file
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [ndp](https://segments.rs/s/ndp) — IPv6 neighbour discovery: ask for a card or a router, and answer
- [rtnetlink](https://segments.rs/s/rtnetlink) — what Linux says of its network, and how to change it
