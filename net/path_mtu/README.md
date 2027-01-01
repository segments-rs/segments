<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# path_mtu

Finds the largest packet that a path takes (path MTU discovery), for TCP, QUIC and tunnels: by probes that the other side acknowledges (RFC 8899), and with the help of routers' "packet too big" messages (RFC 1191, RFC 8201).

It sends nothing and has no clock. The owner asks `probe` when it may send, sends one packet of that size that must not be fragmented, and says what became of it. Between these calls, `size` is what every other packet may have.

- Package: <https://segments.rs/s/path_mtu>
- Specs: [RFC 8899](https://qed.re/rfc/#8899), [RFC 1191](https://qed.re/rfc/#1191), [RFC 8200](https://qed.re/rfc/#8200), [RFC 8201](https://qed.re/rfc/#8201)
- Targets: `//net/path_mtu:path_mtu`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add path_mtu
```

## See also

- [netprobe](https://segments.rs/s/netprobe) — ping, traceroute, path MTU and more in one command
- [esp](https://segments.rs/s/esp) — the packets of an IPsec tunnel, with AES-GCM (RFC 4303 and 4106)
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [ike](https://segments.rs/s/ike) — keys for an IPsec tunnel, agreed on with the other end (IKEv2)
- [iptfsd](https://segments.rs/s/iptfsd) — a tunnel that hides how much goes through it, and when
- [ipv4_fragments](https://segments.rs/s/ipv4_fragments) — IPv4 datagrams cut into fragments and put together again
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [mqtt_wire](https://segments.rs/s/mqtt_wire) — MQTT's packets, versions 3.1.1 and 5.0
