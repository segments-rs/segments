<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# time_text

Reads and writes dates and times with an offset or a time zone, such as `2026-05-20T09:00:00-07:00[America/Los_Angeles]`: the formats of RFC 3339 and RFC 9557.

[`read`] takes a text apart, and [`write`] writes one. What it writes is proved to read back as the same. [`stamp_at`] makes what clocks in a zone show at a moment, ready to be written, and [`Stamp::unix`] gives the moment of what was read.

- Package: <https://segments.rs/s/time_text>
- Specs: [RFC 3339](https://qed.re/rfc/#3339), [RFC 9557](https://qed.re/rfc/#9557)
- Targets: `//time/text:time_text`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add time_text
```

## See also

- [civil_time](https://segments.rs/s/civil_time) — dates, weekdays and seconds from the year 0 on
- [time_zone](https://segments.rs/s/time_zone) — local time and UTC, by a zone's table of changes
- [toml](https://segments.rs/s/toml) — TOML reading and writing (TOML 1.1)
- [calendar_days](https://segments.rs/s/calendar_days) — leap years, and the day of the year
- [tz_data](https://segments.rs/s/tz_data) — IANA's time zones inside a program, and the lines behind them
- [tz_source](https://segments.rs/s/tz_source) — IANA's time zone rules, from their text to a zone's table
- [tzif](https://segments.rs/s/tzif) — compiled time zone files, read and written (RFC 9636)
- [int_math](https://segments.rs/s/int_math) — midpoint, square root and more, without overflow
- [modular](https://segments.rs/s/modular) — arithmetic modulo large odd numbers, by Montgomery's method
- [number_theory](https://segments.rs/s/number_theory) — gcd, lcm, modular powers and inverses, for 64-bit numbers
- [sequence_number](https://segments.rs/s/sequence_number) — numbers that start again at 0 (RFC 1982)
- [tz](https://segments.rs/s/tz) — what clocks show in a place, their history and their next change
