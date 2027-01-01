<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# ipp

The Internet Printing Protocol's messages (RFC 8010): what a client sends to a printer, and what comes back.

A message is a version, an operation or a status, a request number, groups of attributes, and perhaps a document. `open` checks the whole of one before it gives any part of it. An attribute has one value or several, and a value can be a collection, which has members with values of their own, up to `DEPTH` deep.

- Package: <https://segments.rs/s/ipp>
- Specs: [RFC 8010](https://qed.re/rfc/#8010)
- Targets: `//print/ipp:ipp`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add ipp
```

## See also

- [print_snmp](https://segments.rs/s/print_snmp) — printer status and supplies, SNMP v1 and v2c
- [ippprint](https://segments.rs/s/ippprint) — sends a PDF or a raster to a network printer, encrypted if it can
- [print_job](https://segments.rs/s/print_job) — print jobs on a paper that the printer has (RFC 8011)
- [print_pixels](https://segments.rs/s/print_pixels) — a renderer's pages, row by row (PGM, PPM)
- [print_raster](https://segments.rs/s/print_raster) — PWG Raster and Apple Raster (URF)
- [printers](https://segments.rs/s/printers) — finds the printers on a network, and shows how one is
- [toraster](https://segments.rs/s/toraster) — turns a renderer's pages into raster for a printer
- [print_find](https://segments.rs/s/print_find) — finding network printers, mDNS and DNS-SD (RFC 6762, 6763)
- [print_layout](https://segments.rs/s/print_layout) — pages on sheets: scale, shift, n-up, booklets, crop marks
- [print_pjl](https://segments.rs/s/print_pjl) — job wrappers and status questions, PJL
