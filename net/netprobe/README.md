<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# netprobe

netprobe asks the network: whether a host answers, over which routers packets go there, how large they may be, and how long a TCP connection takes.

rexecd once FILE netprobe ping example.org rexecd once FILE netprobe trace --names 2001:db8::7 rexecd once FILE netprobe trace --tcp 443 example.org rexecd once FILE netprobe mtu example.org netprobe connect example.org 443 netprobe resolve example.org Echo requests need raw sockets, and a Rattle program can't open one. So `ping`, `trace` and `mtu` want to be started with them, as rexecd does (rexec/README.md): one for ICMP and one for ICMPv6, among the descriptors from 3 to 7. `connect` and `resolve` need none.

- Package: <https://segments.rs/s/netprobe>
- Specs: [RFC 791](https://qed.re/rfc/791/), [RFC 8200](https://qed.re/rfc/#8200)
- Targets: `//net/netprobe:netprobe`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/netprobe).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [prober](https://segments.rs/s/prober) — sends the probes of ping and traceroute, and hears the answers
- [probing](https://segments.rs/s/probing) — what ping and traceroute send, and which packet answers it
- [path_mtu](https://segments.rs/s/path_mtu) — path MTU discovery with probes, for TCP, QUIC and tunnels
- [tcp_follow](https://segments.rs/s/tcp_follow) — one TCP connection as a firewall between its ends sees it
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [netprobed](https://segments.rs/s/netprobed) — ping, traceroute and more over gRPC, for clients with a certificate
- [nslookup](https://segments.rs/s/nslookup) — a DNS lookup tool like BIND's nslookup
- [retry_timer](https://segments.rs/s/retry_timer) — how long to wait for an answer, and when to ask again (RFC 1123, RFC 6298)
- [sock_diag](https://segments.rs/s/sock_diag) — the kernel's figures of each TCP connection
