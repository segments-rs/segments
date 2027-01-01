<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# git_https

Fetches from a git server and pushes to it over HTTPS, without the program git.

What to do with a pack: `git_repo` reads it, and `git_disk` keeps it. The server's certificate is checked to one of `roots`, and a sign-in never goes along to another server. It goes to port 443 alone.

- Package: <https://segments.rs/s/git_https>
- Specs: [RFC 7617](https://qed.re/rfc/#7617)
- Targets: `//git/https:git_https`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add git_https
```

## See also

- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [git_wire](https://segments.rs/s/git_wire) — git's protocol for fetch and push
- [client_https](https://segments.rs/s/client_https) — HTTPS requests and DNS queries from a program
- [svcb](https://segments.rs/s/svcb) — SVCB and HTTPS records for a client: where to connect
- [file_cache](https://segments.rs/s/file_cache) — which files a server keeps in memory
- [http2_server](https://segments.rs/s/http2_server) — an HTTP/2 server (RFC 9113)
- [http3](https://segments.rs/s/http3) — an HTTP/3 server (RFC 9114)
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
- [jwt](https://segments.rs/s/jwt) — compact JWTs signed with RS256
- [oauth_token](https://segments.rs/s/oauth_token) — OAuth token requests, answers, and when to refresh
