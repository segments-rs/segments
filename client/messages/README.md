<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# client_messages

Protobuf messages one after another in a file, a pipe or a terminal, sans IO.

Protobuf itself says nowhere where a message ends, so a stream of them needs a form: - `Form::Text`: in the text format, with a line `---` between two of them. No text of a message has such a line. - `Form::Json`: in the JSON format, with nothing or any blanks between two of them.

- Package: <https://segments.rs/s/client_messages>
- Targets: `//client/messages:client_messages`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add client_messages
```

## See also

- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [http_reader](https://segments.rs/s/http_reader) — HTTP/1.1 responses of any length (RFC 9112)
- [oauth_google](https://segments.rs/s/oauth_google) — Google credential JSON and service-account JWT claims
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [client_range](https://segments.rs/s/client_range) — Byte ranges for clients (RFC 9110)
- [cloud_secrets](https://segments.rs/s/cloud_secrets) — secrets from Google, AWS, OpenBao and Vault
- [content_encoding](https://segments.rs/s/content_encoding) — Accept-Encoding negotiation
- [file_cache](https://segments.rs/s/file_cache) — which files a server keeps in memory
- [host_route](https://segments.rs/s/host_route) — host name routing for a website
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [http_form](https://segments.rs/s/http_form) — form bodies, application/x-www-form-urlencoded
