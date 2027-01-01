<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tzif

Compiled time zone files, such as `/usr/share/zoneinfo/Europe/Kyiv` (TZif, RFC 9636): from their bytes to a [`TimeZone`] and back.

[`read`] promises that the zone shows at every second what the file says, also after its last change, where the rule in the file's last line counts. Many readers leave that rule out, and are wrong from 2038 on, or from the last change on if the file is a short one. Refused, because such a file doesn't say what comes after its last change: version 1, and one without a rule at the end.

- Package: <https://segments.rs/s/tzif>
- Specs: [RFC 9636](https://qed.re/rfc/#9636)
- Targets: `//time/tzif:tzif`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tzif
```

## See also

- [civil_time](https://segments.rs/s/civil_time) — dates, weekdays and seconds from the year 0 on
- [time_zone](https://segments.rs/s/time_zone) — local time and UTC, by a zone's table of changes
- [tz_source](https://segments.rs/s/tz_source) — IANA's time zone rules, from their text to a zone's table
- [tz](https://segments.rs/s/tz) — what clocks show in a place, their history and their next change
- [tz_backzone](https://segments.rs/s/tz_backzone) — the history before 1970 of places that share a time zone
- [tz_data](https://segments.rs/s/tz_data) — IANA's time zones inside a program, and the lines behind them
- [time_text](https://segments.rs/s/time_text) — dates and times as text, with an offset or a zone (RFC 3339, RFC 9557)
- [calendar_days](https://segments.rs/s/calendar_days) — leap years, and the day of the year
- [int_math](https://segments.rs/s/int_math) — midpoint, square root and more, without overflow
- [modular](https://segments.rs/s/modular) — arithmetic modulo large odd numbers, by Montgomery's method
- [number_theory](https://segments.rs/s/number_theory) — gcd, lcm, modular powers and inverses, for 64-bit numbers
- [sequence_number](https://segments.rs/s/sequence_number) — numbers that start again at 0 (RFC 1982)
