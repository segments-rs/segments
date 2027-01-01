<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# iptfsd

iptfsd is one end of a tunnel for IP packets whose datagrams all have one size and leave at a steady rate, whether or not there is anything to send (IP-TFS, RFC 9347).

Who watches the line learns that there is a tunnel, and nothing of how much goes through it, or when. The packets are ESP (RFC 4303) with AES-GCM (RFC 4106) in UDP (RFC 3948), so the other end can be Linux's own IPsec. That one sends only when it has something to send, so its direction isn't hidden: for both, use iptfsd at both ends.

- Package: <https://segments.rs/s/iptfsd>
- Specs: [RFC 7296](https://qed.re/rfc/#7296), [RFC 3948](https://qed.re/rfc/#3948), [RFC 4106](https://qed.re/rfc/#4106), [RFC 4303](https://qed.re/rfc/#4303), [RFC 5348](https://qed.re/rfc/#5348), [RFC 9347](https://qed.re/rfc/#9347)
- Targets: `//net/iptfsd:iptfsd`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/iptfsd).

## See also

- [aggfrag](https://segments.rs/s/aggfrag) — packets joined, cut and padded to one size, for IP-TFS (RFC 9347)
- [esp](https://segments.rs/s/esp) — the packets of an IPsec tunnel, with AES-GCM (RFC 4303 and 4106)
- [ike](https://segments.rs/s/ike) — keys for an IPsec tunnel, agreed on with the other end (IKEv2)
- [tfrc](https://segments.rs/s/tfrc) — how fast a sender may go when packets get lost (RFC 5348)
- [settings](https://segments.rs/s/settings) — the settings that rexecd gives a program, without a heap
- [dcbx](https://segments.rs/s/dcbx) — DCBX: both ends of a link agree on what stops, for RoCE and storage
- [rattle_web_tls](https://segments.rs/s/rattle_web_tls) — an HTTPS web server
- [netprobed](https://segments.rs/s/netprobed) — ping, traceroute and more over gRPC, for clients with a certificate
- [ntsked](https://segments.rs/s/ntsked) — a key exchange server for Network Time Security
- [path_mtu](https://segments.rs/s/path_mtu) — path MTU discovery with probes, for TCP, QUIC and tunnels
- [prober](https://segments.rs/s/prober) — sends the probes of ping and traceroute, and hears the answers
- [rexec_meter](https://segments.rs/s/rexec_meter) — counts what each service of a machine does
