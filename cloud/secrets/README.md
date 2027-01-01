<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# cloud_secrets

Fetching a secret from Google Secret Manager, AWS Secrets Manager, or OpenBao and Vault: the HTTP/1.1 requests, and what their answers hold.

It does no IO, so the caller connects, by TLS for all but the metadata servers, and sends and receives. Each service has a module: `google`, `aws` and `vault`. Signing in comes first, with what the machine or the container is given by its cloud, so that no password has to be kept on it.

- Package: <https://segments.rs/s/cloud_secrets>
- Specs: [RFC 3720](https://qed.re/rfc/#3720), [RFC 7143](https://qed.re/rfc/#7143), [AWS Secrets Manager](https://qed.re/vendor/#aws-secrets-manager), [Google Secret Manager](https://qed.re/vendor/#google-secret-manager), [OpenBao API](https://qed.re/vendor/#openbao)
- Targets: `//cloud/secrets:cloud_secrets`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add cloud_secrets
```

## See also

- [client_input](https://segments.rs/s/client_input) — Inputs and secrets for clients
- [aws_sigv4](https://segments.rs/s/aws_sigv4) — signing requests to AWS, Signature Version 4
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [pem](https://segments.rs/s/pem) — PEM reading and writing (RFC 7468)
- [oauth_google](https://segments.rs/s/oauth_google) — Google credential JSON and service-account JWT claims
- [jwt](https://segments.rs/s/jwt) — compact JWTs signed with RS256
- [oauth_token](https://segments.rs/s/oauth_token) — OAuth token requests, answers, and when to refresh
- [client_messages](https://segments.rs/s/client_messages) — Protobuf messages one after another, for clients
- [client_url](https://segments.rs/s/client_url) — URLs for clients (RFC 3986)
- [content_encoding](https://segments.rs/s/content_encoding) — Accept-Encoding negotiation
- [http_form](https://segments.rs/s/http_form) — form bodies, application/x-www-form-urlencoded
- [http_head](https://segments.rs/s/http_head) — HTTP/1.1 request heads
