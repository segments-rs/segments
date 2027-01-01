<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# svcb

SVCB and HTTPS records (RFC 9460) for a client: which hosts offer a service, over which protocols and ports, before it connects to any.

No IO and no heap: the caller asks its resolver, and connects. 1. `https_name` gives the name to ask for, or `query_name` for another scheme than `https`.

- Package: <https://segments.rs/s/svcb>
- Specs: [RFC 9460](https://qed.re/rfc/9460/)
- Targets: `//net/svcb:svcb`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add svcb
```

## See also

- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [zone_rules](https://segments.rs/s/zone_rules) — whether both sides of a DNS delegation agree, and other rules for a zone
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [git_https](https://segments.rs/s/git_https) — git fetch and push over HTTPS
- [host_table](https://segments.rs/s/host_table) — Internet host tables, HOSTS.TXT (RFC 952)
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [http_reader](https://segments.rs/s/http_reader) — HTTP/1.1 responses of any length (RFC 9112)
