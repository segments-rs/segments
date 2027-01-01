<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tz_backzone

The history before 1970 of places that share a time zone since then: IANA's file `backzone`, beside the table of `tz_data`.

In `tz_data`, places whose clocks agree since 1970 have one zone. Oslo has Berlin's, so for July 1940 it answers with Berlin's summer time, which Oslo didn't have yet. IANA keeps the history of such places apart.

- Package: <https://segments.rs/s/tz_backzone>
- Targets: `//time/backzone:tz_backzone`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tz_backzone
```

## See also

- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [tz_data](https://segments.rs/s/tz_data) — IANA's time zones inside a program, and the lines behind them
- [tz](https://segments.rs/s/tz) — what clocks show in a place, their history and their next change
- [time_zone](https://segments.rs/s/time_zone) — local time and UTC, by a zone's table of changes
- [tz_source](https://segments.rs/s/tz_source) — IANA's time zone rules, from their text to a zone's table
- [tzif](https://segments.rs/s/tzif) — compiled time zone files, read and written (RFC 9636)
- [civil_time](https://segments.rs/s/civil_time) — dates, weekdays and seconds from the year 0 on
- [calendar_days](https://segments.rs/s/calendar_days) — leap years, and the day of the year
- [int_math](https://segments.rs/s/int_math) — midpoint, square root and more, without overflow
- [modular](https://segments.rs/s/modular) — arithmetic modulo large odd numbers, by Montgomery's method
- [number_theory](https://segments.rs/s/number_theory) — gcd, lcm, modular powers and inverses, for 64-bit numbers
- [sequence_number](https://segments.rs/s/sequence_number) — numbers that start again at 0 (RFC 1982)
