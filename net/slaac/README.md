<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# slaac

IPv6 addresses without a server (RFC 4862): a station makes its own address on its link, and one more for each network that a router names.

It asks whether an address is free before it uses it, and gives it up when its time is over. It does no IO and has no clock: it is told what came and what time it is, and says what to do. [ndp](/s/ndp) has the messages.

- Package: <https://segments.rs/s/slaac>
- Specs: [RFC 4291](https://qed.re/rfc/#4291), [RFC 4862](https://qed.re/rfc/#4862), [RFC 5453](https://qed.re/rfc/#5453), [RFC 7217](https://qed.re/rfc/#7217), [RFC 8064](https://qed.re/rfc/#8064), [RFC 4861](https://qed.re/rfc/#4861), [RFC 6724](https://qed.re/rfc/#6724), [RFC 7527](https://qed.re/rfc/#7527), [RFC 7559](https://qed.re/rfc/#7559), [RFC 8981](https://qed.re/rfc/#8981), [RFC 9762](https://qed.re/rfc/#9762), [RFC 9915](https://qed.re/rfc/#9915)
- Targets: `//net/slaac:slaac`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add slaac
```

## See also

- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [ndp](https://segments.rs/s/ndp) — IPv6 neighbour discovery: ask for a card or a router, and answer
- [args](https://segments.rs/s/args) — command-line argument parsing
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [networks](https://segments.rs/s/networks) — whether an address is in a network, and which networks are local
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [host_lookup](https://segments.rs/s/host_lookup) — search lists, host aliases and preferred networks (RFC 1123)
- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
