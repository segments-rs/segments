<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# client_https

Asks https: URLs, and sends DNS queries, from a program: the host's address by DNS, TLS 1.3 with the server's chain checked to one of the roots that the program gives, and a request over HTTP/1.1, whose response is given piece by piece as it arrives.

Redirects of a GET or HEAD are followed by the rules of `client_policy`, so never away from https. `ask` sends any DNS query, over UDP and then over TCP if the answer needs it. If something fails, one line that starts with `https:` says why on standard error, and the result is an `Outcome`.

- Package: <https://segments.rs/s/client_https>
- Specs: [RFC 1035](https://qed.re/rfc/1035/), [RFC 9110](https://qed.re/rfc/#9110)
- Targets: `//client/https:client_https`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add client_https
```

## See also

- [client_dns](https://segments.rs/s/client_dns) — DNS lookups by URL (RFC 4501)
- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [client_output](https://segments.rs/s/client_output) — Exit codes and safe terminal output for clients
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [client_url](https://segments.rs/s/client_url) — URLs for clients (RFC 3986)
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [http_reader](https://segments.rs/s/http_reader) — HTTP/1.1 responses of any length (RFC 9112)
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [client_range](https://segments.rs/s/client_range) — Byte ranges for clients (RFC 9110)
