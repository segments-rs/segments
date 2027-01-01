<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# retry_timer

How long to wait for an answer before asking again, over a network that may lose either.

The wait adapts to the network: it follows the times that answers took, and doubles after each one that didn't come (RFC 1123 sections 4.2.3.2 and 6.1.3.3). It always stays between two bounds. The estimate is that of RFC 6298, which TCP uses.

- Package: <https://segments.rs/s/retry_timer>
- Specs: [RFC 6298](https://qed.re/rfc/#6298), [RFC 1123](https://qed.re/rfc/1123/)
- Targets: `//net/retry_timer:retry_timer`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add retry_timer
```

## See also

- [probing](https://segments.rs/s/probing) — what ping and traceroute send, and which packet answers it
- [netprobe](https://segments.rs/s/netprobe) — ping, traceroute, path MTU and more in one command
- [sock_diag](https://segments.rs/s/sock_diag) — the kernel's figures of each TCP connection
- [tfrc](https://segments.rs/s/tfrc) — how fast a sender may go when packets get lost (RFC 5348)
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [git_wire](https://segments.rs/s/git_wire) — git's protocol for fetch and push
- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [rsync_wire](https://segments.rs/s/rsync_wire) — rsync protocol 27 checksum sets on the wire
- [udp](https://segments.rs/s/udp) — UDP datagrams with their checksums, for tunnels and raw sockets
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
