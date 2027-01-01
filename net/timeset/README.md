<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# timeset

timeset sets this machine's clock once, by what ntpcheck found.

ntpcheck --offset | sudo timeset ntpcheck talks to the network and needs no privilege. timeset needs one, CAP_SYS_TIME, and reads one short line. So nothing that comes from outside reaches the program that may set the clock, but for two numbers that most of the servers agree on.

- Package: <https://segments.rs/s/timeset>
- Targets: `//net/timeset:timeset`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/timeset).

## See also

- [ntpcheck](https://segments.rs/s/ntpcheck) — checks a clock against secure time servers
- [ntp](https://segments.rs/s/ntp) — NTP packets, offsets and which clocks agree (RFC 5905)
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [extend](https://segments.rs/s/extend) — adds time stamps and evidence to signatures
- [mirror](https://segments.rs/s/mirror) — what has to change to make one folder like another
- [netset](https://segments.rs/s/netset) — network interfaces, addresses and routes, from a file
- [ntpclient](https://segments.rs/s/ntpclient) — the time from servers, with Network Time Security
- [nts](https://segments.rs/s/nts) — Network Time Security's messages (RFC 8915)
- [ntsked](https://segments.rs/s/ntsked) — a key exchange server for Network Time Security
- [relay](https://segments.rs/s/relay) — an SMTP queue runner
- [seg_rsync](https://segments.rs/s/seg_rsync) — makes one folder like another, as rsync does
- [segnet](https://segments.rs/s/segnet) — sets up the networking bundle, as a tour or for a real name, and asks its servers
