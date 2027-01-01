<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# relay

The relay: a one-shot queue runner, with no threads but its worker.

For each file in `<store>/queue/new` it sends the message to the recipient's mail server and moves the file to `queue/sent` or `queue/failed`. Routing is by the routes file first (`domain host port` lines, `*` for any other domain), else the domain's MX (one CNAME hop), else the domain's own address on port 25. SMTP runs lockstep through the proved client machine; STARTTLS is opportunistic (RFC 3207): when offered, the relay tries it, verified against the GTS roots or `--roots` (one DER certificate), and falls back to a fresh plaintext connection when the handshake fails.

- Package: <https://segments.rs/s/relay>
- Specs: [RFC 3207](https://qed.re/rfc/#3207)
- Targets: `//mail/relay:relay`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/relay).

## See also

- [http_date](https://segments.rs/s/http_date) — HTTP dates (IMF-fixdate)
- [smtp](https://segments.rs/s/smtp) — SMTP and ESMTP messages (RFC 5321)
- [store](https://segments.rs/s/store) — Maildir paths, the users file and the queue
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [tls_client](https://segments.rs/s/tls_client) — a TLS 1.3 client (RFC 8446)
- [dkim](https://segments.rs/s/dkim) — DKIM signatures for mail (RFC 6376, RFC 8463)
- [imap](https://segments.rs/s/imap) — IMAP4rev1 messages (RFC 3501)
- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
- [pop3](https://segments.rs/s/pop3) — POP3 messages (RFC 1939)
- [pop3d](https://segments.rs/s/pop3d) — a POP3 server
