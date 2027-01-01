<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ntp

The Network Time Protocol, version 4 (RFC 5905): its packets and time stamps, how far a server's clock can be from ours after one exchange, and which offset to believe when several servers were asked.

Proved: the offset between the two clocks lies in the span that `Span::of` returns, whatever the delays on the way, and if more than half of the servers are right, it lies in the span that `agree` returns. So late time stamps and slow networks make a span wider, but never wrong. Whether the servers are right, nothing here can tell.

- Package: <https://segments.rs/s/ntp>
- Specs: [RFC 5905](https://qed.re/rfc/#5905)
- Targets: `//net/ntp:ntp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ntp
```

## See also

- [ntpcheck](https://segments.rs/s/ntpcheck) — checks a clock against secure time servers
- [timed](https://segments.rs/s/timed) — an NTP server with Network Time Security
- [ntpclient](https://segments.rs/s/ntpclient) — the time from servers, with Network Time Security
- [timeset](https://segments.rs/s/timeset) — sets the clock once, by what ntpcheck found
- [nts](https://segments.rs/s/nts) — Network Time Security's messages (RFC 8915)
- [ntsked](https://segments.rs/s/ntsked) — a key exchange server for Network Time Security
- [ntskeys](https://segments.rs/s/ntskeys) — new keys for a time server's cookies
