<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# mail_compose

Writes a mail with one plain text in it (RFC 5322), ready to be signed and sent.

Names and subjects may be in any language: what isn't short ASCII is written as encoded words (RFC 2047). The text goes in quoted-printable (RFC 2045), so that no server on the way has a reason to change it, which would break a DKIM signature. Its lines may end with LF or CRLF.

- Package: <https://segments.rs/s/mail_compose>
- Specs: [RFC 2047](https://qed.re/rfc/#2047), [RFC 5322](https://qed.re/rfc/#5322), [RFC 2045](https://qed.re/rfc/#2045), [RFC 5321](https://qed.re/rfc/#5321)
- Targets: `//mail/compose:mail_compose`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add mail_compose
```

## See also

- [base64_mime](https://segments.rs/s/base64_mime) — base64 in mail (RFC 2045)
- [quoted_printable](https://segments.rs/s/quoted_printable) — quoted-printable (RFC 2045)
- [civil_time](https://segments.rs/s/civil_time) — dates, weekdays and seconds from the year 0 on
- [mime](https://segments.rs/s/mime) — mail messages and their parts (MIME)
- [smtp](https://segments.rs/s/smtp) — SMTP and ESMTP messages (RFC 5321)
- [dkim](https://segments.rs/s/dkim) — DKIM signatures for mail (RFC 6376, RFC 8463)
- [imap](https://segments.rs/s/imap) — IMAP4rev1 messages (RFC 3501)
- [mail_syntax](https://segments.rs/s/mail_syntax) — the strict rules for a mail header (RFC 822)
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
- [pop3](https://segments.rs/s/pop3) — POP3 messages (RFC 1939)
- [smtpd](https://segments.rs/s/smtpd) — an SMTP server
- [store](https://segments.rs/s/store) — Maildir paths, the users file and the queue
