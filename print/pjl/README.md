<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# print_pjl

HP's Printer Job Language, for a printer that takes jobs on TCP port 9100: the lines around a job that name it, set its copies, paper and sides, and say which language its document is in; and three questions about the printer.

PJL also has commands that read and write a printer's files, and `DEFAULT`, which changes its settings for good. This crate has no way to write any of them. A name that a user chose can't end its line or start a command: `begin` refuses one with a control character or a quotation mark.

- Package: <https://segments.rs/s/print_pjl>
- Specs: [HP PJL](https://qed.re/vendor/#hp-pjl)
- Targets: `//print/pjl:print_pjl`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add print_pjl
```

## See also

- [ippprint](https://segments.rs/s/ippprint) — sends a PDF or a raster to a network printer, encrypted if it can
- [print_job](https://segments.rs/s/print_job) — print jobs on a paper that the printer has (RFC 8011)
- [print_layout](https://segments.rs/s/print_layout) — pages on sheets: scale, shift, n-up, booklets, crop marks
- [print_pixels](https://segments.rs/s/print_pixels) — a renderer's pages, row by row (PGM, PPM)
- [ipp](https://segments.rs/s/ipp) — printing messages, IPP (RFC 8010)
- [print_find](https://segments.rs/s/print_find) — finding network printers, mDNS and DNS-SD (RFC 6762, 6763)
- [print_raster](https://segments.rs/s/print_raster) — PWG Raster and Apple Raster (URF)
- [print_snmp](https://segments.rs/s/print_snmp) — printer status and supplies, SNMP v1 and v2c
- [printers](https://segments.rs/s/printers) — finds the printers on a network, and shows how one is
- [toraster](https://segments.rs/s/toraster) — turns a renderer's pages into raster for a printer
