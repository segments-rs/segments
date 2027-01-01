<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# icmp

ICMP (RFC 792), the control messages of IPv4: what a host or a router says when it can't deliver a datagram, and what ping asks.

It reads and writes bytes, does no IO and keeps no clock. For all bytes, it is proved that `read` gives back the message that `write` wrote, that `answer` answers with what was asked and with nothing else, and that `error` never makes an error about an error, or about a datagram that went to many hosts. - `Message` has all messages of RFC 792.

- Package: <https://segments.rs/s/icmp>
- Specs: [RFC 792](https://qed.re/rfc/792/), [RFC 1122](https://qed.re/rfc/#1122), [RFC 1191](https://qed.re/rfc/#1191), [RFC 1812](https://qed.re/rfc/#1812), [RFC 4884](https://qed.re/rfc/#4884), [RFC 5927](https://qed.re/rfc/#5927), [RFC 6633](https://qed.re/rfc/#6633), [RFC 6918](https://qed.re/rfc/#6918)
- Targets: `//net/icmp:icmp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add icmp
```

## See also

- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [ipv4_fragments](https://segments.rs/s/ipv4_fragments) — IPv4 datagrams cut into fragments and put together again
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [networks](https://segments.rs/s/networks) — whether an address is in a network, and which networks are local
- [tftp_wire](https://segments.rs/s/tftp_wire) — TFTP packets, and which block comes next (RFC 1350, RFC 1123)
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [mqtt_wire](https://segments.rs/s/mqtt_wire) — MQTT's packets, versions 3.1.1 and 5.0
- [ndp](https://segments.rs/s/ndp) — IPv6 neighbour discovery: ask for a card or a router, and answer
- [pingd](https://segments.rs/s/pingd) — answers pings, on a raw socket that it is given
