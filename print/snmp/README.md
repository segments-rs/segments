<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# print_snmp

A printer's state over SNMP v1 and v2c (RFC 1157 and 3416): questions that only read, the answers to them, and what the numbers of the Printer MIB (RFC 3805) and the Host Resources MIB (RFC 2790) mean.

`Ask` has GET and GETNEXT and nothing else, and `write` is the only function that makes a message. So a program can't change a printer with this crate, by mistake or otherwise. A table's column, such as `SUPPLY_NAME`, is read with GETNEXT, row by row: ask for the column, then for the name in each answer, for as long as `row` finds a row.

- Package: <https://segments.rs/s/print_snmp>
- Specs: [RFC 1157](https://qed.re/rfc/#1157), [RFC 2790](https://qed.re/rfc/#2790), [RFC 3416](https://qed.re/rfc/#3416), [RFC 3805](https://qed.re/rfc/#3805)
- Targets: `//print/snmp:print_snmp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add print_snmp
```

## See also

- [der](https://segments.rs/s/der) — ASN.1 DER reading and writing (X.690)
- [ipp](https://segments.rs/s/ipp) — printing messages, IPP (RFC 8010)
- [ippprint](https://segments.rs/s/ippprint) — sends a PDF or a raster to a network printer, encrypted if it can
- [print_job](https://segments.rs/s/print_job) — print jobs on a paper that the printer has (RFC 8011)
- [print_pixels](https://segments.rs/s/print_pixels) — a renderer's pages, row by row (PGM, PPM)
- [printers](https://segments.rs/s/printers) — finds the printers on a network, and shows how one is
- [toraster](https://segments.rs/s/toraster) — turns a renderer's pages into raster for a printer
- [print_find](https://segments.rs/s/print_find) — finding network printers, mDNS and DNS-SD (RFC 6762, 6763)
- [print_layout](https://segments.rs/s/print_layout) — pages on sheets: scale, shift, n-up, booklets, crop marks
- [print_pjl](https://segments.rs/s/print_pjl) — job wrappers and status questions, PJL
- [print_raster](https://segments.rs/s/print_raster) — PWG Raster and Apple Raster (URF)
