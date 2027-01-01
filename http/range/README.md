<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# http_range

Range requests: which part of a file a `Range` header asks for (RFC 9110 section 14), so that a download that broke off can go on.

`choose` answers one range, `bytes=FIRST-LAST`, `bytes=FIRST-` or `bytes=-COUNT`. A list of ranges, another unit and anything malformed get the whole file, as the RFC allows. Its answer is proved to be `specs.choose`'s, and a part to lie in the file and to hold at least a byte.

- Package: <https://segments.rs/s/http_range>
- Specs: [RFC 9110](https://qed.re/rfc/#9110)
- Targets: `//http/range:http_range`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add http_range
```

## See also

- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [client_range](https://segments.rs/s/client_range) — Byte ranges for clients (RFC 9110)
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
- [http_parse](https://segments.rs/s/http_parse) — an HTTP/1.1 request parser
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
- [canonical_link](https://segments.rs/s/canonical_link) — Link headers for pages
- [client_messages](https://segments.rs/s/client_messages) — Protobuf messages one after another, for clients
- [content_encoding](https://segments.rs/s/content_encoding) — Accept-Encoding negotiation
