<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# conntrack

Connection tracking for a firewall: lets in what belongs to connections that were opened from inside, over TCP, UDP and ICMP echo, and nothing else.

A program gives it each packet's addresses and ports, and the time; it does no IO. What is proved, whatever packets come in whatever order: - A packet that may not open a connection passes only if exactly its addresses and ports are in the table, and their time hasn't run out. They are there only because a packet that was allowed to open a connection did.

- Package: <https://segments.rs/s/conntrack>
- Specs: [RFC 4291](https://qed.re/rfc/#4291), [RFC 4787](https://qed.re/rfc/#4787), [RFC 5382](https://qed.re/rfc/#5382), [RFC 5508](https://qed.re/rfc/#5508), [RFC 7857](https://qed.re/rfc/#7857)
- Targets: `//net/conntrack:conntrack`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add conntrack
```

## See also

- [siphash](https://segments.rs/s/siphash) — SipHash-2-4, a keyed hash for short data
- [tcp_follow](https://segments.rs/s/tcp_follow) — one TCP connection as a firewall between its ends sees it
- [args](https://segments.rs/s/args) — command-line argument parsing
- [slaac](https://segments.rs/s/slaac) — IPv6 addresses without a server: a station makes its own, and keeps them
- [sock_diag](https://segments.rs/s/sock_diag) — the kernel's figures of each TCP connection
- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [netprobe](https://segments.rs/s/netprobe) — ping, traceroute, path MTU and more in one command
- [tfrc](https://segments.rs/s/tfrc) — how fast a sender may go when packets get lost (RFC 5348)
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
