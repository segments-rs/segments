<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tz_data

IANA's time zone database inside a program: every zone, the other names of zones, each change of the clocks worked out, and the lines of IANA's files behind it.

[`by_name`] gives a zone: `by_name(b"America/Los_Angeles")`. [`const_by_name`] gives one that can be a constant, for the years 2000 to 2099, and [`kind_at`] says what clocks show at one second, also in a constant. All three read a zone's changes from its bytes as `specs/Tables.antt` does, and whatever they give is proved to be what is there.

- Package: <https://segments.rs/s/tz_data>
- Targets: `//time/data:tz_data`

## Use it

With [seg](https://segments.rs/learn/seg.md) (it comes with the [installer](https://segments.rs/install)), in your project's folder, where `MODULE.bazel` is:

```sh
seg add tz_data
```

## See also

- [time_zones_pb](https://segments.rs/s/time_zones_pb) — the messages of the time zone database
- [protobuf](https://segments.rs/s/protobuf) — the Protocol Buffers wire format
- [civil_time](https://segments.rs/s/civil_time) — dates, weekdays and seconds from the year 0 on
- [time_zone](https://segments.rs/s/time_zone) — local time and UTC, by a zone's table of changes
- [tz_backzone](https://segments.rs/s/tz_backzone) — the history before 1970 of places that share a time zone
- [tz_source](https://segments.rs/s/tz_source) — IANA's time zone rules, from their text to a zone's table
- [tz](https://segments.rs/s/tz) — what clocks show in a place, their history and their next change
- [tzif](https://segments.rs/s/tzif) — compiled time zone files, read and written (RFC 9636)
- [int_math](https://segments.rs/s/int_math) — midpoint, square root and more, without overflow
- [time_text](https://segments.rs/s/time_text) — dates and times as text, with an offset or a zone (RFC 3339, RFC 9557)
- [calendar_days](https://segments.rs/s/calendar_days) — leap years, and the day of the year
- [modular](https://segments.rs/s/modular) — arithmetic modulo large odd numbers, by Montgomery's method
