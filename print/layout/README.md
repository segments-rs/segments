<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# print_layout

Where pages land on sheets, in whole numbers: a page's scale, shift and turn, several pages on a sheet, booklets, page ranges and crop marks.

It knows nothing of PDF or pixels. **Lengths.** One unit is 1/914400 inch, which is 1/36000 mm.

- Package: <https://segments.rs/s/print_layout>
- Targets: `//print/layout:print_layout`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add print_layout
```

## See also

- [print_job](https://segments.rs/s/print_job) — print jobs on a paper that the printer has (RFC 8011)
- [print_pixels](https://segments.rs/s/print_pixels) — a renderer's pages, row by row (PGM, PPM)
- [ippprint](https://segments.rs/s/ippprint) — sends a PDF or a raster to a network printer, encrypted if it can
- [print_pjl](https://segments.rs/s/print_pjl) — job wrappers and status questions, PJL
- [toraster](https://segments.rs/s/toraster) — turns a renderer's pages into raster for a printer
- [ipp](https://segments.rs/s/ipp) — printing messages, IPP (RFC 8010)
- [print_find](https://segments.rs/s/print_find) — finding network printers, mDNS and DNS-SD (RFC 6762, 6763)
- [print_raster](https://segments.rs/s/print_raster) — PWG Raster and Apple Raster (URF)
- [print_snmp](https://segments.rs/s/print_snmp) — printer status and supplies, SNMP v1 and v2c
- [printers](https://segments.rs/s/printers) — finds the printers on a network, and shows how one is
