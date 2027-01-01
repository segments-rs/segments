<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# rtnetlink

Network interfaces, their addresses, and routes, as Linux takes and tells them over a netlink socket of the family NETLINK_ROUTE (0).

`ip link`, `ip address` and `ip route` ask the same way (netlink(7), rtnetlink(7)). Sans IO: the caller has the socket, from `socket(AF_NETLINK, SOCK_RAW, 0)`. It sends a message, and gives all that it receives to `Messages`.

- Package: <https://segments.rs/s/rtnetlink>
- Targets: `//net/rtnetlink:rtnetlink`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add rtnetlink
```

## See also

- [netset](https://segments.rs/s/netset) — network interfaces, addresses and routes, from a file
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [networks](https://segments.rs/s/networks) — whether an address is in a network, and which networks are local
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [ethernet](https://segments.rs/s/ethernet) — Ethernet frames: headers, VLAN tags, padding and the check at the end
- [flow_control](https://segments.rs/s/flow_control) — Stops and restarts an Ethernet sender: PAUSE and priority flow control
- [host_lookup](https://segments.rs/s/host_lookup) — search lists, host aliases and preferred networks (RFC 1123)
- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
