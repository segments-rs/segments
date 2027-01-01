<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# toraster

`toraster`: turns the pages that a renderer writes, PGM or PPM pictures one after another on standard input, into PWG Raster or Apple Raster on standard output.

Nearly every printer without a driver takes one of the two, also those that take no PDF. `ippprint send` prints the result. A page's pixels and `--dpi` have to make the paper's size: nothing is scaled here.

- Package: <https://segments.rs/s/toraster>
- Targets: `//cli/toraster:toraster`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/toraster).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [print_job](https://segments.rs/s/print_job) — print jobs on a paper that the printer has (RFC 8011)
- [print_pixels](https://segments.rs/s/print_pixels) — a renderer's pages, row by row (PGM, PPM)
- [print_raster](https://segments.rs/s/print_raster) — PWG Raster and Apple Raster (URF)
- [txtpb](https://segments.rs/s/txtpb) — checks and converts protobuf text files
- [ipp](https://segments.rs/s/ipp) — printing messages, IPP (RFC 8010)
- [ippprint](https://segments.rs/s/ippprint) — sends a PDF or a raster to a network printer, encrypted if it can
- [print_layout](https://segments.rs/s/print_layout) — pages on sheets: scale, shift, n-up, booklets, crop marks
- [print_snmp](https://segments.rs/s/print_snmp) — printer status and supplies, SNMP v1 and v2c
- [printers](https://segments.rs/s/printers) — finds the printers on a network, and shows how one is
- [signzone](https://segments.rs/s/signzone) — a DNSSEC zone signer
- [tz](https://segments.rs/s/tz) — what clocks show in a place, their history and their next change
