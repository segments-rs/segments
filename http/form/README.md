<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# http_form

Bodies of type `application/x-www-form-urlencoded`.

Encode writes space as `%20` and every other byte that is not unreserved as `%HH` with uppercase hex. Decode accepts `+` as space, as HTML forms send it, and refuses a `%` that is not two hex digits. Nothing is allocated: each call writes into a buffer the caller owns.

- Package: <https://segments.rs/s/http_form>
- Specs: [RFC 3986](https://qed.re/rfc/#3986)
- Targets: `//http/form:http_form`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add http_form
```

## See also

- [client_url](https://segments.rs/s/client_url) — URLs for clients (RFC 3986)
- [content_encoding](https://segments.rs/s/content_encoding) — Accept-Encoding negotiation
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
- [client_dns](https://segments.rs/s/client_dns) — DNS lookups by URL (RFC 4501)
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [client_messages](https://segments.rs/s/client_messages) — Protobuf messages one after another, for clients
- [client_output](https://segments.rs/s/client_output) — Exit codes and safe terminal output for clients
- [cloud_secrets](https://segments.rs/s/cloud_secrets) — secrets from Google, AWS, OpenBao and Vault
- [date_calc_format](https://segments.rs/s/date_calc_format) — calendar arithmetic and HTTP dates
- [hpack](https://segments.rs/s/hpack) — HTTP/2 header compression (RFC 7541)
