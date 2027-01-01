<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# pop3

POP3 (RFC 1939), sans IO, for clients and servers: replies, commands, scan listings, capabilities, message data, MD5 authentication and the session machines of both ends.

- `reply` reads one reply line (`+OK`, `-ERR`), finds where a single-line reply ends, and reads response codes (RFC 2449) and APOP timestamps from the text; its contract names its twin in `specs/Lib.antt`, and `proofs/Grammar.antt` shows that the twin accepts exactly the reply lines of RFC 1939 section 3. - `command` reads a command line (the verb, case-insensitively, and its argument) and writes well-framed command lines that cannot inject a second line: USER, PASS, APOP, STAT, LIST, RETR, DELE, NOOP, RSET, QUIT, TOP, UIDL, CAPA, AUTH and STLS.

- Package: <https://segments.rs/s/pop3>
- Specs: [RFC 1734](https://qed.re/rfc/#1734), [RFC 1939](https://qed.re/rfc/#1939), [RFC 2449](https://qed.re/rfc/#2449), [RFC 5034](https://qed.re/rfc/#5034), [RFC 1321](https://qed.re/rfc/#1321), [RFC 2104](https://qed.re/rfc/2104/), [RFC 2195](https://qed.re/rfc/#2195), [RFC 4616](https://qed.re/rfc/#4616), [RFC 4648](https://qed.re/rfc/#4648), [RFC 8314](https://qed.re/rfc/#8314)
- Targets: `//mail/pop3:pop3`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add pop3
```

## See also

- [imap](https://segments.rs/s/imap) — IMAP4rev1 messages (RFC 3501)
- [pop3d](https://segments.rs/s/pop3d) — a POP3 server
- [smtp](https://segments.rs/s/smtp) — SMTP and ESMTP messages (RFC 5321)
- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [relay](https://segments.rs/s/relay) — an SMTP queue runner
- [smtpd](https://segments.rs/s/smtpd) — an SMTP server
- [dkim](https://segments.rs/s/dkim) — DKIM signatures for mail (RFC 6376, RFC 8463)
- [mail_compose](https://segments.rs/s/mail_compose) — writes mail messages (RFC 5322)
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
- [store](https://segments.rs/s/store) — Maildir paths, the users file and the queue
- [mail_syntax](https://segments.rs/s/mail_syntax) — the strict rules for a mail header (RFC 822)
- [mime](https://segments.rs/s/mime) — mail messages and their parts (MIME)
