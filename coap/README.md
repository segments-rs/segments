<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# coap

CoAP (RFC 7252) messages, sans IO: what a device and a server say inside DTLS records (coaps, section 9).

- `parse` reads a message (section 3): version 1, type, token of at most 8 bytes, code, message ID, options with their delta and length encoding (3.1), and a payload after the 0xFF marker; anything else is a format error, which a confirmable message answers with a Reset (4.2). - `Writer` writes one: header, token, options in ascending order, payload.

- Package: <https://segments.rs/s/coap>
- Specs: [RFC 7252](https://qed.re/rfc/#7252), [RFC 7390](https://qed.re/rfc/#7390), [RFC 7641](https://qed.re/rfc/#7641), [RFC 7959](https://qed.re/rfc/#7959), [RFC 8613](https://qed.re/rfc/#8613), [RFC 8974](https://qed.re/rfc/#8974), [RFC 9175](https://qed.re/rfc/#9175), [RFC 9876](https://qed.re/rfc/#9876), [RFC 10020](https://qed.re/rfc/#10020), [RFC 6690](https://qed.re/rfc/#6690)
- Targets: `//coap:coap`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add coap
```

## See also

- [mqtt_wire](https://segments.rs/s/mqtt_wire) — MQTT's packets, versions 3.1.1 and 5.0
- [telnet_wire](https://segments.rs/s/telnet_wire) — Telnet's bytes and options (RFC 854, RFC 1123)
- [dhcp6_wire](https://segments.rs/s/dhcp6_wire) — DHCP messages for IPv6: read and write them, with their options
- [dhcp_wire](https://segments.rs/s/dhcp_wire) — DHCP messages for IPv4: read and write them, with their options
- [ftp_wire](https://segments.rs/s/ftp_wire) — FTP replies and commands (RFC 959, RFC 1123)
- [git_wire](https://segments.rs/s/git_wire) — git's protocol for fetch and push
- [lldp_wire](https://segments.rs/s/lldp_wire) — LLDP frames: who is at the other end of a cable, and what it can do
- [ssh_wire](https://segments.rs/s/ssh_wire) — SSH's strings and numbers
- [conntrack](https://segments.rs/s/conntrack) — connection tracking for a firewall, over TCP, UDP and ICMP
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [dhcp6_client](https://segments.rs/s/dhcp6_client) — A DHCPv6 client: gets an IPv6 address or a prefix, and keeps it
- [dhcp_client](https://segments.rs/s/dhcp_client) — A DHCP client: gets an IPv4 address, renews it, and gives it back
