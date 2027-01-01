<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# esp

ESP, the packets of an IPsec tunnel (RFC 4303), encrypted with AES-GCM (RFC 4106).

`Outgoing` is one direction of a tunnel at the end that sends, and `Incoming` the same direction at the other end. Both work in the caller's buffer and do no IO. Where the keys come from is not their business: IKEv2 or a file.

- Package: <https://segments.rs/s/esp>
- Specs: [RFC 4303](https://qed.re/rfc/#4303), [RFC 4106](https://qed.re/rfc/#4106), [RFC 4301](https://qed.re/rfc/#4301)
- Targets: `//net/esp:esp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add esp
```

## See also

- [replay_window](https://segments.rs/s/replay_window) — which packet numbers are new, for DTLS, SRTP and IPsec
- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [ike](https://segments.rs/s/ike) — keys for an IPsec tunnel, agreed on with the other end (IKEv2)
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [path_mtu](https://segments.rs/s/path_mtu) — path MTU discovery with probes, for TCP, QUIC and tunnels
- [ssh_cipher](https://segments.rs/s/ssh_cipher) — SSH's packets and their ciphers
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [flow_control](https://segments.rs/s/flow_control) — Stops and restarts an Ethernet sender: PAUSE and priority flow control
- [iptfsd](https://segments.rs/s/iptfsd) — a tunnel that hides how much goes through it, and when
- [mqtt_wire](https://segments.rs/s/mqtt_wire) — MQTT's packets, versions 3.1.1 and 5.0
- [tcp_wire](https://segments.rs/s/tcp_wire) — TCP segments and their options, for tunnels and raw sockets
- [udp](https://segments.rs/s/udp) — UDP datagrams with their checksums, for tunnels and raw sockets
