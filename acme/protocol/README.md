<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# acme_protocol

ACME (RFC 8555) messages for one account and up to `NAMES_MOST` names, sans IO: the account key's JWK and thumbprint, JWS requests signed with ES256, the external account binding signed with HS256, HTTP-01 key authorizations, the CSR, and readers for the server's directory, orders, authorizations and problem documents.

Values put into JSON (URLs, nonces, names, tokens) must be printable ASCII with no quote or backslash, so no escaping is ever needed, and a value that would need it is refused.

- Package: <https://segments.rs/s/acme_protocol>
- Specs: [RFC 2986](https://qed.re/rfc/#2986), [RFC 7638](https://qed.re/rfc/#7638), [RFC 8555](https://qed.re/rfc/#8555)
- Targets: `//acme/protocol:acme_protocol`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add acme_protocol
```

## See also

- [base64](https://segments.rs/s/base64) — Base64url and PEM decoding
- [json](https://segments.rs/s/json) — strict JSON, reading and writing (RFC 8259)
- [p256](https://segments.rs/s/p256) — P-256 ECDSA signing and ECDH
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [rattle_web_acme](https://segments.rs/s/rattle_web_acme) — certificate renewal by ACME
- [acme_probe](https://segments.rs/s/acme_probe) — an ACME network probe
