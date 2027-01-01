<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# mail_syntax

The grammar of mail headers, read strictly (RFC 822): the symbols that a field is made of, addresses, dates, and what each field may say.

[`unfold`] joins a field's lines, [`symbols`] cuts it into words, special characters and comments, and [`written`] puts symbols back together in the form that other systems expect. [`addresses`] and [`date`] read whole fields. [`obeys`] says whether a field follows its rule, and [`check`] finds the first thing that is wrong with a header.

- Package: <https://segments.rs/s/mail_syntax>
- Specs: [RFC 822](https://qed.re/rfc/822/), [RFC 1123](https://qed.re/rfc/1123/)
- Targets: `//mail/syntax:mail_syntax`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add mail_syntax
```

## See also

- [mime](https://segments.rs/s/mime) — mail messages and their parts (MIME)
- [civil_time](https://segments.rs/s/civil_time) — dates, weekdays and seconds from the year 0 on
- [host_table](https://segments.rs/s/host_table) — Internet host tables, HOSTS.TXT (RFC 952)
- [smtp](https://segments.rs/s/smtp) — SMTP and ESMTP messages (RFC 5321)
- [dkim](https://segments.rs/s/dkim) — DKIM signatures for mail (RFC 6376, RFC 8463)
- [mail_compose](https://segments.rs/s/mail_compose) — writes mail messages (RFC 5322)
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
- [smtpd](https://segments.rs/s/smtpd) — an SMTP server
- [store](https://segments.rs/s/store) — Maildir paths, the users file and the queue
- [imap](https://segments.rs/s/imap) — IMAP4rev1 messages (RFC 3501)
- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [pop3](https://segments.rs/s/pop3) — POP3 messages (RFC 1939)
