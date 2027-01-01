<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# imapd

The IMAP shell: a threaded mailbox server on loopback.

It binds 127.0.0.1 twice, once plain (STARTTLS) and once implicit TLS, and each accepted connection gets a thread. LOGIN, AUTHENTICATE PLAIN/LOGIN/CRAM-MD5, SELECT/EXAMINE over Maildir++ folders, FETCH (FLAGS/ENVELOPE/BODYSTRUCTURE/sections/partials), STORE, SEARCH/ESEARCH, COPY/MOVE/UID, APPEND, EXPUNGE/CLOSE, CREATE/DELETE/RENAME/LIST/LSUB/STATUS/SUBSCRIBE, IDLE, NAMESPACE/ID/ENABLE, CONDSTORE (MODSEQ per message, HIGHESTMODSEQ per folder). Flags live in the file names, keywords in the folder's meta file.

- Package: <https://segments.rs/s/imapd>
- Specs: [RFC 822](https://qed.re/rfc/822/), [RFC 2046](https://qed.re/rfc/#2046), [RFC 3501](https://qed.re/rfc/#3501), [RFC 5256](https://qed.re/rfc/#5256), [RFC 6851](https://qed.re/rfc/#6851), [RFC 9051](https://qed.re/rfc/#9051)
- Targets: `//mail/imapd:imapd`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/imapd).

## See also

- [imap](https://segments.rs/s/imap) — IMAP4rev1 messages (RFC 3501)
- [mime](https://segments.rs/s/mime) — mail messages and their parts (MIME)
- [store](https://segments.rs/s/store) — Maildir paths, the users file and the queue
- [tls_server](https://segments.rs/s/tls_server) — a TLS 1.3 server (RFC 8446)
- [pop3d](https://segments.rs/s/pop3d) — a POP3 server
- [authd](https://segments.rs/s/authd) — an authoritative DNS server
- [smtpd](https://segments.rs/s/smtpd) — an SMTP server
- [pop3](https://segments.rs/s/pop3) — POP3 messages (RFC 1939)
- [rattle_web_h3](https://segments.rs/s/rattle_web_h3) — an HTTP/3 web server
- [relay](https://segments.rs/s/relay) — an SMTP queue runner
- [smtp](https://segments.rs/s/smtp) — SMTP and ESMTP messages (RFC 5321)
- [zonefetch](https://segments.rs/s/zonefetch) — keeps a secondary DNS server's zones up to date
