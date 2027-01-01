<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# probing

Decides what ping, traceroute and a search for the path's largest packet send, when they send it, and whether a packet answers it.

It does no IO: `//net/prober` has the sockets. A raw ICMP socket sees the answers to every program on the machine. So a probe carries an identifier and a token that are drawn for one run, and `answer` takes only what has them, or what quotes a packet that went to our target.

- Package: <https://segments.rs/s/probing>
- Targets: `//net/probing:probing`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add probing
```

## See also

- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [networks](https://segments.rs/s/networks) — whether an address is in a network, and which networks are local
- [retry_timer](https://segments.rs/s/retry_timer) — how long to wait for an answer, and when to ask again (RFC 1123, RFC 6298)
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [netprobe](https://segments.rs/s/netprobe) — ping, traceroute, path MTU and more in one command
- [netprobed](https://segments.rs/s/netprobed) — ping, traceroute and more over gRPC, for clients with a certificate
- [prober](https://segments.rs/s/prober) — sends the probes of ping and traceroute, and hears the answers
- [sock_diag](https://segments.rs/s/sock_diag) — the kernel's figures of each TCP connection
- [lldp_agent](https://segments.rs/s/lldp_agent) — LLDP's timers: when to send, and which neighbours are still there
- [tfrc](https://segments.rs/s/tfrc) — how fast a sender may go when packets get lost (RFC 5348)
- [tftp_wire](https://segments.rs/s/tftp_wire) — TFTP packets, and which block comes next (RFC 1350, RFC 1123)
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
