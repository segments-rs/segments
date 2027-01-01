<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# canonical_link

A page and its Markdown and JSON twins: the `Link` headers that lead from one to the other, and which of them a request for the page gets.

A twin names the page as canonical, since it has no HTML head to say it in. The page names its Markdown twin and the site's `llms.txt`, so that an agent finds them without reading the HTML. The twins of the page `P/index.html` are `P.md` and `P.json`; the home page's are `index.md` and `index.json`.

- Package: <https://segments.rs/s/canonical_link>
- Specs: [RFC 9110](https://qed.re/rfc/#9110)
- Targets: `//http/link:canonical_link`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add canonical_link
```

## See also

- [http3_head](https://segments.rs/s/http3_head) — the head of an HTTP/3 response
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [content_encoding](https://segments.rs/s/content_encoding) — Accept-Encoding negotiation
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
- [host_route](https://segments.rs/s/host_route) — host name routing for a website
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [log_visitor](https://segments.rs/s/log_visitor) — safe access log lines
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
