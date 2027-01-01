<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# client_url

URLs (RFC 3986), for clients: their parts, references such as a redirect's resolved against them, and the target that an HTTP request names.

Nothing is copied but into the caller's buffers. `parse` is strict, since programs that read a URL in two ways are how requests go to the wrong host. It refuses spaces, control characters, backslashes and everything outside ASCII, an escape without two hex digits, a second `@`, and a host that some programs would read as a number, such as `127.1`, `0x7f.1` or `010.0.0.1`.

- Package: <https://segments.rs/s/client_url>
- Specs: [RFC 3986](https://qed.re/rfc/#3986)
- Targets: `//client/url:client_url`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add client_url
```

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [http_form](https://segments.rs/s/http_form) — form bodies, application/x-www-form-urlencoded
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
- [client_dns](https://segments.rs/s/client_dns) — DNS lookups by URL (RFC 4501)
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [cloud_secrets](https://segments.rs/s/cloud_secrets) — secrets from Google, AWS, OpenBao and Vault
- [host_route](https://segments.rs/s/host_route) — host name routing for a website
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [http_date](https://segments.rs/s/http_date) — HTTP dates (IMF-fixdate)
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [http_parse](https://segments.rs/s/http_parse) — an HTTP/1.1 request parser
- [oauth_token](https://segments.rs/s/oauth_token) — OAuth token requests, answers, and when to refresh
