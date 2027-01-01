<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# store

The mail store's shapes, sans IO: Maildir paths and names, the users file, the queue envelope, Maildir flags and the UID map shared by POP3 UIDL and IMAP UIDs.

The daemons make the system calls; this crate says what the bytes on the disk mean, so a path can never escape the store and every file has one reading.

- Package: <https://segments.rs/s/store>
- Targets: `//mail/store:store`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add store
```

## See also

- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [smtpd](https://segments.rs/s/smtpd) — an SMTP server
- [dkim](https://segments.rs/s/dkim) — DKIM signatures for mail (RFC 6376, RFC 8463)
- [imap](https://segments.rs/s/imap) — IMAP4rev1 messages (RFC 3501)
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
- [mime](https://segments.rs/s/mime) — mail messages and their parts (MIME)
- [smtp](https://segments.rs/s/smtp) — SMTP and ESMTP messages (RFC 5321)
- [mail_compose](https://segments.rs/s/mail_compose) — writes mail messages (RFC 5322)
- [mail_syntax](https://segments.rs/s/mail_syntax) — the strict rules for a mail header (RFC 822)
- [pop3](https://segments.rs/s/pop3) — POP3 messages (RFC 1939)
- [pop3d](https://segments.rs/s/pop3d) — a POP3 server
- [relay](https://segments.rs/s/relay) — an SMTP queue runner
