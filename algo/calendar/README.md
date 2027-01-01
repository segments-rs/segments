<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# calendar_days

Leap years, civil dates from day counts and back, and adding and subtracting days, months and years.

Day 1 is 1 January 1980. Adding or subtracting months and years clamps the day to the month: 31 January plus one month is 28 (or 29) February. The `*_fast` conversions use Howard Hinnant's closed-form civil-date algorithms, donated to the public domain (http://howardhinnant.github.io/date_algorithms.html): no loops, with runtime checks where the formulas could disagree.

- Package: <https://segments.rs/s/calendar_days>
- Targets: `//algo/calendar:calendar_days`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add calendar_days
```

## See also

- [civil_time](https://segments.rs/s/civil_time) — dates, weekdays and seconds from the year 0 on
- [int_math](https://segments.rs/s/int_math) — midpoint, square root and more, without overflow
- [time_text](https://segments.rs/s/time_text) — dates and times as text, with an offset or a zone (RFC 3339, RFC 9557)
- [tz](https://segments.rs/s/tz) — what clocks show in a place, their history and their next change
- [modular](https://segments.rs/s/modular) — arithmetic modulo large odd numbers, by Montgomery's method
- [number_theory](https://segments.rs/s/number_theory) — gcd, lcm, modular powers and inverses, for 64-bit numbers
- [sequence_number](https://segments.rs/s/sequence_number) — numbers that start again at 0 (RFC 1982)
- [time_zone](https://segments.rs/s/time_zone) — local time and UTC, by a zone's table of changes
- [tz_backzone](https://segments.rs/s/tz_backzone) — the history before 1970 of places that share a time zone
- [tz_data](https://segments.rs/s/tz_data) — IANA's time zones inside a program, and the lines behind them
- [tz_source](https://segments.rs/s/tz_source) — IANA's time zone rules, from their text to a zone's table
- [tzif](https://segments.rs/s/tzif) — compiled time zone files, read and written (RFC 9636)
