<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# client_dns

DNS lookups by URL (RFC 4501), for clients: what `dns://1.1.1.1/example.com?type=MX` asks, and of which server; whether a message answers it; what the answer means for a script; and the answer as text, like dig's, or in JSON.

The messages themselves are `dnswire`'s. `lookup` is strict: it refuses what it doesn't know instead of asking something else, such as a misspelled `type`. Proved: a lookup asks only for a type that holds data, so never for a zone transfer; and the JSON is JSON.

- Package: <https://segments.rs/s/client_dns>
- Specs: [RFC 6895](https://qed.re/rfc/#6895), [RFC 4501](https://qed.re/rfc/#4501), [RFC 6891](https://qed.re/rfc/6891/)
- Targets: `//client/dns:client_dns`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add client_dns
```

## See also

- [client_output](https://segments.rs/s/client_output) — Exit codes and safe terminal output for clients
- [client_url](https://segments.rs/s/client_url) — URLs for clients (RFC 3986)
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [http_form](https://segments.rs/s/http_form) — form bodies, application/x-www-form-urlencoded
- [jwt](https://segments.rs/s/jwt) — compact JWTs signed with RS256
- [oauth_google](https://segments.rs/s/oauth_google) — Google credential JSON and service-account JWT claims
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
