<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# host_lookup

The names to look up for what a person typed, and the order in which to try the addresses that were found (RFC 1123 sections 6.1.3.4 and 6.1.4.3).

No IO. - `expand` makes the names to ask for, by a search list. A name with a dot at its end is complete, and stays as it is.

- Package: <https://segments.rs/s/host_lookup>
- Specs: [RFC 1123](https://qed.re/rfc/1123/)
- Targets: `//net/host_lookup:host_lookup`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add host_lookup
```

## See also

- [networks](https://segments.rs/s/networks) — whether an address is in a network, and which networks are local
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
- [netprobe](https://segments.rs/s/netprobe) — ping, traceroute, path MTU and more in one command
- [netset](https://segments.rs/s/netset) — network interfaces, addresses and routes, from a file
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [rtnetlink](https://segments.rs/s/rtnetlink) — what Linux says of its network, and how to change it
- [slaac](https://segments.rs/s/slaac) — IPv6 addresses without a server: a station makes its own, and keeps them
- [ssh_dial](https://segments.rs/s/ssh_dial) — connections to SSH hosts, also over other hosts
- [ssh_keys](https://segments.rs/s/ssh_keys) — SSH host keys, known_hosts and SSHFP
