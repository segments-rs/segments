<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# number_theory

Number theory on 64-bit numbers: the greatest common divisor (gcd) and the least common multiple (lcm), by Euclid's algorithm, modular powers (modular exponentiation), by repeated squaring, and the inverse of a number modulo another.

All give the exact result for every input that their contracts allow, or None if there is none. [An example](https://segments.rs/learn/algorithms#number-theory) shows them in use.

- Package: <https://segments.rs/s/number_theory>
- Targets: `//algo/numtheory:number_theory`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add number_theory
```

## See also

- [modular](https://segments.rs/s/modular) — arithmetic modulo large odd numbers, by Montgomery's method
- [calendar_days](https://segments.rs/s/calendar_days) — leap years, and the day of the year
- [civil_time](https://segments.rs/s/civil_time) — dates, weekdays and seconds from the year 0 on
- [int_math](https://segments.rs/s/int_math) — midpoint, square root and more, without overflow
- [sequence_number](https://segments.rs/s/sequence_number) — numbers that start again at 0 (RFC 1982)
- [time_text](https://segments.rs/s/time_text) — dates and times as text, with an offset or a zone (RFC 3339, RFC 9557)
- [time_zone](https://segments.rs/s/time_zone) — local time and UTC, by a zone's table of changes
- [tz](https://segments.rs/s/tz) — what clocks show in a place, their history and their next change
- [tz_backzone](https://segments.rs/s/tz_backzone) — the history before 1970 of places that share a time zone
- [tz_data](https://segments.rs/s/tz_data) — IANA's time zones inside a program, and the lines behind them
- [tz_source](https://segments.rs/s/tz_source) — IANA's time zone rules, from their text to a zone's table
- [tzif](https://segments.rs/s/tzif) — compiled time zone files, read and written (RFC 9636)
