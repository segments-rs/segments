<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# print_pixels

What a renderer prints, PGM (P5) or PPM (P6) pictures one after another, taken row by row and put on a printer's sheet.

`Pictures` reads the stream, in pieces of any size, and never holds more than its caller does. The rest works on one row: gray from color, white around it or a cut to the sheet's width, a shift by whole pixels, and where the ink is. A page can't be turned by half without all of it, since its last row comes first.

- Package: <https://segments.rs/s/print_pixels>
- Targets: `//print/pixels:print_pixels`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add print_pixels
```

## See also

- [print_layout](https://segments.rs/s/print_layout) — pages on sheets: scale, shift, n-up, booklets, crop marks
- [toraster](https://segments.rs/s/toraster) — turns a renderer's pages into raster for a printer
- [ipp](https://segments.rs/s/ipp) — printing messages, IPP (RFC 8010)
- [ippprint](https://segments.rs/s/ippprint) — sends a PDF or a raster to a network printer, encrypted if it can
- [print_job](https://segments.rs/s/print_job) — print jobs on a paper that the printer has (RFC 8011)
- [print_pjl](https://segments.rs/s/print_pjl) — job wrappers and status questions, PJL
- [print_raster](https://segments.rs/s/print_raster) — PWG Raster and Apple Raster (URF)
- [print_snmp](https://segments.rs/s/print_snmp) — printer status and supplies, SNMP v1 and v2c
- [print_find](https://segments.rs/s/print_find) — finding network printers, mDNS and DNS-SD (RFC 6762, 6763)
- [printers](https://segments.rs/s/printers) — finds the printers on a network, and shows how one is
