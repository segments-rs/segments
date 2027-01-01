<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# nts

Network Time Security for NTP (RFC 8915), for a client and a server: it shows a client that the time comes from the server it asked, and that nobody changed it on the way.

It has two parts. A TLS connection to port 4460 comes first (`ke`), which gives the client two keys and eight cookies. Then come ordinary NTP packets (`packet`), each with a cookie that the client hasn't used and a MAC over all of it.

- Package: <https://segments.rs/s/nts>
- Specs: [RFC 7822](https://qed.re/rfc/#7822), [RFC 8915](https://qed.re/rfc/#8915)
- Targets: `//net/nts:nts`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add nts
```

## See also

- [aes](https://segments.rs/s/aes) — AES-GCM, AES-CBC and AES key wrap
- [siv](https://segments.rs/s/siv) — AES-SIV, encryption that survives a repeated nonce
- [ntp](https://segments.rs/s/ntp) — NTP packets, offsets and which clocks agree (RFC 5905)
- [ntpclient](https://segments.rs/s/ntpclient) — the time from servers, with Network Time Security
- [ntsked](https://segments.rs/s/ntsked) — a key exchange server for Network Time Security
- [timed](https://segments.rs/s/timed) — an NTP server with Network Time Security
- [ntpcheck](https://segments.rs/s/ntpcheck) — checks a clock against secure time servers
- [ntskeys](https://segments.rs/s/ntskeys) — new keys for a time server's cookies
- [timeset](https://segments.rs/s/timeset) — sets the clock once, by what ntpcheck found
