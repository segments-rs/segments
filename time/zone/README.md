<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# time_zone

A time zone as a table: what its clocks showed at a moment, and which moments a local time means.

A local time can come once, twice, when clocks go back, or never, when they go forward over it. [`TimeZone::seconds_at`] gives all three cases, and its contract says that there is no other answer. The table has the zone's changes, and after them a yearly rule that never ends, if the zone has one.

- Package: <https://segments.rs/s/time_zone>
- Specs: [RFC 9636](https://qed.re/rfc/#9636)
- Targets: `//time/zone:time_zone`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add time_zone
```

## See also

- [civil_time](https://segments.rs/s/civil_time) — dates, weekdays and seconds from the year 0 on
- [tzif](https://segments.rs/s/tzif) — compiled time zone files, read and written (RFC 9636)
- [tz](https://segments.rs/s/tz) — what clocks show in a place, their history and their next change
- [tz_data](https://segments.rs/s/tz_data) — IANA's time zones inside a program, and the lines behind them
- [tz_source](https://segments.rs/s/tz_source) — IANA's time zone rules, from their text to a zone's table
- [tz_backzone](https://segments.rs/s/tz_backzone) — the history before 1970 of places that share a time zone
- [time_text](https://segments.rs/s/time_text) — dates and times as text, with an offset or a zone (RFC 3339, RFC 9557)
- [calendar_days](https://segments.rs/s/calendar_days) — leap years, and the day of the year
- [int_math](https://segments.rs/s/int_math) — midpoint, square root and more, without overflow
- [modular](https://segments.rs/s/modular) — arithmetic modulo large odd numbers, by Montgomery's method
- [number_theory](https://segments.rs/s/number_theory) — gcd, lcm, modular powers and inverses, for 64-bit numbers
- [sequence_number](https://segments.rs/s/sequence_number) — numbers that start again at 0 (RFC 1982)
