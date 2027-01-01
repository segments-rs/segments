<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# int_math

Small functions on whole numbers, each proved to be what its name says, with no overflow for any input: the middle of a range, the larger of two, the distance between two, addition that stops at the largest number, a conversion to 16 bits that refuses what doesn't fit, and the integer square root.

Rattle's standard library has most of these as methods, for every integer type: `max`, `midpoint`, `abs_diff`, `saturating_add` and `isqrt`. Here the code is short enough to read next to its contract. For the greatest common divisor and modular powers, see `number_theory`.

- Package: <https://segments.rs/s/int_math>
- Targets: `//algo/ints:int_math`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add int_math
```

## See also

- [calendar_days](https://segments.rs/s/calendar_days) — leap years, and the day of the year
- [civil_time](https://segments.rs/s/civil_time) — dates, weekdays and seconds from the year 0 on
- [modular](https://segments.rs/s/modular) — arithmetic modulo large odd numbers, by Montgomery's method
- [sequence_number](https://segments.rs/s/sequence_number) — numbers that start again at 0 (RFC 1982)
- [tz_data](https://segments.rs/s/tz_data) — IANA's time zones inside a program, and the lines behind them
- [number_theory](https://segments.rs/s/number_theory) — gcd, lcm, modular powers and inverses, for 64-bit numbers
- [time_text](https://segments.rs/s/time_text) — dates and times as text, with an offset or a zone (RFC 3339, RFC 9557)
- [time_zone](https://segments.rs/s/time_zone) — local time and UTC, by a zone's table of changes
- [tz](https://segments.rs/s/tz) — what clocks show in a place, their history and their next change
- [tz_backzone](https://segments.rs/s/tz_backzone) — the history before 1970 of places that share a time zone
- [tz_source](https://segments.rs/s/tz_source) — IANA's time zone rules, from their text to a zone's table
- [tzif](https://segments.rs/s/tzif) — compiled time zone files, read and written (RFC 9636)
