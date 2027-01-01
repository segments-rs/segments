<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# oauth_google

Google credential JSON and the JWT that a service account signs.

Known types are `service_account` and `authorized_user`. Any other `type`, including `external_account`, is refused. A service-account key is PEM with the label `PRIVATE KEY`, PKCS#8, RSA only.

- Package: <https://segments.rs/s/oauth_google>
- Targets: `//oauth/google:oauth_google`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add oauth_google
```

## See also

- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [pkcs8](https://segments.rs/s/pkcs8) — private keys in PKCS#8
- [http_client](https://segments.rs/s/http_client) — an HTTP/1.1 client (RFC 9112)
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [client_messages](https://segments.rs/s/client_messages) — Protobuf messages one after another, for clients
- [cloud_secrets](https://segments.rs/s/cloud_secrets) — secrets from Google, AWS, OpenBao and Vault
- [jwt](https://segments.rs/s/jwt) — compact JWTs signed with RS256
- [svcb](https://segments.rs/s/svcb) — SVCB and HTTPS records for a client: where to connect
- [client_dns](https://segments.rs/s/client_dns) — DNS lookups by URL (RFC 4501)
