<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# mime

Mail messages read whole (RFC 5322 and MIME, RFC 2045 to 2047 and 2231): header fields, parts in parts, bodies, text in other character sets, file names, addresses and dates.

[`parse`] gives every part of a message, and [`split`], [`find`] and [`Fields`] read a header alone. [`content_type`], [`Params`] and [`parameter`] read what `Content-Type` and `Content-Disposition` say, [`decode_text`] a subject, [`Addresses`] the people in `From` and `To`, and `date` the time in `Date`. What each function returns is proved to be what the specification of the crate gives for the text.

- Package: <https://segments.rs/s/mime>
- Specs: [RFC 2045](https://qed.re/rfc/#2045), [RFC 2046](https://qed.re/rfc/#2046), [RFC 2047](https://qed.re/rfc/#2047), [RFC 2231](https://qed.re/rfc/#2231), [RFC 5322](https://qed.re/rfc/#5322)
- Targets: `//mail/mime:mime`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add mime
```

## See also

- [base64_mime](https://segments.rs/s/base64_mime) — base64 in mail (RFC 2045)
- [quoted_printable](https://segments.rs/s/quoted_printable) — quoted-printable (RFC 2045)
- [mail_compose](https://segments.rs/s/mail_compose) — writes mail messages (RFC 5322)
- [smtp](https://segments.rs/s/smtp) — SMTP and ESMTP messages (RFC 5321)
- [mail_syntax](https://segments.rs/s/mail_syntax) — the strict rules for a mail header (RFC 822)
- [store](https://segments.rs/s/store) — Maildir paths, the users file and the queue
- [dkim](https://segments.rs/s/dkim) — DKIM signatures for mail (RFC 6376, RFC 8463)
- [imap](https://segments.rs/s/imap) — IMAP4rev1 messages (RFC 3501)
- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
- [smtpd](https://segments.rs/s/smtpd) — an SMTP server
- [pop3](https://segments.rs/s/pop3) — POP3 messages (RFC 1939)
