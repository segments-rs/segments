<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# imap

IMAP4rev1 (RFC 3501), sans IO, for clients and servers: replies, commands, sequence sets, literals, FETCH, STORE, SEARCH, LIST, STATUS, capabilities, mailbox names, authentication, extensions and the session machines of both ends.

- `reply` reads one reply line: tagged (`a OK done`), untagged (`* 1 FETCH ...`) or a continuation (`+ Ready`); it also reads response codes and classifies greetings. Its contract names its twin in `specs/Lib.antt`, and `proofs/Grammar.antt` shows that the twin accepts exactly the reply lines of RFC 3501 section 7. - `command` reads a command line (the tag, the verb in any case, and the arguments) and writes well-framed command lines that cannot inject a second line; `DONE` reads without a tag.

- Package: <https://segments.rs/s/imap>
- Specs: [RFC 2087](https://qed.re/rfc/#2087), [RFC 2177](https://qed.re/rfc/#2177), [RFC 2195](https://qed.re/rfc/#2195), [RFC 2342](https://qed.re/rfc/#2342), [RFC 3501](https://qed.re/rfc/#3501), [RFC 822](https://qed.re/rfc/822/), [RFC 1321](https://qed.re/rfc/#1321), [RFC 1939](https://qed.re/rfc/#1939), [RFC 2104](https://qed.re/rfc/2104/), [RFC 2971](https://qed.re/rfc/#2971), [RFC 4314](https://qed.re/rfc/#4314), [RFC 4467](https://qed.re/rfc/#4467), [RFC 4469](https://qed.re/rfc/#4469), [RFC 4551](https://qed.re/rfc/#4551), [RFC 4616](https://qed.re/rfc/#4616), [RFC 4648](https://qed.re/rfc/#4648), [RFC 4731](https://qed.re/rfc/#4731), [RFC 5161](https://qed.re/rfc/#5161), [RFC 5162](https://qed.re/rfc/#5162), [RFC 5255](https://qed.re/rfc/#5255), [RFC 5256](https://qed.re/rfc/#5256), [RFC 5464](https://qed.re/rfc/#5464), [RFC 6851](https://qed.re/rfc/#6851), [RFC 7888](https://qed.re/rfc/#7888), [RFC 8314](https://qed.re/rfc/#8314), [RFC 9394](https://qed.re/rfc/#9394)
- Targets: `//mail/imap:imap`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add imap
```

## See also

- [imapd](https://segments.rs/s/imapd) — an IMAP4rev1 server
- [pop3](https://segments.rs/s/pop3) — POP3 messages (RFC 1939)
- [smtp](https://segments.rs/s/smtp) — SMTP and ESMTP messages (RFC 5321)
- [pop3d](https://segments.rs/s/pop3d) — a POP3 server
- [relay](https://segments.rs/s/relay) — an SMTP queue runner
- [smtpd](https://segments.rs/s/smtpd) — an SMTP server
- [store](https://segments.rs/s/store) — Maildir paths, the users file and the queue
- [dkim](https://segments.rs/s/dkim) — DKIM signatures for mail (RFC 6376, RFC 8463)
- [mail_compose](https://segments.rs/s/mail_compose) — writes mail messages (RFC 5322)
- [mailsend](https://segments.rs/s/mailsend) — writes a mail, signs it with DKIM, and sends it
- [mime](https://segments.rs/s/mime) — mail messages and their parts (MIME)
- [mail_syntax](https://segments.rs/s/mail_syntax) — the strict rules for a mail header (RFC 822)
