<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# gwbasic_token

The byte classes and runs of GW-BASIC text: which bytes are blanks, digits and name characters, and how long each run of them is.

The parser slices a line with these; what the language skips or refuses is the parser's decision, pinned against the original. Blanks are the space and the tab. A name starts with an ASCII letter and goes on with letters and digits; the type suffixes (`%`, `!`, `#`, `$`) are not name characters.

- Package: <https://segments.rs/s/gwbasic_token>
- Targets: `//gw-basic/token:gwbasic_token`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add gwbasic_token
```

## See also

- [gwbasic](https://segments.rs/s/gwbasic) — a GW-BASIC interpreter for the terminal
- [gwbasic_mbf](https://segments.rs/s/gwbasic_mbf) — MBF arithmetic: the conversions, rounding and functions behind GW-BASIC numbers
- [gwbasic_run](https://segments.rs/s/gwbasic_run) — runs GW-BASIC programs: the store, the parser and the evaluator
- [gwbasic_screen](https://segments.rs/s/gwbasic_screen) — the terminal-cell canvas behind GW-BASIC's graphics
- [gwbasic_sound](https://segments.rs/s/gwbasic_sound) — GW-BASIC sound without the speaker: checks and note schedules
