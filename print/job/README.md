<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# print_job

Print jobs over IPP (RFC 8011 and PWG 5100.7): what a printer says that it can do, a paper size that it lists, the requests that make a job of a document and follow it, and what the answers mean.

A `Paper` comes only from `loaded` and `listed`, and an `Options` from its functions, which ask the printer's answer, so a job can't ask for a size, or anything else, that the printer didn't list. Printers print such a job on whatever they hold.

- Package: <https://segments.rs/s/print_job>
- Specs: [RFC 8011](https://qed.re/rfc/#8011), [RFC 7472](https://qed.re/rfc/#7472)
- Targets: `//print/job:print_job`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add print_job
```

## See also

- [ipp](https://segments.rs/s/ipp) — printing messages, IPP (RFC 8010)
- [ippprint](https://segments.rs/s/ippprint) — sends a PDF or a raster to a network printer, encrypted if it can
- [print_layout](https://segments.rs/s/print_layout) — pages on sheets: scale, shift, n-up, booklets, crop marks
- [print_pixels](https://segments.rs/s/print_pixels) — a renderer's pages, row by row (PGM, PPM)
- [print_pjl](https://segments.rs/s/print_pjl) — job wrappers and status questions, PJL
- [print_snmp](https://segments.rs/s/print_snmp) — printer status and supplies, SNMP v1 and v2c
- [printers](https://segments.rs/s/printers) — finds the printers on a network, and shows how one is
- [toraster](https://segments.rs/s/toraster) — turns a renderer's pages into raster for a printer
- [print_find](https://segments.rs/s/print_find) — finding network printers, mDNS and DNS-SD (RFC 6762, 6763)
- [print_raster](https://segments.rs/s/print_raster) — PWG Raster and Apple Raster (URF)
