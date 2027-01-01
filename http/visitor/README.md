<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# log_visitor

What an access log says of a request that the client wrote: its target, whole, and who asked, the Referer and the User-Agent, as ` "REFERER" "USER-AGENT"`.

The contract of `clean` says that what goes between the quotes is printable ASCII with no quote and no backslash, so a client can't end its field, start a line of its own, or send a terminal an escape. Both are kept whole, a Referer with its query, up to `FIELD` bytes. `clean_target` says the same of the target, which has no quotes around it and so no spaces in it either.

- Package: <https://segments.rs/s/log_visitor>
- Specs: [RFC 9110](https://qed.re/rfc/#9110)
- Targets: `//http/visitor:log_visitor`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add log_visitor
```

## See also

- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
- [client_output](https://segments.rs/s/client_output) — Exit codes and safe terminal output for clients
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [oauth_token](https://segments.rs/s/oauth_token) — OAuth token requests, answers, and when to refresh
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [client_dns](https://segments.rs/s/client_dns) — DNS lookups by URL (RFC 4501)
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
