<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# prober

The IO of ping, traceroute and a search for the path's MTU: it sends the probes that `probing` decides on, and hears the answers.

Each job is a value with a `turn`, which waits until there is something to tell. So a program can wait for its own descriptor too, such as the connection of the client that asked, and stop when that ends. A Rattle program can't open a raw socket.

- Package: <https://segments.rs/s/prober>
- Targets: `//net/prober:prober`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add prober
```

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [probing](https://segments.rs/s/probing) — what ping and traceroute send, and which packet answers it
- [netprobed](https://segments.rs/s/netprobed) — ping, traceroute and more over gRPC, for clients with a certificate
- [ssh_client](https://segments.rs/s/ssh_client) — an SSH client that runs commands and reaches further hosts
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [iptfsd](https://segments.rs/s/iptfsd) — a tunnel that hides how much goes through it, and when
- [lldp_agent](https://segments.rs/s/lldp_agent) — LLDP's timers: when to send, and which neighbours are still there
- [netprobe](https://segments.rs/s/netprobe) — ping, traceroute, path MTU and more in one command
- [pingd](https://segments.rs/s/pingd) — answers pings, on a raw socket that it is given
