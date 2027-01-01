<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# zonetool

What `checkzone`, `compilezone` and `signzone` share: a zone file read (following `$INCLUDE`), loaded, checked, and reported as BIND 9.20's `named-checkzone` and `named-compilezone` report it, with their exit codes.

- **Messages, in BIND's order:** what is found while reading (out-of-zone records, TTL defaults, a missing final newline) and the findings BIND makes while reading (TTL warnings, check-names, wildcards) by line; then the findings about the loaded zone; then `loaded serial N` and `OK`, or `not loaded due to errors.` and exit 1. - **Where BIND stops loading** (a read error, an SOA below the apex, a CNAME beside data, an RRset too big): what came before that line, the error, then `loading from master file FILE failed: REASON`.

- Package: <https://segments.rs/s/zonetool>
- Specs: [RFC 1035](https://qed.re/rfc/1035/), [RFC 4034](https://qed.re/rfc/4034/)
- Targets: `//cli/zonetool:zonetool`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add zonetool
```

## See also

- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [checkzone](https://segments.rs/s/checkzone) — a DNS zone checker like named-checkzone
- [dnschain](https://segments.rs/s/dnschain) — the DNSSEC chain of trust from the root to an answer
- [checksig](https://segments.rs/s/checksig) — a checker of RSA, ECDSA and EdDSA signatures
- [compilezone](https://segments.rs/s/compilezone) — a DNS zone compiler like named-compilezone
- [dnscheck](https://segments.rs/s/dnscheck) — a DNS zone health checker
- [dnswalk](https://segments.rs/s/dnswalk) — a DNS resolver's way from the root to an answer
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
- [signedlist](https://segments.rs/s/signedlist) — checks the signed list of segments.rs
- [txtpb](https://segments.rs/s/txtpb) — checks and converts protobuf text files
- [verify](https://segments.rs/s/verify) — a checker of signed documents, .p7s and .p7m
