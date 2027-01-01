<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# print_find

Finds the IPP printers on the local network, by multicast DNS (RFC 6762) and DNS-SD (RFC 6763): what to ask, and a list of printers from the answers, over IPv4.

Send `browse` from an ordinary port, with a TTL of 255, to port 5353 of 224.0.0.251, and give each datagram that comes back within a second or two to `Printers::take`. Then `Printers::lacks` says what is still missing, and `ask` makes the question for it. Nobody signs these answers: any machine on the network can say that it is a printer, under any name.

- Package: <https://segments.rs/s/print_find>
- Specs: [RFC 1035](https://qed.re/rfc/1035/), [RFC 6762](https://qed.re/rfc/#6762), [RFC 6763](https://qed.re/rfc/#6763)
- Targets: `//print/find:print_find`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add print_find
```

## See also

- [dnswire](https://segments.rs/s/dnswire) — DNS messages, parsed and printed
- [answer](https://segments.rs/s/answer) — an authoritative DNS server's answers
- [dnschain](https://segments.rs/s/dnschain) — the DNSSEC chain of trust from the root to an answer
- [dnssec](https://segments.rs/s/dnssec) — DNSSEC signatures and denial proofs
- [dnstrim](https://segments.rs/s/dnstrim) — the records of a DNS answer that its server may tell of
- [zone](https://segments.rs/s/zone) — a DNS zone file reader
- [printers](https://segments.rs/s/printers) — finds the printers on a network, and shows how one is
- [ippprint](https://segments.rs/s/ippprint) — sends a PDF or a raster to a network printer, encrypted if it can
- [ipp](https://segments.rs/s/ipp) — printing messages, IPP (RFC 8010)
- [print_job](https://segments.rs/s/print_job) — print jobs on a paper that the printer has (RFC 8011)
- [print_layout](https://segments.rs/s/print_layout) — pages on sheets: scale, shift, n-up, booklets, crop marks
- [print_pixels](https://segments.rs/s/print_pixels) — a renderer's pages, row by row (PGM, PPM)
