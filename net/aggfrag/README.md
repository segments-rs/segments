<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# aggfrag

The payloads of IP Traffic Flow Security, IP-TFS (RFC 9347): an ESP tunnel whose packets all have one size and leave at a steady rate, so that nobody on the way sees how much is sent, or when.

IP packets are joined, cut and padded to fill each payload, and put together again at the other end. It does no IO and no encryption: ESP carries what it makes. - `Sender` holds the packets that wait, and fills one payload after the other with them.

- Package: <https://segments.rs/s/aggfrag>
- Specs: [RFC 9347](https://qed.re/rfc/#9347)
- Targets: `//net/aggfrag:aggfrag`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add aggfrag
```

## See also

- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [iptfsd](https://segments.rs/s/iptfsd) — a tunnel that hides how much goes through it, and when
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
- [esp](https://segments.rs/s/esp) — the packets of an IPsec tunnel, with AES-GCM (RFC 4303 and 4106)
- [ipv4_fragments](https://segments.rs/s/ipv4_fragments) — IPv4 datagrams cut into fragments and put together again
- [ipv4_options](https://segments.rs/s/ipv4_options) — the options of IPv4's header: routes, time stamps, security
- [mqtt_wire](https://segments.rs/s/mqtt_wire) — MQTT's packets, versions 3.1.1 and 5.0
- [netset](https://segments.rs/s/netset) — network interfaces, addresses and routes, from a file
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [networks](https://segments.rs/s/networks) — whether an address is in a network, and which networks are local
- [path_mtu](https://segments.rs/s/path_mtu) — path MTU discovery with probes, for TCP, QUIC and tunnels
