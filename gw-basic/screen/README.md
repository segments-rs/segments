<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# gwbasic_screen

The terminal-cell canvas behind GW-BASIC's graphics: `SCREEN` modes mapped onto cells, and the `PSET`, `LINE`, `CIRCLE`, `PAINT`, `DRAW`, `GET`/`PUT` and `POINT` rasterizers.

A [`Screen`] holds up to 80 columns by 25 rows of cells; each cell is one rune byte plus one ANSI color 0 to 7. The `SCREEN` modes map onto canvases: 0 is 80 by 25, 1 is 40 by 25 (each cell stands for an 8 by 8 block of the 320 by 200 display), 2 is 80 by 25 (each cell an 8 by 8 block of 640 by 200). This is emulation, never CGA-exact: strokes land on whole cells, arcs are counted in eighths of a turn rather than radians, `DRAW` counts pixels eight to a cell and runs the documented moves without `X` substrings, `PAINT` fills to a bounded worklist, and there are no pages or palettes.

- Package: <https://segments.rs/s/gwbasic_screen>
- Targets: `//gw-basic/screen:gwbasic_screen`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add gwbasic_screen
```

## See also

- [gwbasic](https://segments.rs/s/gwbasic) — a GW-BASIC interpreter for the terminal
- [gwbasic_sound](https://segments.rs/s/gwbasic_sound) — GW-BASIC sound without the speaker: checks and note schedules
- [gwbasic_mbf](https://segments.rs/s/gwbasic_mbf) — MBF arithmetic: the conversions, rounding and functions behind GW-BASIC numbers
- [gwbasic_run](https://segments.rs/s/gwbasic_run) — runs GW-BASIC programs: the store, the parser and the evaluator
- [gwbasic_token](https://segments.rs/s/gwbasic_token) — the byte classes and runs of GW-BASIC text
