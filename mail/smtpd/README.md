<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# smtpd

The SMTP shell: a threaded mail receiver on loopback.

It binds 127.0.0.1 twice, once plain (STARTTLS) and once implicit TLS, and each accepted connection gets a thread. EHLO/HELO, STARTTLS, AUTH PLAIN/LOGIN, MAIL/RCPT/DATA (10 MiB cap), RSET/NOOP/QUIT/VRFY/HELP. Mail for the local domains lands in Maildir `tmp` and is renamed to `new`; anything else needs prior AUTH and lands in the queue for the relay.

- Package: <https://segments.rs/s/smtpd>
- Specs: [RFC 3207](https://qed.re/rfc/#3207)
- Targets: `//mail/smtpd:smtpd`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/smtpd).

## See also

- [http_date](https://segments.rs/s/http_date) — HTTP dates (IMF-fixdate)
- [smtp](https://segments.rs/s/smtp) — SMTP and ESMTP messages (RFC 5321)
- [store](https://segments.rs/s/store) — Maildir paths, the users file and the queue
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
- [dkim](https://segments.rs/s/dkim) — DKIM signatures for mail (RFC 6376, RFC 8463)
- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [imap](https://segments.rs/s/imap) — IMAP4rev1 messages (RFC 3501)
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
- [pop3](https://segments.rs/s/pop3) — POP3 messages (RFC 1939)
- [pop3d](https://segments.rs/s/pop3d) — a POP3 server
- [relay](https://segments.rs/s/relay) — an SMTP queue runner
