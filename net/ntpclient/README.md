<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ntpclient

The IO of a program that asks servers for the time: the key exchange of Network Time Security over TLS, one exchange of packets, and what it shows about this machine's clock.

Each function that does IO keeps within `specs.allowed`: what `dnsclient` may do, and drawing random bytes. A program's own allowlist has to include those.

- Package: <https://segments.rs/s/ntpclient>
- Targets: `//net/ntpclient:ntpclient`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ntpclient
```

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [ntp](https://segments.rs/s/ntp) — NTP packets, offsets and which clocks agree (RFC 5905)
- [nts](https://segments.rs/s/nts) — Network Time Security's messages (RFC 8915)
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [timed](https://segments.rs/s/timed) — an NTP server with Network Time Security
- [ntsked](https://segments.rs/s/ntsked) — a key exchange server for Network Time Security
- [ntpcheck](https://segments.rs/s/ntpcheck) — checks a clock against secure time servers
- [ntskeys](https://segments.rs/s/ntskeys) — new keys for a time server's cookies
