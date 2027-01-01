<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# pop3d

The POP3 shell: a threaded mailbox reader on loopback.

It binds 127.0.0.1 twice, once plain (STLS) and once implicit TLS, and each accepted connection gets a thread. USER/PASS, APOP, AUTH PLAIN/LOGIN/CRAM-MD5, STAT/LIST/RETR/TOP/DELE/RSET, UIDL with persistent UIDs from the shared map, CAPA/STLS/QUIT/NOOP. Mail is read from the user's Maildir; DELE marks in memory and QUIT unlinks.

- Package: <https://segments.rs/s/pop3d>
- Targets: `//mail/pop3d:pop3d`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/pop3d).

## See also

- [pop3](https://segments.rs/s/pop3) — POP3 messages (RFC 1939)
- [store](https://segments.rs/s/store) — Maildir paths, the users file and the queue
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [imap](https://segments.rs/s/imap) — IMAP4rev1 messages (RFC 3501)
- [relay](https://segments.rs/s/relay) — an SMTP queue runner
- [smtp](https://segments.rs/s/smtp) — SMTP and ESMTP messages (RFC 5321)
- [smtpd](https://segments.rs/s/smtpd) — an SMTP server
- [sshcopy](https://segments.rs/s/sshcopy) — copies files to and from another computer over SSH
- [zonefetch](https://segments.rs/s/zonefetch) — keeps a secondary DNS server's zones up to date
- [acme_probe](https://segments.rs/s/acme_probe) — an ACME network probe
