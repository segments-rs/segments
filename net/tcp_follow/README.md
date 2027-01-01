<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tcp_follow

Follows one TCP connection from the middle, as a firewall or a packet capture sees it: whether a segment belongs to it, and whether it is opening, open, closing or over.

The crate `conntrack` keeps a table of many. The one in the middle doesn't know which segments arrive, so it goes by what each side may send at all (RFC 9293, 3.4 and 3.8): - No side sends further than the largest window that the other one offered, or one byte more, to probe a window of 0. - No side sends again what ends more than one window behind its newest byte, as all of that was acknowledged.

- Package: <https://segments.rs/s/tcp_follow>
- Specs: [RFC 5961](https://qed.re/rfc/#5961), [RFC 7323](https://qed.re/rfc/#7323), [RFC 9293](https://qed.re/rfc/#9293), [RFC 5927](https://qed.re/rfc/#5927)
- Targets: `//net/tcp_follow:tcp_follow`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tcp_follow
```

## See also

- [sequence_number](https://segments.rs/s/sequence_number) — numbers that start again at 0 (RFC 1982)
- [tcp_wire](https://segments.rs/s/tcp_wire) — TCP segments and their options, for tunnels and raw sockets
- [internet_checksum](https://segments.rs/s/internet_checksum) — the checksum of IPv4, ICMP, UDP and TCP (RFC 1071)
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [netprobe](https://segments.rs/s/netprobe) — ping, traceroute, path MTU and more in one command
- [roce_wire](https://segments.rs/s/roce_wire) — RoCE v2 packets: RDMA over UDP, with headers and invariant check
- [sock_diag](https://segments.rs/s/sock_diag) — the kernel's figures of each TCP connection
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [ethernet](https://segments.rs/s/ethernet) — Ethernet frames: headers, VLAN tags, padding and the check at the end
- [ipv4_fragments](https://segments.rs/s/ipv4_fragments) — IPv4 datagrams cut into fragments and put together again
- [ipwire](https://segments.rs/s/ipwire) — IP, ICMP, UDP and TCP headers and checksums, for ping and traceroute
- [ssh_keys](https://segments.rs/s/ssh_keys) — SSH host keys, known_hosts and SSHFP
