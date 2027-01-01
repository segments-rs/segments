<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tfrc

TCP-friendly rate control (TFRC, RFC 5348): how fast a sender may go, from how many of its packets get lost and how long they take there and back.

It gives way to other traffic as TCP does, and changes its rate more smoothly. - `Losses` is for the end that receives. It finds out from the packets' numbers which ones are missing, and says how often packets get lost.

- Package: <https://segments.rs/s/tfrc>
- Specs: [RFC 5348](https://qed.re/rfc/#5348)
- Targets: `//net/tfrc:tfrc`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tfrc
```

## See also

- [int_math](https://segments.rs/s/int_math) — midpoint, square root and more, without overflow
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [netprobe](https://segments.rs/s/netprobe) — ping, traceroute, path MTU and more in one command
- [retry_timer](https://segments.rs/s/retry_timer) — how long to wait for an answer, and when to ask again (RFC 1123, RFC 6298)
- [flow_control](https://segments.rs/s/flow_control) — Stops and restarts an Ethernet sender: PAUSE and priority flow control
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [lldp_agent](https://segments.rs/s/lldp_agent) — LLDP's timers: when to send, and which neighbours are still there
- [prober](https://segments.rs/s/prober) — sends the probes of ping and traceroute, and hears the answers
- [probing](https://segments.rs/s/probing) — what ping and traceroute send, and which packet answers it
- [sock_diag](https://segments.rs/s/sock_diag) — the kernel's figures of each TCP connection
