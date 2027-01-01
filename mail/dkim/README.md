<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dkim

DKIM signatures (RFC 6376) for mail that goes out: a domain's key vouches for a message, with RSA and SHA-256 or with Ed25519 (RFC 8463).

It also writes the DNS record that receivers check the signature with. What is signed is proved to be what the RFC says: the header fields that the signature names, the last one of a name first, then the signature's own field, all in the "relaxed" form, and the hash of the body in that form. An RSA signature is proved to be right for the public key.

- Package: <https://segments.rs/s/dkim>
- Specs: [RFC 5321](https://qed.re/rfc/#5321), [RFC 6376](https://qed.re/rfc/#6376), [RFC 5280](https://qed.re/rfc/#5280), [RFC 8017](https://qed.re/rfc/#8017), [RFC 8058](https://qed.re/rfc/#8058), [RFC 8301](https://qed.re/rfc/#8301), [RFC 8463](https://qed.re/rfc/#8463)
- Targets: `//mail/dkim:dkim`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dkim
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [base64_mime](https://segments.rs/s/base64_mime) — base64 in mail (RFC 2045)
- [readable](https://segments.rs/s/readable) — readable constants, made when a crate is built
- [ed25519](https://segments.rs/s/ed25519) — Ed25519 signatures (RFC 8032)
- [rsa](https://segments.rs/s/rsa) — RSA signatures (RFC 8017)
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [mime](https://segments.rs/s/mime) — mail messages and their parts (MIME)
- [smtp](https://segments.rs/s/smtp) — SMTP and ESMTP messages (RFC 5321)
- [smtpd](https://segments.rs/s/smtpd) — an SMTP server
- [mail_compose](https://segments.rs/s/mail_compose) — writes mail messages (RFC 5322)
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
- [relay](https://segments.rs/s/relay) — an SMTP queue runner
