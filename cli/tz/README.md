<!-- SPDX-FileCopyrightText: 2026 Andrii Co. -->
<!-- SPDX-License-Identifier: PolyForm-Small-Business-1.0.0 -->
<!-- Made by tools/segments/readmes.py from the crate's source. Don't edit here: change the source and run it again. -->

<a href="https://segments.rs"><img src="https://segments.rs/logo.png" align="right" width="72" height="72" alt="segments.rs"></a>

# tz

`tz`: what clocks show in a place, when they change next, how they changed before and why, and what a new release of IANA's time zone database changes.

The data is inside the program, so it gives the same answer on every machine, and one that has no time zones installed. `--data` takes another release: IANA's text in a folder, a file `tzdata.zi`, or a `TimeZones` message such as `time/data/time_zones.binpb`. The lines are compiled here then, by `tz_source`, and a table is proved to show what they say.

- Package: <https://segments.rs/s/tz>
- Specs: [RFC 3339](https://qed.re/rfc/#3339), [RFC 9557](https://qed.re/rfc/#9557)
- Targets: `//cli/tz:tz`

## Run it

`seg` adds libraries only — how to run it is on [its page](https://segments.rs/s/tz).

## See also

- [args](https://segments.rs/s/args) — command-line argument parsing
- [files](https://segments.rs/s/files) — whole-file input and output for programs
- [program](https://segments.rs/s/program) — names for descriptors and exit statuses
- [time_zones_pb](https://segments.rs/s/time_zones_pb) — the messages of the time zone database
- [tz_backzone](https://segments.rs/s/tz_backzone) — the history before 1970 of places that share a time zone
- [civil_time](https://segments.rs/s/civil_time) — dates, weekdays and seconds from the year 0 on
- [tz_data](https://segments.rs/s/tz_data) — IANA's time zones inside a program, and the lines behind them
- [tz_source](https://segments.rs/s/tz_source) — IANA's time zone rules, from their text to a zone's table
- [time_text](https://segments.rs/s/time_text) — dates and times as text, with an offset or a zone (RFC 3339, RFC 9557)
- [tzif](https://segments.rs/s/tzif) — compiled time zone files, read and written (RFC 9636)
- [time_zone](https://segments.rs/s/time_zone) — local time and UTC, by a zone's table of changes
- [filehash](https://segments.rs/s/filehash) — the hash of a file, as any country has it
