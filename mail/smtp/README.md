<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# smtp

SMTP and ESMTP (RFC 5321), sans IO, for clients and servers: replies, commands, reverse- and forward-paths, extension keywords, DATA transparency, AUTH (PLAIN and LOGIN) and the session machines of both ends.

- `reply` reads one reply line (`250-ok`, `550 failed`) and finds where a multiline reply ends; its contract names its twin in `specs/Lib.antt`, and `proofs/Grammar.antt` shows that the twin accepts exactly the reply lines of RFC 5321 section 4.2. Enhanced status codes (RFC 2034) are read from the text. - `command` reads a command line (the verb, case-insensitively, and its argument) and writes well-framed command lines that cannot inject a second line: EHLO, HELO, MAIL, RCPT, DATA, BDAT, RSET, VRFY, EXPN, HELP, NOOP, QUIT, STARTTLS, AUTH and LHLO.

- Package: <https://segments.rs/s/smtp>
- Specs: [RFC 1123](https://qed.re/rfc/1123/), [RFC 1870](https://qed.re/rfc/#1870), [RFC 2033](https://qed.re/rfc/#2033), [RFC 2034](https://qed.re/rfc/#2034), [RFC 5321](https://qed.re/rfc/#5321), [RFC 5322](https://qed.re/rfc/#5322), [RFC 3030](https://qed.re/rfc/#3030), [RFC 4616](https://qed.re/rfc/#4616), [RFC 4648](https://qed.re/rfc/#4648), [RFC 4954](https://qed.re/rfc/#4954), [RFC 6409](https://qed.re/rfc/#6409), [RFC 8314](https://qed.re/rfc/#8314)
- Targets: `//mail/smtp:smtp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add smtp
```

## See also

- [host_table](https://segments.rs/s/host_table) — Internet host tables, HOSTS.TXT (RFC 952)
- [mail_syntax](https://segments.rs/s/mail_syntax) — the strict rules for a mail header (RFC 822)
- [dkim](https://segments.rs/s/dkim) — DKIM signatures for mail (RFC 6376, RFC 8463)
- [mail_compose](https://segments.rs/s/mail_compose) — writes mail messages (RFC 5322)
- [mime](https://segments.rs/s/mime) — mail messages and their parts (MIME)
- [imap](https://segments.rs/s/imap) — IMAP4rev1 messages (RFC 3501)
- [pop3](https://segments.rs/s/pop3) — POP3 messages (RFC 1939)
- [smtpd](https://segments.rs/s/smtpd) — an SMTP server
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
- [relay](https://segments.rs/s/relay) — an SMTP queue runner
- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [pop3d](https://segments.rs/s/pop3d) — a POP3 server
