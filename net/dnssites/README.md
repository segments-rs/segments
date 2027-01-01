<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# dnssites

Which of several sites a DNS server sends a client to: by the network that the client is in, and by which sites are up.

No IO. An operator writes a table that says, for each network, in which order it prefers the sites. `rules` reads it, `table` finds the rule for a client and the networks that have the same one, and `order` takes the first site that is up.

- Package: <https://segments.rs/s/dnssites>
- Specs: [RFC 7871](https://qed.re/rfc/#7871)
- Targets: `//net/dnssites:dnssites`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add dnssites
```

## See also

- [network_trie](https://segments.rs/s/network_trie) — the longest IP network that has an address, and how far around it that is so
- [args](https://segments.rs/s/args) — command-line argument parsing
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dnsclient](https://segments.rs/s/dnsclient) — DNS queries over UDP and TCP
- [dnsproved](https://segments.rs/s/dnsproved) — DNS lookups that only believe what DNSSEC proves
- [dnstrim](https://segments.rs/s/dnstrim) — the records of a DNS answer that its server may tell of
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [edns](https://segments.rs/s/edns) — the options of DNS messages: cookies, NSID, client subnet, extended errors
- [sitewatch](https://segments.rs/s/sitewatch) — says which sites of a service are up
- [zonevary](https://segments.rs/s/zonevary) — a DNS zone's variant for each site
- [dns](https://segments.rs/s/dns) — a DNS stub resolver's messages
