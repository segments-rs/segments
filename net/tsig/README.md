<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tsig

Signed DNS messages (TSIG, RFC 8945): `sign` adds a TSIG record to a query, and the `Checker` it returns judges the answers, one message or a transfer's many, as BIND 9.20's dig does.

For a server, `judge` judges a query, and the `Signer` it returns signs the answers. HMAC with SHA-1, SHA-256, SHA-384 and SHA-512; not with MD5 or SHA-224, and no MACs cut short. No IO and no heap: the caller gives the time.

- Package: <https://segments.rs/s/tsig>
- Specs: [RFC 8945](https://qed.re/rfc/8945/)
- Targets: `//net/tsig:tsig`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tsig
```

## See also

- [hashes](https://segments.rs/s/hashes) — SHA-1, SHA-2 and SHA-3 by name, with HMAC
- [sha1](https://segments.rs/s/sha1) — SHA-1 and HMAC-SHA1
- [sha256](https://segments.rs/s/sha256) — SHA-256, HMAC and HKDF
- [sha512](https://segments.rs/s/sha512) — SHA-384, SHA-512, HMAC and HKDF
- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [zonefetch](https://segments.rs/s/zonefetch) — keeps a secondary DNS server's zones up to date
- [zonesign](https://segments.rs/s/zonesign) — DNSSEC zone signing, NSEC and NSEC3
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [dnsproved](https://segments.rs/s/dnsproved) — DNS lookups that only believe what DNSSEC proves
- [dnssign](https://segments.rs/s/dnssign) — DNSSEC signing, with every algorithm still allowed
- [dnswalk](https://segments.rs/s/dnswalk) — a DNS resolver's way from the root to an answer
