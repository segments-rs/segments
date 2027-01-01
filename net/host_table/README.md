<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# host_table

Internet host tables (RFC 952): the file `HOSTS.TXT`, which had the name of every host before the domain name system.

[`tidy`] takes out the comments and puts each entry on one line, and [`entries`] reads them all. [`elements`] cuts a field at its commas. [`network`] says which network an address is in, by the classes A, B and C that networks had then.

- Package: <https://segments.rs/s/host_table>
- Specs: [RFC 952](https://qed.re/rfc/952/), [RFC 1034](https://qed.re/rfc/1034/), [RFC 1123](https://qed.re/rfc/1123/), [RFC 4632](https://qed.re/rfc/#4632)
- Targets: `//net/host_table:host_table`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add host_table
```

## See also

- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dnswalk](https://segments.rs/s/dnswalk) — a DNS resolver's way from the root to an answer
- [mail_syntax](https://segments.rs/s/mail_syntax) — the strict rules for a mail header (RFC 822)
- [smtp](https://segments.rs/s/smtp) — SMTP and ESMTP messages (RFC 5321)
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [svcb](https://segments.rs/s/svcb) — SVCB and HTTPS records for a client: where to connect
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [dnschain](https://segments.rs/s/dnschain) — the DNSSEC chain of trust from the root to an answer
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
