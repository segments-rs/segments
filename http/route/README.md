<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# host_route

One site under several host names: which requests are answered where they came, and which are sent to the canonical name, so that search engines see each page once.

The rules are a short text, one line each, every line ending in LF: A request for the canonical name is always answered. A request for any other name is answered only if a `keep` line has that name and its target starts with the line's path; otherwise it `leaves`, for the same target at the canonical name. The contract of `leaves` states what matters most: the canonical name never leaves, so a redirect can't loop, and a target that leaves is all visible ASCII, so it can't break a header line.

- Package: <https://segments.rs/s/host_route>
- Targets: `//http/route:host_route`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add host_route
```

## See also

- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [web_settings](https://segments.rs/s/web_settings) — a site's names from typed settings, as redirect rules
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [client_messages](https://segments.rs/s/client_messages) — Protobuf messages one after another, for clients
- [client_url](https://segments.rs/s/client_url) — URLs for clients (RFC 3986)
- [content_encoding](https://segments.rs/s/content_encoding) — Accept-Encoding negotiation
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
