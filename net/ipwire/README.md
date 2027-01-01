<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ipwire

The headers of IPv4, IPv6, ICMP, UDP and TCP packets, for programs that make or read whole packets, as ping and traceroute do.

It reads and writes bytes and does no IO. It is proved that a header reads back as it was written, and that its checksum (RFC 1071, from [internet_checksum](/s/internet_checksum)) makes the message verify, for every message. - `Ipv4` (RFC 791), `Ipv6` and `upper`, which walks over the extension headers (RFC 8200).

- Package: <https://segments.rs/s/ipwire>
- Specs: [RFC 791](https://qed.re/rfc/791/), [RFC 792](https://qed.re/rfc/792/), [RFC 3032](https://qed.re/rfc/#3032), [RFC 4443](https://qed.re/rfc/#4443), [RFC 4950](https://qed.re/rfc/#4950), [RFC 8200](https://qed.re/rfc/#8200), [RFC 768](https://qed.re/rfc/768/), [RFC 1071](https://qed.re/rfc/1071/), [RFC 4884](https://qed.re/rfc/#4884), [RFC 5837](https://qed.re/rfc/#5837), [RFC 9293](https://qed.re/rfc/#9293)
- Targets: `//net/ipwire:ipwire`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ipwire
```

## See also

- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [tcp_wire](https://segments.rs/s/tcp_wire) — TCP segments and their options, for tunnels and raw sockets
- [udp](https://segments.rs/s/udp) — UDP datagrams with their checksums, for tunnels and raw sockets
- [ipv4_fragments](https://segments.rs/s/ipv4_fragments) — IPv4 datagrams cut into fragments and put together again
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [pingd](https://segments.rs/s/pingd) — answers pings, on a raw socket that it is given
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [esp](https://segments.rs/s/esp) — the packets of an IPsec tunnel, with AES-GCM (RFC 4303 and 4106)
- [slaac](https://segments.rs/s/slaac) — IPv6 addresses without a server: a station makes its own, and keeps them
- [tfrc](https://segments.rs/s/tfrc) — how fast a sender may go when packets get lost (RFC 5348)
