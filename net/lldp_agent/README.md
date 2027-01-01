<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# lldp_agent

When to send LLDP frames, and which neighbours are still there (IEEE 802.1AB, 9).

It does no IO and has no clock: it is told what came and what time it is. [lldp_wire](/s/lldp_wire) reads and writes the frames. - `Sender` says when to send.

- Package: <https://segments.rs/s/lldp_agent>
- Targets: `//net/lldp_agent:lldp_agent`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add lldp_agent
```

## See also

- [lldp_wire](https://segments.rs/s/lldp_wire) — LLDP frames: who is at the other end of a cable, and what it can do
- [neighbor](https://segments.rs/s/neighbor) — Remembers which card has an address, and when to ask again
- [arp](https://segments.rs/s/arp) — ARP messages: ask who has an IPv4 address, answer, and notice conflicts
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [icmp](https://segments.rs/s/icmp) — ICMP for IPv4: errors, pings, time stamps and redirects
- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [prober](https://segments.rs/s/prober) — sends the probes of ping and traceroute, and hears the answers
- [probing](https://segments.rs/s/probing) — what ping and traceroute send, and which packet answers it
- [tfrc](https://segments.rs/s/tfrc) — how fast a sender may go when packets get lost (RFC 5348)
- [tftp_wire](https://segments.rs/s/tftp_wire) — TFTP packets, and which block comes next (RFC 1350, RFC 1123)
- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
