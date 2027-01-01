<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ndp

IPv6 neighbour discovery (RFC 4861): which card has this address, who is the router, and which addresses are on this link.

It reads and writes the messages, which are ICMPv6, and does no IO. It is proved that what `receive` takes had the checksum and the hop limit that RFC 4861 wants, so that it came from this link; that what is read are the bytes at the places of the RFC; and that each message that is written has its checksum and reads back. - `receive` checks a message and reads it.

- Package: <https://segments.rs/s/ndp>
- Specs: [RFC 4861](https://qed.re/rfc/#4861), [RFC 3971](https://qed.re/rfc/#3971), [RFC 4291](https://qed.re/rfc/#4291), [RFC 4862](https://qed.re/rfc/#4862), [RFC 8106](https://qed.re/rfc/#8106)
- Targets: `//net/ndp:ndp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ndp
```

## See also

- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [roce_wire](https://segments.rs/s/roce_wire) — RoCE v2 packets: RDMA over UDP, with headers and invariant check
- [ssh_config](https://segments.rs/s/ssh_config) — what ~/.ssh/config says of a host
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
