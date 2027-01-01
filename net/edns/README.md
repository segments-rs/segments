<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# edns

The options in a DNS message's OPT record (RFC 6891), as a server reads and answers them.

`read` takes those of a query apart, `cookie` makes and checks the server's cookies, and `write` puts the server's own options into a finished answer. No IO and no heap: the caller has the time, the secrets and the client's address. - **Cookies** (RFC 7873, RFC 9018): a client that sends back the server's cookie has shown that its address is its own.

- Package: <https://segments.rs/s/edns>
- Specs: [RFC 6891](https://qed.re/rfc/6891/), [RFC 9018](https://qed.re/rfc/9018/), [RFC 1982](https://qed.re/rfc/1982/), [RFC 5001](https://qed.re/rfc/#5001), [RFC 7871](https://qed.re/rfc/#7871), [RFC 7873](https://qed.re/rfc/#7873), [RFC 8914](https://qed.re/rfc/#8914), [RFC 9824](https://qed.re/rfc/#9824)
- Targets: `//net/edns:edns`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add edns
```

## See also

- [siphash](https://segments.rs/s/siphash) — SipHash-2-4, a keyed hash for short data
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dnssites](https://segments.rs/s/dnssites) — which site a DNS server sends a client to
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
- [dnscache](https://segments.rs/s/dnscache) — what a DNS resolver remembers, in a table that can't grow
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnsproved](https://segments.rs/s/dnsproved) — DNS lookups that only believe what DNSSEC proves
- [dnssign](https://segments.rs/s/dnssign) — DNSSEC signing, with every algorithm still allowed
- [dnstrim](https://segments.rs/s/dnstrim) — the records of a DNS answer that its server may tell of
- [dnswalk](https://segments.rs/s/dnswalk) — a DNS resolver's way from the root to an answer
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
