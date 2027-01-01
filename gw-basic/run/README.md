<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# gwbasic_run

Core-0 plus A1 arithmetic, A2 strings, A3 data shapes and defined functions, A4 control flow, and A5 errors as values: the runnable slice of GW-BASIC.

What runs: line-numbered programs (0 to 65529, `LIST` shows them as typed) with `REM`, `PRINT` (and `?`), `LET` (or bare assignment), `MID$` (statement), `GOTO`, `GOSUB` and `RETURN`, `IF` with `THEN` and `ELSE`, `FOR` with `TO` and `STEP`, `WHILE` with `WEND`, `ON` with `GOTO` and `GOSUB`, `ON ERROR GOTO`, `RESUME` (bare, `NEXT`, and line), the `ERROR` statement, `CHAIN` (with `MERGE`, `ALL` and `DELETE`, in-process), `TRON` and `TROFF`, `INPUT`, `RANDOMIZE`, `END`, `STOP`, `RUN`, `CLEAR`, `DATA` (which feeds `READ`), `DIM`, `ERASE`, `OPTION BASE`, `READ`, `RESTORE`, `SWAP`, `DEF FN`, the `DEFtype` words, and `:` between statements.

- Package: <https://segments.rs/s/gwbasic_run>
- Targets: `//gw-basic/run:gwbasic_run`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add gwbasic_run
```

## See also

- [calendar_days](https://segments.rs/s/calendar_days) — leap years, and the day of the year
- [gwbasic_mbf](https://segments.rs/s/gwbasic_mbf) — MBF arithmetic: the conversions, rounding and functions behind GW-BASIC numbers
- [gwbasic_screen](https://segments.rs/s/gwbasic_screen) — the terminal-cell canvas behind GW-BASIC's graphics
- [gwbasic_token](https://segments.rs/s/gwbasic_token) — the byte classes and runs of GW-BASIC text
- [gwbasic](https://segments.rs/s/gwbasic) — a GW-BASIC interpreter for the terminal
- [gwbasic_sound](https://segments.rs/s/gwbasic_sound) — GW-BASIC sound without the speaker: checks and note schedules
