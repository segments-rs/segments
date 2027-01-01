<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# gwbasic_sound

GW-BASIC sound, without the speaker: what 1.0 checks, and when each note starts.

`SOUND`'s frequency and duration are validated with 1.0's ranges and errors, `BEEP` is its fixed quarter-second at 800 Hz, and `PLAY`'s music-macro language — notes with sharps and flats, octaves, tempo, length, pauses, dots, `MF`/`MB` foreground and background, `MN`/`ML`/`MS` articulation, and `X` sub-strings with `=` variables — evaluates to a schedule: each event's start, sounding length and step in whole microseconds, so timing proofs stay exact. The only voice is the terminal bell, rung by the caller.

- Package: <https://segments.rs/s/gwbasic_sound>
- Targets: `//gw-basic/sound:gwbasic_sound`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add gwbasic_sound
```

## See also

- [gwbasic](https://segments.rs/s/gwbasic) — a GW-BASIC interpreter for the terminal
- [gwbasic_screen](https://segments.rs/s/gwbasic_screen) — the terminal-cell canvas behind GW-BASIC's graphics
- [gwbasic_mbf](https://segments.rs/s/gwbasic_mbf) — MBF arithmetic: the conversions, rounding and functions behind GW-BASIC numbers
- [gwbasic_run](https://segments.rs/s/gwbasic_run) — runs GW-BASIC programs: the store, the parser and the evaluator
- [gwbasic_token](https://segments.rs/s/gwbasic_token) — the byte classes and runs of GW-BASIC text
