<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# client_input

Where a command-line client's values come from: the command line itself, a file, standard input, an environment variable, or a descriptor that is open already.

Also header fields, secrets, and a whole HTTP request in a file. It does no IO: it says what to read, and checks what was read. Each form has an option of its own, such as `--input`, `--input-file`, `--input-env` and `--input-fd`, so a value is never taken for a file's name because of how it starts.

- Package: <https://segments.rs/s/client_input>
- Specs: [RFC 9110](https://qed.re/rfc/#9110), [RFC 9112](https://qed.re/rfc/#9112)
- Targets: `//client/input:client_input`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add client_input
```

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [client_policy](https://segments.rs/s/client_policy) — Redirect rules for clients
- [client_url](https://segments.rs/s/client_url) — URLs for clients (RFC 3986)
- [client_range](https://segments.rs/s/client_range) — Byte ranges for clients (RFC 9110)
- [http_cache](https://segments.rs/s/http_cache) — Cache-Control and ETag
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [http_parse](https://segments.rs/s/http_parse) — an HTTP/1.1 request parser
- [http_range](https://segments.rs/s/http_range) — HTTP range requests
- [client_messages](https://segments.rs/s/client_messages) — Protobuf messages one after another, for clients
- [cloud_secrets](https://segments.rs/s/cloud_secrets) — secrets from Google, AWS, OpenBao and Vault
- [oauth_google](https://segments.rs/s/oauth_google) — Google credential JSON and service-account JWT claims
- [static_path](https://segments.rs/s/static_path) — request targets to safe file paths
