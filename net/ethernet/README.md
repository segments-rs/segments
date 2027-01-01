<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ethernet

Ethernet frames, for programs that make or read whole ones: the header, VLAN tags (IEEE 802.1Q), the padding of short frames and the frame check sequence.

It reads and writes bytes and does no IO. It is proved that each header reads back as it was written, that `open` finds the data behind the tags and never outside of the frame, and that a frame with the check that `check` gives is `intact`. - `Ethernet` is the 14 bytes at the start: two addresses, and the kind of what follows.

- Package: <https://segments.rs/s/ethernet>
- Specs: [RFC 1112](https://qed.re/rfc/#1112), [RFC 2464](https://qed.re/rfc/#2464)
- Targets: `//net/ethernet:ethernet`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ethernet
```

## See also

- [crc32](https://segments.rs/s/crc32) — the checksum of gzip, ZIP and PNG
- [lldp_wire](https://segments.rs/s/lldp_wire) — LLDP frames: who is at the other end of a cable, and what it can do
- [roce_wire](https://segments.rs/s/roce_wire) — RoCE v2 packets: RDMA over UDP, with headers and invariant check
- [tcp_wire](https://segments.rs/s/tcp_wire) — TCP segments and their options, for tunnels and raw sockets
- [udp](https://segments.rs/s/udp) — UDP datagrams with their checksums, for tunnels and raw sockets
- [coap](https://segments.rs/s/coap) — CoAP messages (RFC 7252)
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [flow_control](https://segments.rs/s/flow_control) — Stops and restarts an Ethernet sender: PAUSE and priority flow control
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [git_wire](https://segments.rs/s/git_wire) — git's protocol for fetch and push
