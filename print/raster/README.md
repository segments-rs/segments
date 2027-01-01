<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# print_raster

PWG Raster and Apple Raster (URF), the two picture formats that nearly every driverless printer takes, written and read one row at a time, so that no page has to be in memory.

PWG Raster is PWG 5102.4. Apple has published nothing on its format; what is here is what CUPS and Apple's own files do. Both code the rows of a page in the same way, and differ in what stands before them.

- Package: <https://segments.rs/s/print_raster>
- Specs: [Apple Raster](https://qed.re/vendor/#apple-raster)
- Targets: `//print/raster:print_raster`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add print_raster
```

## See also

- [ipp](https://segments.rs/s/ipp) — printing messages, IPP (RFC 8010)
- [print_pixels](https://segments.rs/s/print_pixels) — a renderer's pages, row by row (PGM, PPM)
- [toraster](https://segments.rs/s/toraster) — turns a renderer's pages into raster for a printer
- [ippprint](https://segments.rs/s/ippprint) — sends a PDF or a raster to a network printer, encrypted if it can
- [print_find](https://segments.rs/s/print_find) — finding network printers, mDNS and DNS-SD (RFC 6762, 6763)
- [print_job](https://segments.rs/s/print_job) — print jobs on a paper that the printer has (RFC 8011)
- [print_layout](https://segments.rs/s/print_layout) — pages on sheets: scale, shift, n-up, booklets, crop marks
- [print_pjl](https://segments.rs/s/print_pjl) — job wrappers and status questions, PJL
- [print_snmp](https://segments.rs/s/print_snmp) — printer status and supplies, SNMP v1 and v2c
- [printers](https://segments.rs/s/printers) — finds the printers on a network, and shows how one is
